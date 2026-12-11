"""Read pinned Git blobs without executing upstream code."""
import ast
import hashlib
import json
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

CANDIDATES = {
    "jev": ("JevAgentHarness/JevAgentHarness", "f2932199e1ef1d9f089b51d39430c87be0f560b5", "src/"),
    "switchyard": ("NVIDIA-NeMo/Switchyard", "f4ecad910e0a6889870ae638f1f7964566729d65", "crates/libsy/"),
    "gh-aw": ("githubnext/gh-aw-router", "b0fe002cb3379af68cc28a7310c7e452ff86c22b", "src/"),
    "amplifier": ("microsoft/amplifier-bundle-routing-matrix", "2d25dd3ac991790f0ac912a0eb5e5c3e14bb0dcd", "modules/"),
}

def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args])

def measure(root, name):
    repo, sha, scope = CANDIDATES[name]
    if git(root, "rev-parse", "HEAD").decode().strip() != sha:
        raise ValueError("snapshot mismatch")
    groups = defaultdict(lambda: {"files": 0, "bytes": 0, "physical_lines": 0})
    rows = []
    manifests = []
    for item in git(root, "ls-tree", "-r", "-z", sha).split(b"\0"):
        if not item:
            continue
        metadata, path = item.split(b"\t", 1)
        mode, kind, oid = metadata.decode().split()
        path = path.decode("utf-8")
        if kind != "blob" or mode not in ("100644", "100755"):
            continue
        suffix = Path(path).suffix
        if Path(path).name in {"pyproject.toml", "Cargo.toml", "Cargo.lock", "uv.lock", "requirements.lock", "package.json", "package-lock.json", "requirements.txt"}:
            manifests.append({"path": path, "git_blob": oid})
        if suffix not in {".py", ".rs", ".ts", ".js", ".go", ".tsx", ".jsx"}:
            continue
        data = git(root, "cat-file", "blob", oid)
        parts = Path(path).parts
        test_path = any(p in {"tests", "test", "__tests__"} for p in parts) or Path(path).name.startswith("test_")
        group = ("selected_test_paths" if test_path else "selected_other_paths") if path.startswith(scope) else "outside_selected_scope"
        g = groups[group]
        g["files"] += 1
        g["bytes"] += len(data)
        g["physical_lines"] += len(data.splitlines())
        row = {"path": path, "group": group, "bytes": len(data), "physical_lines": len(data.splitlines()), "sha256": hashlib.sha256(data).hexdigest()}
        if suffix == ".py":
            try:
                tree = ast.parse(data)
                row["python_import_roots"] = sorted({n.names[0].name.split(".")[0] for n in ast.walk(tree) if isinstance(n, ast.Import) and n.names} | {n.module.split(".")[0] for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module and not n.level})
            except (SyntaxError, ValueError):
                row["python_parse"] = "GAP"
        rows.append(row)
    return {"candidate": name, "repository": repo, "commit": sha, "scope": scope, "groups": dict(groups), "manifests": manifests, "files": rows, "limitations": ["physical LOC only; colocated tests may be in other paths", "manifest inventory is not dependency closure", "no upstream code executed"]}

if __name__ == "__main__":
    name, root = sys.argv[1:]
    report = measure(Path(root), name)
    out = Path("audit-results")
    out.mkdir(exist_ok=True)
    (out / (name + ".json")).write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({k:v for k,v in report.items() if k != "files"}, indent=2))
