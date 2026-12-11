"""SWH component probes; never claim original-suite or trained-model coverage."""
import ast
import importlib.util
import sys
import types
from pathlib import Path

def load(path):
    spec = importlib.util.spec_from_file_location("candidate_probe", path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module

def extract(path, name, namespace):
    tree = ast.parse(Path(path).read_text())
    node = next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == name)
    exec(compile(ast.Module(body=[node], type_ignores=[]), path, "exec"), namespace)
    return namespace[name]

name = sys.argv[1]
if name == "routellm":
    import abc
    Router = extract("routellm/routers/routers.py", "Router", {"abc": abc})
    class Fixture(Router):
        def calculate_strong_win_rate(self, prompt):
            return float(prompt)
    pair = types.SimpleNamespace(strong="strong", weak="weak")
    assert Fixture().route("0.7", .7, pair) == "strong"
    assert Fixture().route("0.69", .7, pair) == "weak"
    print("PASS: extracted original threshold method; no full package import")
elif name == "carrot":
    import numpy as np
    CarrotRouter = extract("demo/router.py", "CarrotRouter", {"np": np})
    obj = CarrotRouter.__new__(CarrotRouter)
    obj.COSTS = {"cheap": [.1, .1], "strong": [10, 10]}
    obj.id2label = list(obj.COSTS)
    class Tensor:
        def __init__(self, value): self.value = np.array(value)
        def detach(self): return self
        def numpy(self): return self.value
    class Tokenizer:
        eos_token = "eos"
        def __call__(self, *args, **kwargs): return {"input_ids": np.ones((1, 4))}
    obj.tokenizer = obj.input_counter = Tokenizer()
    obj.score_predictor = lambda x: types.SimpleNamespace(logits=Tensor([[0., 4.]]))
    obj.output_counter = lambda x: types.SimpleNamespace(logits=Tensor([[1., 1.]]))
    assert obj.route(["fixture"], 0) == ["strong"]
    assert obj.route(["fixture"], 1) == ["cheap"]
    print("PASS: extracted original routing method with simulated predictions; no weights")
elif name == "graphrouter":
    import torch
    m = load("model/graph_nn.py")
    with torch.no_grad():
        result = m.FeatureAlign(3, 4, 2)(torch.ones(2,4), torch.ones(2,3), torch.ones(3,4))
    assert tuple(result.shape) == (5,4)
    assert torch.isfinite(result).all()
    print("PASS: original FeatureAlign synthetic forward; no trained weights")
elif name == "routerr1":
    m = load("router_r1/llm_agent/route_service.py")
    assert m.check_llm_name("qwen")[0] == "qwen/qwen2.5-7b-instruct"
    assert m.check_llm_name("unknown")[0] == ""
    assert m.check_llm_name("gemma")[1] == .1
    print("PASS: original model-name resolution; no trained policy")
elif name == "skillorchestra":
    m = load("skillorchestra/eval/metrics.py")
    assert m.normalize_answer("The CAT!") == "cat"
    assert m.extract_boxed_answer(r"answer \\boxed{42}") == "42"
    assert m.extract_solution("Final answer: Paris") == "Paris"
    print("PASS: original verifier utility; no learned handbook")
elif name == "xrouter":
    m = load("verl/tools/utils/router_context.py")
    c = m.ConversationContextManager()
    c.append_interaction("a", "model", {"q":"fixture"})
    assert len(c.get_context("a")) == 1
    assert c.get_context("b") == []
    c.clear_context("a")
    assert c.get_context("a") == []
    print("PASS: original context isolation utility; no trained policy")
else:
    raise SystemExit("unknown candidate")
