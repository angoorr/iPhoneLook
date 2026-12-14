import hashlib
import json
from pathlib import Path, PurePosixPath

from graph_contract import topology

root = Path(__file__).resolve().parents[1]

def read(name):
    return json.loads((root/name).read_bytes())

audit = read("manifest/graph-audit.json")
nodes = read("manifest/nodes.json")
original = None
for label, counts in (("Original",(36,40)),("Baseline",(20,16))):
    path = root/f"workflows/{label}.json"
    raw = path.read_bytes()
    graph = json.loads(raw)
    assert hashlib.sha256(raw).hexdigest() == audit[label]["sha256"]
    assert (len(graph["nodes"]),len(graph["links"])) == counts
    topology(graph)
    observed={(n["id"],n["type"],n["mode"]) for n in graph["nodes"]}
    assert observed == {(n["id"],n["type"],n["mode"]) for n in nodes if n["workflow"]==label}
    indexed = {n["id"]:n for n in graph["nodes"]}
    assert not any("lora" in w for w in indexed[5]["widgets_values"] if isinstance(w,dict))
    assert indexed[35]["widgets_values"][-2:] == ["jpeg (no metadata)",93]
    assert all(n["widgets_values"]==[False] for n in graph["nodes"] if n["type"]=="ComfySwitchNode")
    assert f"workflows/{label}.json -text" in (root/".gitattributes").read_text()
    if label == "Original":
        original = indexed

models=read("manifest/assets.lock.json")
assert len(models) == len({a["destination"] for a in models}) == 16
for a in models:
    dest=PurePosixPath(a["destination"])
    assert not dest.is_absolute() and ".." not in dest.parts
    assert len(bytes.fromhex(a["sha256"])) == 32 and a["bytes"]>0
    assert all(url.startswith("https://") for url in a["urls"])
    if not a.get("manual_select"):
        assert original[a["nodes"][0]]["widgets_values"][0] == dest.name
    else:
        assert dest.parts[0]=="loras" and a["requires_token"]=="CIVITAI_TOKEN"
packs=read("manifest/packs.json")
assert len({p["name"] for p in packs}) == 6
assert {p["name"] for p in packs} == ({n["pack"] for n in nodes} - {"ComfyUI"}) | {"koo-nodes-pack"}
print("Verified both original workflow files, their graphs, 6 pinned node packs and 16 asset identities.")
