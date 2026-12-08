"""PARAMETRIC F01: read-only metadata inventory in the existing Unreal editor.

Run from NPC_MetaHuman_LAB with PythonScriptPlugin enabled.
PARAMETRIC_F01_JOB points to a JSON manifest:
{"controls": {"epic": ["/Game/.../WI_...", "/Game/.../OA_..."],
              "male": ["/Game/..."], "female": ["/Game/..."]},
 "output": "C:/.../inventory.json"}
Supply actual asset paths. Enable DataflowAgent to record nodes, pin connections
and graph variable defaults. Asset-instance overrides may require C++ inspection.
The probe only reads metadata and writes the requested JSON report.
"""
import json
import os
from pathlib import Path

import unreal as u


def describe(value, depth=0):
    if value is None or isinstance(value, (str, bool, int, float)):
        return value
    if isinstance(value, u.Object):
        return {"path": value.get_path_name(), "class": value.get_class().get_name()}
    if depth < 3 and (isinstance(value, (list, tuple))
                      or type(value).__name__ in ("Array", "Set")):
        return [describe(item, depth + 1) for item in value]
    export = getattr(value, "export_text", None)
    if callable(export):
        return str(export())
    return str(value)


def probe(obj, prop):
    try:
        return {"status": "read", "value": describe(obj.get_editor_property(prop))}
    except Exception as exc:
        return {"status": "unavailable", "reason": str(exc)}


def api_surface(obj, keywords):
    if obj is None:
        return None
    return sorted(name for name in dir(obj)
                  if not name.startswith("_")
                  and any(word in name.lower() for word in keywords))


def inspect_graph(graph, agent):
    result = {"asset": describe(graph),
              "graph_properties": {name: probe(graph, name)
                                   for name in ("nodes", "render_targets", "reference_asset")},
              "graph_api": api_surface(graph, ("node", "variable", "pin", "connect"))}
    if agent is None:
        result["agent"] = {"status": "unavailable", "reason": "DataflowAgent is not loaded"}
        return result
    try:
        result["agent"] = {"status": "read",
                           "structure": json.loads(agent.call_method("GetGraphStructure", (graph,))),
                           "graph_variable_defaults": json.loads(agent.call_method("ListVariables", (graph,)))}
    except Exception as exc:
        result["agent"] = {"status": "unavailable", "reason": str(exc)}
    return result


def inspect_asset(path, registry, agent=None):
    asset = u.load_asset(path)
    if asset is None:
        return {"requested": path, "status": "not_loaded"}
    kind = asset.get_class().get_name()
    result = {"requested": path, "asset": describe(asset), "status": "loaded"}
    props = {
        "MetaHumanWardrobeItem": ("principal_asset", "pipeline"),
        "ChaosOutfitAsset": ("bodies", "pieces", "materials", "lod_info"),
        "ChaosClothAsset": ("materials", "lod_info", "physics_asset"),
        "SkeletalMesh": ("skeleton", "materials", "lod_info", "physics_asset"),
        "StaticMesh": ("static_materials",),
    }.get(kind, ())
    result["properties"] = {name: probe(asset, name) for name in props}
    if kind in ("ChaosOutfitAsset", "ChaosClothAsset"):
        try:
            instance = asset.get_editor_property("dataflow_instance")
            graph = instance.get_editor_property("dataflow_asset")
            result["dataflow"] = inspect_graph(graph, agent) | {
                "instance": describe(instance),
                "instance_properties": {name: probe(instance, name)
                                        for name in ("variable_overrides",)},
            }
        except Exception as exc:
            result["dataflow"] = {"status": "unavailable", "reason": str(exc)}
    elif kind == "Dataflow":
        result["dataflow"] = inspect_graph(asset, agent)
    if kind == "MetaHumanWardrobeItem":
        try:
            pipeline = asset.get_editor_property("pipeline")
            editor_pipeline = pipeline.get_editor_property("editor_pipeline")
            result["pipeline_probe"] = {
                "asset": describe(pipeline),
                "editor_pipeline": describe(editor_pipeline),
                "properties": {name: probe(pipeline, name) for name in
                               ("runtime_material_parameters", "override_materials")},
                "editor_properties": {name: probe(editor_pipeline, name) for name in
                                      ("body_hidden_face_map_texture", "head_hidden_face_map_texture")},
                "api": api_surface(pipeline, ("editor", "pipeline", "mask", "outfit")),
            }
        except Exception as exc:
            result["pipeline_probe"] = {"status": "unavailable", "reason": str(exc)}
    try:
        package = asset.get_path_name().split(".", 1)[0]
        options = u.AssetRegistryDependencyOptions()
        for prop in ("include_soft_package_references", "include_hard_package_references",
                     "include_game_package_references", "include_editor_only_package_references"):
            try:
                options.set_editor_property(prop, True)
            except Exception:
                if prop in ("include_soft_package_references", "include_hard_package_references"):
                    raise
        dependencies = registry.get_dependencies(package, options)
        result["dependencies"] = {"status": "read",
                                  "packages": sorted(str(p) for p in (dependencies or []))}
    except Exception as exc:
        result["dependencies"] = {"status": "unavailable", "reason": str(exc)}
    return result


def main():
    job = json.loads(Path(os.environ["PARAMETRIC_F01_JOB"]).read_text(encoding="utf-8-sig"))
    controls = job["controls"]
    if not isinstance(controls, dict) or not controls:
        raise ValueError("Provide non-empty controls with real asset paths.")
    if any(not isinstance(paths, list) or not paths
           or any(not isinstance(path, str) or not path.startswith("/") for path in paths)
           for paths in controls.values()):
        raise ValueError("Each control must contain a list of explicit Unreal asset paths.")
    output = Path(job["output"]).resolve()
    if output.suffix.lower() != ".json" or output.exists():
        raise ValueError("Choose a new JSON output; existing reports are not overwritten.")
    registry = u.AssetRegistryHelpers.get_asset_registry()
    registry.search_all_assets(True)
    agent_class = getattr(u, "DataflowAgentToolset", None)
    agent = u.get_default_object(agent_class) if agent_class else None
    report = {
        "scope": "metadata only; missing fields are not evidence of absence",
        "api": {name: api_surface(getattr(u, name, None), ("dataflow", "node", "variable", "weight", "mesh", "outfit", "export", "call_method"))
                for name in ("DataflowBlueprintLibrary", "DataflowEditorBlueprintLibrary",
                             "DataflowAgentToolset", "NPC02MeshProbeLibrary",
                             "GeometryScript_BoneWeights")},
        "controls": {},
    }
    for label, paths in controls.items():
        rows = []
        for path in paths:
            try:
                rows.append(inspect_asset(path, registry, agent))
            except Exception as exc:
                rows.append({"requested": path, "status": "error", "reason": str(exc)})
        report["controls"][label] = rows
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("x", encoding="utf-8") as handle:
        json.dump(report, handle, ensure_ascii=False, indent=2)
    u.log("PARAMETRIC_F01_METADATA " + str(output))


if __name__ == "__main__":
    main()
