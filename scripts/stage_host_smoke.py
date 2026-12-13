import json, os, pathlib, subprocess, threading, time, urllib.request, http.client
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

# Scripted provider, not a router. Only the original Switchyard chooses a target.
calls=[]
scenario_start=0
concurrency_probe=False
probe_calls=[]
probe_lock=threading.Lock()
# Freehand cannot set arbitrary headers on its local Chat API. The test-only relay
# adds a per-invocation ID, never chooses a model or changes a request body.
class SessionRelay(BaseHTTPRequestHandler):
    def do_POST(self):
        body=self.rfile.read(int(self.headers["Content-Length"]))
        h={k:v for k,v in self.headers.items() if k.lower() not in ("host","connection","content-length","transfer-encoding")}
        h["x-switchyard-session-id"]="swh-session-"+str(scenario_start)
        conn=http.client.HTTPConnection("127.0.0.1",18081,timeout=30)
        try:
            conn.request("POST",self.path,body=body,headers=h)
            response=conn.getresponse()
            self.send_response(response.status)
            self.send_header("Content-Type",response.getheader("Content-Type","application/json"))
            self.end_headers()
            while True:
                chunk=response.read(4096)
                if not chunk: break
                self.wfile.write(chunk); self.wfile.flush()
        finally: conn.close()

host=os.environ["HOST_KIND"]
class Mock(BaseHTTPRequestHandler):
    def do_POST(self):
        b=json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        if concurrency_probe:
            model=b["model"]
            marker=b["messages"][0]["content"]
            with probe_lock: probe_calls.append((marker,model))
            if marker=="all-unavailable" or (marker=="unavailable" and model=="mock/cheap"):
                body=json.dumps({"error":{"message":"upstream is unavailable"}}).encode()
                self.send_response(503);self.send_header("Content-Type","application/json");self.send_header("Content-Length",str(len(body)));self.end_headers();self.wfile.write(body)
                return
            usage={"prompt_tokens":100,"completion_tokens":20,"total_tokens":120}
            if marker=="usage-detail":
                usage.update(prompt_tokens_details={"cached_tokens":40},completion_tokens_details={"reasoning_tokens":8})
            body=json.dumps({"id":"probe","object":"chat.completion","created":1700000000,"model":model,"choices":[{"index":0,"message":{"role":"assistant","content":"probe-ok"},"finish_reason":"stop"}],"usage":usage}).encode()
            self.send_response(200);self.send_header("Content-Type","application/json");self.send_header("Content-Length",str(len(body)));self.end_headers();self.wfile.write(body)
            return
        model=b["model"]; calls.append({"model":model,"messages":b.get("messages"),"stream":b.get("stream")})
        print("PHYSICAL",json.dumps(calls[-1]),flush=True)
        n=len(calls)-scenario_start
        tools=b.get("tools",[])
        names=[t.get("function",{}).get("name") for t in tools]
        bash=next((x for x in names if x and x.lower()=="bash"),None)
        if n==1 and scenario_start==0:
            assert bash, names
            command="printf 'fatal runtime error: out of memory\\n'; exit 1"
        elif scenario_start==0 and 2<=n<=4:
            command="printf recovered > recovery.txt"
        elif host=="mini":
            command="echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT"
        else:
            command=None
        if n>5: raise RuntimeError("unexpected extra calls")
        msg={"role":"assistant","content":"SWH_SMOKE_DONE" if command is None else "Run scripted command"}
        if command is not None:
            msg["tool_calls"]=[{"id":f"call_{n}","type":"function","function":{"name":bash,"arguments":json.dumps({"command":command})}}]
        finish="tool_calls" if command is not None else "stop"
        usage={"prompt_tokens":100,"completion_tokens":20,"total_tokens":120}
        common={"id":f"chatcmpl-{n}","created":1700000000,"model":model}
        if b.get("stream"):
            self.send_response(200);self.send_header("Content-Type","text/event-stream");self.end_headers()
            def event(delta,reason=None):
                self.wfile.write(("data: "+json.dumps(dict(common,object="chat.completion.chunk",choices=[{"index":0,"delta":delta,"finish_reason":reason}]))+"\n\n").encode())
            event({"role":"assistant","content":msg["content"]})
            if command is not None:
                event({"tool_calls":[dict(msg["tool_calls"][0],index=0)]})
            event({},finish)
            self.wfile.write(("data: "+json.dumps(dict(common,object="chat.completion.chunk",choices=[],usage=usage))+"\n\ndata: [DONE]\n\n").encode())
        else:
            body=json.dumps(dict(common,object="chat.completion",choices=[{"index":0,"message":msg,"finish_reason":finish}],usage=usage)).encode()
            self.send_response(200);self.send_header("Content-Type","application/json");self.send_header("Content-Length",str(len(body)));self.end_headers();self.wfile.write(body)

