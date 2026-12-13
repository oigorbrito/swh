import json, os, pathlib, subprocess, threading, tempfile
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

# Original Pi talks directly to a scripted provider. No Switchyard binary,
# relay, classifier, or real credentials. This verifies transport, not quality.
calls=[]
scenario_start=0
class Mock(BaseHTTPRequestHandler):
    def do_POST(self):
        b=json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        model=b["model"]; calls.append({"model":model,"messages":b.get("messages"),"stream":b.get("stream")})
        print("PHYSICAL",json.dumps(calls[-1]),flush=True)
        n=len(calls)-scenario_start
        tools=b.get("tools",[])
        names=[t.get("function",{}).get("name") for t in tools]
        bash=next((x for x in names if x and x.lower()=="bash"),None)
        if n==1 and scenario_start==0:
            assert bash, names
            command="printf 'fatal runtime error: out of memory\\n'; exit 1"
        elif scenario_start==0 and n==2:
            command="printf recovered > recovery.txt"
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


with tempfile.TemporaryDirectory(prefix="swh-fixed-") as temp:
    root=pathlib.Path(temp)
    mock=ThreadingHTTPServer(("127.0.0.1",18080),Mock)
    threading.Thread(target=mock.serve_forever,daemon=True).start()
    try:
        d=root/"agent";d.mkdir()
        work=root/"work";work.mkdir()
        env={"PATH":os.environ["PATH"],"HOME":str(root),"PI_CODING_AGENT_DIR":str(d),"OPENAI_API_KEY":"mock"}
        config=d/"models.json"
        def run(model):
            config.write_text(json.dumps({"providers":{"local-fixture":{"baseUrl":"http://127.0.0.1:18080/v1","api":"openai-completions","apiKey":"mock","models":[{"id":model,"name":"Fixture","contextWindow":128000,"maxTokens":4096,"reasoning":False}]}}}))
            p=subprocess.run(["node","/pi/packages/coding-agent/dist/cli.js","--provider","local-fixture","--model",model,"--thinking","off","--no-session","-p","Run the scripted smoke task."],cwd=work,env=env,timeout=120,text=True,capture_output=True)
            print("HOST_EXIT",p.returncode,p.stdout,p.stderr,flush=True)
            assert p.returncode==0 and "SWH_SMOKE_DONE" in p.stdout
        run("mock/cheap")
        assert len(calls)==3 and all(c["model"]=="mock/cheap" for c in calls)
        assert "fatal runtime error: out of memory" in json.dumps(calls[1]["messages"])
        assert (work/"recovery.txt").read_text()=="recovered"
        scenario_start=len(calls)
        run("mock/strong")
        assert len(calls)==4 and calls[-1]["model"]=="mock/strong"
        assert "fatal runtime error: out of memory" not in json.dumps(calls[-1]["messages"])
        scenario_start=len(calls)
        run("mock/cheap")
        assert len(calls)==5 and calls[-1]["model"]=="mock/cheap"
        print("PASS direct fixed: cheap error recovery, explicit strong control, rollback, fresh invocation; 5 physical calls",flush=True)
    finally:
        mock.shutdown();mock.server_close()
