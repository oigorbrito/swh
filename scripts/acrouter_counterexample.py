import sys
from pathlib import Path
sys.path.insert(0, str(Path(sys.argv[1]) / "src"))
from acrouter_repro.inference import ACRouter

def make():
    return ACRouter(candidate_models=["a","b","c"],cheap_chain=["a","b"],escalate_to="c",k=2)
def call(model,task):
    return {"model":model}
def control(response,task,model):
    return {"resolved":True,"apply_ok":True,"score":1.0}
d=make().run_with_verifier({"task_id":"control"},call,control)
assert d.chosen_model==d.final_response["model"]=="a"
def feedback(response,task,model):
    return {"resolved":False,"apply_ok":True,"score":{"a":0.9,"b":0.2,"c":0.1}[model]}
d=make().run_with_verifier({"task_id":"counterexample"},call,feedback)
assert d.chosen_model=="a",d.to_dict()
assert len(d.attempts)==3
print("chosen_model",d.chosen_model,"response_model",d.final_response["model"])
if d.chosen_model!=d.final_response["model"]:
    print("E6 GAP: original API returns response from nonselected attempt")
else:
    print("E6 PASS: response matches chosen model; reopen audit")