mock=ThreadingHTTPServer(("127.0.0.1",18080),Mock)
threading.Thread(target=mock.serve_forever,daemon=True).start()
root=pathlib.Path("/tmp/swh-smoke");root.mkdir(exist_ok=True)
cfg=root/"stage.toml"
cfg.write_text("""schema_version = 1
[llm_clients.mock]
format = "openai_chat"
base_url = "http://127.0.0.1:18080/v1"
[targets.strong]
id = "mock/strong"
llm_client = "mock"
[targets.cheap]
id = "mock/cheap"
llm_client = "mock"
[routes.stage]
id = "swh-stage"
type = "stage_router"
capable_target = "strong"
efficient_target = "cheap"
picker = "efficient_first"
confidence_threshold = 0.5
recent_turn_window = 1
hold_turns = 2
[routes.fixed]
id = "swh-fixed"
type = "passthrough"
target = "cheap"
""")
server=subprocess.Popen(["/usr/local/bin/switchyard-server","--config",str(cfg),"--host","127.0.0.1","--port","18081"])
try:
    for _ in range(100):
        try:
            urllib.request.urlopen("http://127.0.0.1:18081/v1/stats",timeout=1).close();break
        except OSError:
            if server.poll() is not None: raise RuntimeError("server exited")
            time.sleep(.1)
    else: raise RuntimeError("server not ready")
    env=dict(os.environ,HOME=str(root),OPENAI_API_KEY="mock",MSWEA_CONFIGURED="true",MSWEA_COST_TRACKING="ignore_errors",PI_CODING_AGENT_DIR=str(root/"pi"),FREEHAND_HOME=str(root/"freehand"))
    task="Run the scripted smoke task."
    url="http://127.0.0.1:18081/v1"
    relay=None
    if host=="freehand":
        relay=ThreadingHTTPServer(("127.0.0.1",18082),SessionRelay)
        threading.Thread(target=relay.serve_forever,daemon=True).start()
    if host=="pi":
        d=root/"pi";d.mkdir()
        (d/"models.json").write_text(json.dumps({"providers":{"switchyard":{"baseUrl":url,"api":"openai-completions","apiKey":"mock","models":[{"id":"swh-stage","name":"Smoke","contextWindow":128000,"maxTokens":4096,"reasoning":False}]}}}))
        cmd=["node","/pi/packages/coding-agent/dist/cli.js","--provider","switchyard","--model","swh-stage","--thinking","off","--no-session","-p",task]
    elif host=="mini":
        cmd=["/mini/.venv/bin/mini","-m","openai/swh-stage","-t",task,"-y","--exit-immediately","-l","0","-c","mini.yaml","-c","agent.step_limit=6","-c","model.cost_tracking=ignore_errors","-c","model.model_kwargs.api_base="+url,"-o",str(root/"mini.json")]
    else:
        cmd=["/freehand/.venv/bin/freehand","--provider","openai-chat","--api-base","http://127.0.0.1:18082/v1","--api-key-env","OPENAI_API_KEY","--model","swh-stage","-p",task]
    def run(command):
        command=list(command)
        sid="swh-session-"+str(scenario_start)
        if host=="pi":
            models=json.loads((d/"models.json").read_text())
            models["providers"]["switchyard"]["headers"]={"x-switchyard-session-id":sid}
            (d/"models.json").write_text(json.dumps(models))
        elif host=="mini":
            command.extend(["-c","model.model_kwargs.extra_headers.x-switchyard-session-id="+sid])
        p=subprocess.run(command,cwd=root,env=env,timeout=120,text=True,capture_output=True)
        print("HOST_EXIT",p.returncode,p.stdout,p.stderr,flush=True)
        assert p.returncode==0,p.returncode
    run(cmd)
    assert len(calls)==5,calls
    assert [c["model"] for c in calls]==["mock/cheap","mock/strong","mock/strong","mock/strong","mock/cheap"],calls
    assert "fatal runtime error: out of memory" in json.dumps(calls[1]["messages"])
    assert (root/"recovery.txt").read_text()=="recovered"
    # A new CLI invocation must start a new session; do not restart the router.
    scenario_start=len(calls)
    run(cmd)
    assert len(calls)==6,calls
    assert calls[-1]["model"]=="mock/cheap",calls
    assert "fatal runtime error: out of memory" not in json.dumps(calls[-1]["messages"])
    stats=json.loads(urllib.request.urlopen(url+"/stats").read())
    print("STATS",json.dumps(stats),flush=True)
    assert stats["total_requests"]==6 and stats["total_errors"]==0
    assert stats["total_tokens"]["total"]==720
    assert stats["targets"]["cheap"]["calls"]==3 and stats["targets"]["strong"]["calls"]==3
    assert stats["classifier"]["total_requests"]==0
    # Independent protocol-level control: interleave two sessions on the same live server.
    # A must retain its capable tier while B remains cheap. No host concurrency claim.
    concurrency_probe=True
    from concurrent.futures import ThreadPoolExecutor
    def probe(sid, marker, signal=None, route="swh-stage"):
        messages=[{"role":"user","content":marker}]
        if signal is not None:
            messages.extend([{"role":"assistant","content":"","tool_calls":[{"id":"probe-tool","type":"function","function":{"name":"bash","arguments":json.dumps({"command":"printf recovered > probe.txt"})}}]},{"role":"tool","tool_call_id":"probe-tool","content":signal}])
        req=urllib.request.Request(url+"/chat/completions",data=json.dumps({"model":route,"messages":messages,"stream":False}).encode(),headers={"Content-Type":"application/json","x-switchyard-session-id":sid})
        with urllib.request.urlopen(req,timeout=20) as response: return json.load(response)
    probe("probe-A","A-start")
    probe("probe-A","A-critical","fatal runtime error: out of memory")
    with ThreadPoolExecutor(max_workers=2) as pool:
        for i in range(1,4):
            a=pool.submit(probe,"probe-A",f"A-{i}","recovered")
            b=pool.submit(probe,"probe-B",f"B-{i}","recovered")
            a.result();b.result()
    expected={"A-start":"mock/cheap","A-critical":"mock/strong","A-1":"mock/strong","A-2":"mock/strong","A-3":"mock/cheap",**{f"B-{i}":"mock/cheap" for i in range(1,4)}}
    assert len(probe_calls)==8 and dict(probe_calls)==expected,probe_calls
    final_stats=json.loads(urllib.request.urlopen(url+"/stats").read())
    assert final_stats["total_requests"]==14 and final_stats["total_errors"]==0,final_stats
    assert final_stats["total_tokens"]["total"]==1680,final_stats
    assert final_stats["targets"]["cheap"]["calls"]==8 and final_stats["targets"]["strong"]["calls"]==6,final_stats
    # B3b: the original server must fail over before returning a response, then
    # terminate boundedly on complete unavailability. Never infer unknown usage.
    from urllib.error import HTTPError
    assert probe("fault-A","unavailable")["model"]=="mock/strong"
    try:
        probe("fault-B","all-unavailable")
    except HTTPError as exc:
        assert exc.code==503,exc.code
        assert json.load(exc)["error"]["type"]=="upstream_error"
    else:
        raise AssertionError("all unavailable unexpectedly succeeded")
    # Default cooldown is 5000 ms after exhausted retries. Verify protection
    # before expiry and actual recovery after expiry without restarting.
    before=len(probe_calls)
    try:
        probe("fault-C","during-cooldown")
    except HTTPError as exc:
        assert exc.code==503,exc.code
    else:
        raise AssertionError("cooldown unexpectedly bypassed")
    assert len(probe_calls)==before,probe_calls
    time.sleep(5.2)
    assert probe("fault-D","after-outage")["model"]=="mock/cheap"
    assert probe_calls[8:]==[("unavailable","mock/cheap")]*3+[("unavailable","mock/strong")]+[("all-unavailable","mock/strong")]*3+[("after-outage","mock/cheap")],probe_calls
    outage_stats=json.loads(urllib.request.urlopen(url+"/stats").read())
    print("OUTAGE_STATS",json.dumps(outage_stats),flush=True)
    assert outage_stats["total_tokens"]["total"]==1920,outage_stats
    assert outage_stats["models"]["mock/cheap"]["errors"]>=1,outage_stats
    assert outage_stats["models"]["mock/strong"]["errors"]>=1,outage_stats
    # B3c: reported cache and reasoning are subsets, not extra token totals.
    detail=probe("usage-probe","usage-detail")
    assert detail["usage"]["prompt_tokens_details"]["cached_tokens"]==40,detail
    assert detail["usage"]["completion_tokens_details"]["reasoning_tokens"]==8,detail
    usage_stats=json.loads(urllib.request.urlopen(url+"/stats").read())
    for key,delta in {"prompt":100,"completion":20,"cached":40,"reasoning":8,"total":120}.items():
        assert usage_stats["total_tokens"][key]-outage_stats["total_tokens"][key]==delta,(key,usage_stats)
    # Fixed route control with a critical signal that would otherwise escalate.
    fixed=probe("rollback-probe","fixed-control","fatal runtime error: out of memory",route="swh-fixed")
    assert fixed["model"]=="mock/cheap",fixed
    assert probe_calls[-2:]==[("usage-detail","mock/cheap"),("fixed-control","mock/cheap")],probe_calls
    rollback_stats=json.loads(urllib.request.urlopen(url+"/stats").read())
    assert rollback_stats["total_tokens"]["total"]==2160,rollback_stats
    print("PASS B3c: usage detail preservation and fixed-route rollback control",flush=True)
    print("PASS B3b: bounded failover, exhaustion, recovery and reported usage",flush=True)
    print("PASS B3a: concurrent protocol isolation and aggregate token reconciliation",flush=True)
    print("PASS B2: recovery hold, return, fresh session, physical attribution and token reconciliation",flush=True)
finally:
    server.terminate();server.wait(timeout=10);mock.shutdown()
