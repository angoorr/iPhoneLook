
"""iPhoneKoO graph invariants shared by static validation and CPU browser evidence."""
from collections import defaultdict, deque
from workflow_export import stages

BUNDLE_SHA256 = "b6f9a241e34fe407a2b57f549bb5bed41b973f930ed3e61603083835b3385f72"


def topology(workflow):
    result = {}
    for scope in stages(workflow):
        graph_id = scope.get("id", "root") if scope is not workflow else "root"
        assert graph_id not in result
        nodes = {str(node["id"]):node for node in scope["nodes"]}
        assert len(nodes) == len(scope["nodes"])
        boundaries = {}
        if scope is not workflow:
            boundaries = {str(scope["inputNode"]["id"]): {"outputs":scope["inputs"]},
                          str(scope["outputNode"]["id"]): {"inputs":scope["outputs"]}}
        ports = {**nodes,**boundaries}
        edges = {}
        successors = defaultdict(list)
        incoming = dict.fromkeys(ports,0)
        for raw in scope["links"]:
            x=raw if isinstance(raw,list) else [raw[k] for k in ("id","origin_id","origin_slot","target_id","target_slot","type")]
            id,a,i,b,j,kind=x
            a,b=str(a),str(b)
            output,input_ = ports[a]["outputs"][i],ports[b]["inputs"][j]
            assert id in (output.get("links") or output.get("linkIds") or []), (graph_id,id,"output")
            assert id==input_.get("link") or id in (input_.get("linkIds") or []), (graph_id,id,"input")
            assert id not in edges
            # Use port names in addition to the link identity. The pinned serializer can compact
            # unconnected widget sockets without changing the active named ports.
            edges[id]=(a,output["name"],b,input_["name"],kind)
            successors[a].append(b)
            incoming[b]+=1
        queue=deque(a for a in incoming if not incoming[a])
        seen=0
        while queue:
            seen+=1
            for b in successors[queue.popleft()]:
                incoming[b]-=1
                if incoming[b]==0: queue.append(b)
        assert seen == len(ports), graph_id
        result[graph_id]=({id: (n["type"],n["mode"]) for id,n in nodes.items()},edges)
    return result


def check_presentation(source, actual):
    observed = {str(n["id"]):n for n in actual}
    assert len(observed) == len(source["nodes"]) == len(actual)
    for node in source["nodes"]:
        live = observed[str(node["id"])]
        assert live["pos"] == node["pos"], (node["id"], "position")
        assert live["size"][0] >= node["size"][0] - 0.01, (node["id"], "width")


def check_prompt(source, compiled):
    original = {n["id"]:n for n in source["nodes"]}
    for id, key in ((1,"unet_name"),(2,"clip_name"),(3,"vae_name")):
        assert compiled[str(id)]["inputs"][key] == original[id]["widgets_values"][0]
    assert compiled["2"]["inputs"]["type"] == "krea2"
    assert not any(k.startswith("lora_") for k in compiled["5"]["inputs"])
    sampler = compiled["13"]["inputs"]
    assert [sampler[k] for k in ("steps","cfg","sampler_name","scheduler","denoise")] == [8,1,"euler","simple",1]
    jpeg = compiled["35"]["inputs"]
    assert jpeg["format"] == "jpeg (no metadata)" and jpeg["quality"] == 93
    assert compiled["34"]["class_type"] == "SaveImage"
    for id in (7,27,33,41):
        if id in original:
            assert compiled[str(id)]["inputs"]["switch"] is False
    if 41 in original:
        assert compiled["41"]["inputs"]["on_false"] == ["13",0]
        assert compiled["41"]["inputs"]["on_true"] == ["40",1]
        assert compiled["14"]["inputs"]["samples"] == ["41",0]
        assert compiled["24"]["inputs"]["model_name"] == original[24]["widgets_values"][0]
        assert compiled["30"]["inputs"]["model"] == original[30]["widgets_values"][0]
        assert compiled["31"]["inputs"]["model"] == original[31]["widgets_values"][0]
        seed = compiled["32"]["inputs"]
        assert [seed[k] for k in ("color_correction","temporal_overlap","prepend_frames")] == ["lab",0,0]
        assert all(type(seed[k]) is int for k in ("temporal_overlap","prepend_frames"))
        assert compiled["37"]["inputs"]["sampling"] == "flow"


def representation_differences(source, actual):
    try:
        assert topology(source) == topology(actual), "Saved graph nodes, modes or named links changed"
        new = {n["id"]:n for n in actual["nodes"]}
        for n in source["nodes"]:
            if n["id"] in (1,2,3,5,6,7,12,13,24,26,27,29,30,31,32,33,34,35,37,38,39,40,41):
                expected = n.get("widgets_values",[])
                if n["id"] == 37 and expected == [2.95]:
                    # The pinned core adds the optional selector with its upstream default.
                    expected = [2.95,"flow"]
                assert expected == new[n["id"]].get("widgets_values",[]), (n["id"],"saved widgets")
    except (AssertionError,KeyError,IndexError,TypeError,ValueError) as error:
        return [{"path":"workflow.graph","change":"contract failure","detail":str(error)}]
    return []
