"""Build a native render-only Chaos Outfit from a fitted Unreal StaticMesh.

Run inside NPC_MetaHuman_LAB with PythonScriptPlugin and DataflowAgent enabled.
NPC02_JOB points to a JSON file with mesh, body and destination package paths.
"""
import json
import os
from pathlib import Path
import re

import unreal


CLOTH_CLASS = "/Script/ChaosClothAssetEngine.ChaosClothAsset"
OUTFIT_CLASS = "/Script/ChaosOutfitAssetEngine.ChaosOutfitAsset"
CLOTH_TEMPLATE = "/ChaosClothAsset/DF_EmptyClothAssetTemplate.DF_EmptyClothAssetTemplate"
OUTFIT_TEMPLATE = "/ChaosOutfitAsset/MakeResizableOutfitTemplate.MakeResizableOutfitTemplate"


def require(result, operation):
    if not result:
        raise RuntimeError(f"No se pudo completar {operation}.")
    return result


def create_from_template(tool, resource_class, template, destination, name):
    package = tool.call_method(
        "CreateDataflowCompatibleAssetFromTemplate",
        (resource_class, name, destination, template),
    )
    return require(unreal.load_asset(require(package, name)), name)


def graph_for(asset):
    instance = asset.get_editor_property("dataflow_instance")
    return require(instance.get_editor_property("dataflow_asset"), f"grafo de {asset.get_name()}")


def asset_reference(asset):
    return f"{asset.get_class().get_path_name()}'{asset.get_path_name()}'"


def evaluate_and_save(editor, asset):
    name = asset.get_name()
    require(unreal.DataflowBlueprintLibrary.regenerate_asset_from_dataflow(asset, False), name)
    require(len(asset.get_editor_property("materials")), f"materiales de {name}")
    require(len(asset.get_editor_property("lod_info")), f"LOD de {name}")
    require(editor.save_loaded_asset(asset, False), f"guardado de {name}")


def build_cloth(tool, editor, mesh, body, destination, label):
    cloth = create_from_template(tool, CLOTH_CLASS, CLOTH_TEMPLATE, destination, "CA_" + label)
    graph = graph_for(cloth)
    nodes = unreal.DataflowEditorBlueprintLibrary
    require(nodes.add_dataflow_node(
        graph, "FChaosClothAssetStaticMeshImportNode_v2", "DressRender", unreal.Vector2D(-600, 0)
    ), "nodo StaticMeshImport")
    require(nodes.add_dataflow_node(
        graph, "FChaosClothAssetTransferSkinWeightsNode", "DressWeights", unreal.Vector2D(-300, 0)
    ), "nodo TransferSkinWeights")
    settings = (
        ("DressRender", "StaticMesh", asset_reference(mesh)),
        ("DressRender", "bImportSimMesh", "False"),
        ("DressRender", "bImportRenderMesh", "True"),
        ("DressWeights", "SkeletalMesh", asset_reference(body)),
        ("DressWeights", "TargetMeshType", "Render"),
        ("DressWeights", "RenderMeshSourceType", "SkeletalMesh"),
        ("DressWeights", "TransferMethod", "InpaintWeights"),
    )
    for node, prop, value in settings:
        require(nodes.set_dataflow_node_property(graph, node, prop, value), f"{node}.{prop}")
    require(nodes.connect_dataflow_nodes(graph, "DressRender", "Collection", "DressWeights", "Collection"),
            "conexión de la malla a la transferencia")
    require(nodes.connect_dataflow_nodes(graph, "DressWeights", "Collection", "ClothAssetTerminal", "CollectionLods[0]"),
            "conexión de la transferencia al terminal")
    evaluate_and_save(editor, cloth)
    return cloth


def build_outfit(tool, editor, cloth, body, destination, label):
    outfit = create_from_template(tool, OUTFIT_CLASS, OUTFIT_TEMPLATE, destination, "OA_" + label)
    graph = graph_for(outfit)
    size = f'((SourceAsset={asset_reference(cloth)},SizeName="Base",SourceBodyParts=({asset_reference(body)})))'
    require(tool.call_method("SetVariable", (graph, "SizedOutfitSource", size)), "asociación prenda y cuerpo")
    evaluate_and_save(editor, outfit)
    return outfit


def build_wardrobe(editor, outfit, destination, label):
    tools = unreal.AssetToolsHelpers.get_asset_tools()
    wardrobe = require(tools.create_asset(
        "WI_OA_" + label, destination, unreal.MetaHumanWardrobeItem, unreal.MetaHumanWardrobeItemFactory()
    ), "Wardrobe Item")
    ref = wardrobe.get_editor_property("principal_asset")
    path = outfit.get_path_name()
    ref.import_text(f'(Asset="{path}",AssetIdentifier="{path}")')
    wardrobe.set_editor_property("principal_asset", ref)
    wardrobe.set_editor_property("pipeline", unreal.new_object(unreal.MetaHumanOutfitPipeline, outer=wardrobe))
    require(editor.save_loaded_asset(wardrobe, False), "guardado de Wardrobe Item")
    return wardrobe


def main():
    if not (Path(unreal.Paths.project_dir()).resolve() / "NPC_MetaHuman_LAB.uproject").is_file():
        raise RuntimeError("Ejecutar exclusivamente en NPC_MetaHuman_LAB.")
    config = json.loads(Path(os.environ["NPC02_JOB"]).read_text(encoding="utf-8-sig"))
    destination = config["destination"]
    label = destination.rsplit("/", 1)[-1]
    if not re.fullmatch(r"/Game/(?:[A-Za-z0-9_]+/)*NPC02_[A-Za-z0-9_]+", destination):
        raise ValueError("Usa una carpeta de salida nueva con nombre NPC02_* bajo /Game.")
    editor = unreal.get_editor_subsystem(unreal.EditorAssetSubsystem)
    if editor.does_directory_exist(destination):
        raise FileExistsError(destination)
    mesh = unreal.load_asset(config["mesh"])
    body = unreal.load_asset(config["body"])
    if not isinstance(mesh, unreal.StaticMesh) or not isinstance(body, unreal.SkeletalMesh):
        raise TypeError("Se requiere una StaticMesh de la prenda y una SkeletalMesh Full Body.")
    tool = unreal.get_default_object(unreal.DataflowAgentToolset)
    cloth = build_cloth(tool, editor, mesh, body, destination, label)
    outfit = build_outfit(tool, editor, cloth, body, destination, label)
    wardrobe = build_wardrobe(editor, outfit, destination, label)
    unreal.log(f"NPC02_CONVERSION_OK {wardrobe.get_path_name()}")


if __name__ == "__main__":
    main()
