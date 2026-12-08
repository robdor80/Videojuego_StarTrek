"""Reconstrucción F02 a LOD0 de una prenda con cuerpo fuente conocido.

Ejecutar en UE con PARAMETRIC_F02_JOB apuntando al manifiesto JSON.
Las funciones de plantilla, grafo y armario proceden de la PR #248.
"""

import json
import os
from pathlib import Path
import re
import time

import unreal


CLOTH_TEMPLATE = "/ChaosClothAsset/DF_EmptyClothAssetTemplate.DF_EmptyClothAssetTemplate"
OUTFIT_TEMPLATE = "/ChaosOutfitAsset/MakeResizableOutfitTemplate.MakeResizableOutfitTemplate"
RESIZE_TEMPLATE = "/ChaosOutfitAsset/ResizeOutfitTemplate.ResizeOutfitTemplate"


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


def evaluate(asset):
    name = asset.get_name()
    require(unreal.DataflowBlueprintLibrary.regenerate_asset_from_dataflow(asset, False), name)
    require(len(asset.get_editor_property("materials")), f"materiales de {name}")
    require(len(asset.get_editor_property("lod_info")), f"LOD de {name}")


def transform_values(transform):
    translation = transform.translation
    rotation = transform.rotation
    scale = transform.scale3d
    return (translation.x, translation.y, translation.z, rotation.x, rotation.y, rotation.z, rotation.w,
            scale.x, scale.y, scale.z)


def prepare_skeletal_mesh(mesh, body, destination, label, editor):
    utils = unreal.GeometryScript_AssetUtils
    geometry = unreal.DynamicMesh()
    source = unreal.DynamicMesh()
    lod = unreal.GeometryScriptMeshReadLOD(lod_type=unreal.GeometryScriptLODType.SOURCE_MODEL)
    options = unreal.GeometryScriptCopyMeshFromAssetOptions()
    success = unreal.GeometryScriptOutcomePins.SUCCESS
    _, outcome = utils.copy_mesh_from_static_mesh(mesh, geometry, options, lod)
    require(outcome == success, "copia geométrica LOD0 de la prenda")
    _, outcome = utils.copy_mesh_from_skeletal_mesh(body, source, options, lod)
    require(outcome == success, "lectura LOD0 del cuerpo fuente")
    transfer = unreal.GeometryScriptTransferBoneWeightsOptions(
        transfer_method=unreal.TransferBoneWeightsMethod.INPAINT_WEIGHTS,
        radius_percentage=0.05, normal_threshold=30.0, layered_mesh_support=True,
        num_smoothing_iterations=10, smoothing_strength=0.1,
    )
    weights = unreal.GeometryScript_BoneWeights
    weights.transfer_bone_weights_from_mesh(source, geometry, transfer)
    _, source_bones = weights.get_all_bones_info(source)
    _, transferred_bones = weights.get_all_bones_info(geometry)
    source_bind = [(str(b.name).casefold(), b.parent_index, transform_values(b.local_transform)) for b in source_bones]
    transferred_bind = [(str(b.name).casefold(), b.parent_index, transform_values(b.local_transform))
                        for b in transferred_bones]
    require(len(source_bind) > 1 and source_bind == transferred_bind, "jerarquía y bind transferidos")
    queries = unreal.GeometryScript_MeshQueries
    for index in range(queries.get_num_vertex_i_ds(geometry)):
        if not queries.is_valid_vertex_id(geometry, index):
            continue
        _, influences, valid = weights.get_vertex_bone_weights(geometry, index)
        require(valid and any(i.bone_index > 0 and i.weight > 0 for i in influences)
                and abs(sum(i.weight for i in influences) - 1) < 0.001, f"influencias del vértice {index}")
    slots = mesh.get_editor_property("static_materials")
    materials = {slot.material_slot_name: slot.material_interface for slot in slots}
    settings = unreal.GeometryScriptCreateNewSkeletalMeshAssetOptions(
        materials=materials, use_mesh_bone_proportions=True,
    )
    skeletal, outcome = unreal.GeometryScript_NewAssetUtils.create_new_skeletal_mesh_asset_from_mesh(
        geometry, body.get_editor_property("skeleton"), f"{destination}/SK_{label}", settings,
    )
    require(outcome == success, "creación de Skeletal Mesh")
    component = unreal.SkeletalMeshComponent()
    component.set_skinned_asset_and_update(skeletal)
    require(component.get_num_bones() == len(source_bind), "número de huesos del bind esquelético")
    for index, (bone, parent, transform) in enumerate(source_bind):
        name = component.get_bone_name(index)
        actual = transform_values(component.get_ref_pose_transform(index))
        require(str(name).casefold() == bone and component.get_bone_index(component.get_parent_bone(name)) == parent
                and max(abs(a - b) for a, b in zip(actual, transform, strict=True)) < 0.0001, f"bind de {bone}")
    unreal.log(f"PARAMETRIC_F02_BIND_OK {skeletal.get_name()} bones={len(source_bind)} "
               f"vertices={queries.get_vertex_count(geometry)}")
    skeletal_slots = list(skeletal.get_editor_property("materials"))
    require(len(skeletal_slots) == len(slots), f"número de slots de {skeletal.get_name()}")
    for slot, original in zip(skeletal_slots, slots, strict=True):
        slot.material_interface = original.material_interface
        slot.material_slot_name = original.material_slot_name
    skeletal.set_editor_property("materials", skeletal_slots)
    require(editor.save_loaded_asset(skeletal, False), skeletal.get_name())
    return skeletal


def build_cloth(tool, editor, mesh, body, destination, label, include_sim_mesh=False):
    cloth = create_from_template(
        tool, "/Script/ChaosClothAssetEngine.ChaosClothAsset", CLOTH_TEMPLATE, destination, f"CA_{label}",
    )
    graph = graph_for(cloth)
    nodes = unreal.DataflowEditorBlueprintLibrary
    skeletal = isinstance(mesh, unreal.SkeletalMesh)
    mesh_type = "SkeletalMesh" if skeletal else "StaticMesh"
    require(nodes.add_dataflow_node(
        graph, f"FChaosClothAsset{mesh_type}ImportNode_v2", "DressRender", unreal.Vector2D(-600, 0),
    ), mesh_type + "Import")
    settings = [(mesh_type, mesh.get_path_name()), ("bImportSimMesh", "True" if include_sim_mesh else "False"),
                ("bImportRenderMesh", "True"), ("LODIndex", "0")]
    for prop, value in settings:
        require(nodes.set_dataflow_node_property(graph, "DressRender", prop, value), f"DressRender.{prop}")
    last = "DressRender"
    if not skeletal:
        last = "DressWeights"
        require(nodes.add_dataflow_node(
            graph, "FChaosClothAssetTransferSkinWeightsNode", last, unreal.Vector2D(-300, 0),
        ), last)
        settings = (
            ("SkeletalMesh", body.get_path_name()), ("TargetMeshType", "All" if include_sim_mesh else "Render"),
            ("RenderMeshSourceType", "SkeletalMesh"), ("TransferMethod", "InpaintWeights"),
        )
        for prop, value in settings:
            require(nodes.set_dataflow_node_property(graph, last, prop, value), f"{last}.{prop}")
        require(nodes.connect_dataflow_nodes(graph, "DressRender", "Collection", last, "Collection"),
                "conexión de la transferencia")
    require(nodes.connect_dataflow_nodes(graph, last, "Collection", "ClothAssetTerminal", "CollectionLods[0]"),
            "conexión al terminal de Cloth")
    evaluate(cloth)
    require(editor.save_loaded_asset(cloth, False), cloth.get_name())
    return cloth


def build_outfit(tool, editor, cloth, body, size, destination, label):
    outfit = create_from_template(
        tool, "/Script/ChaosOutfitAssetEngine.ChaosOutfitAsset", OUTFIT_TEMPLATE, destination, f"OA_{label}",
    )
    source = f'((SourceAsset={asset_reference(cloth)},SizeName="{size}",SourceBodyParts=({asset_reference(body)})))'
    require(tool.call_method("SetVariable", (graph_for(outfit), "SizedOutfitSource", source)), "talla y cuerpo fuente")
    evaluate(outfit)
    require(editor.save_loaded_asset(outfit, False), outfit.get_name())
    return outfit


def build_wardrobe(editor, outfit, destination, label):
    tools = unreal.AssetToolsHelpers.get_asset_tools()
    item = require(tools.create_asset(
        f"WI_OA_{label}", destination, unreal.MetaHumanWardrobeItem, unreal.MetaHumanWardrobeItemFactory(),
    ), "Wardrobe Item")
    reference = item.get_editor_property("principal_asset")
    path = outfit.get_path_name()
    reference.import_text(f'(Asset="{path}",AssetIdentifier="{path}")')
    item.set_editor_property("principal_asset", reference)
    item.set_editor_property("pipeline", unreal.new_object(unreal.MetaHumanOutfitPipeline, outer=item))
    require(editor.save_loaded_asset(item, False), item.get_name())
    return item


def resize_outfit(tool, outfit, target, label, recalculate_normals=True):
    generated = unreal.new_object(unreal.ChaosOutfitAsset, name=f"Resize_{label}")
    require(tool.call_method("AssignDataflowTemplate", (generated, RESIZE_TEMPLATE)), "plantilla de Resize")
    graph = graph_for(generated)
    options = (
        ("ResizableOutfit", outfit.get_path_name()), ("TargetBody", target.get_path_name()),
        ("TransferSkinWeights", "True"), ("GenerateLOD0Only", "True"), ("StripSimMesh", "True"),
        ("RecalculateRenderNormals", "True" if recalculate_normals else "False"),
    )
    for key, value in options:
        require(tool.call_method("SetVariable", (graph, key, value)), key)
    evaluate(generated)
    return generated


def convert(job):
    if Path(unreal.Paths.get_project_file_path()).stem != "NPC_MetaHuman_LAB":
        raise RuntimeError("Ejecutar en NPC_MetaHuman_LAB.")
    destination = job["destination"]
    if not re.fullmatch(r"/Game/(?:[A-Za-z0-9_]+/)*F02_[AB]_[A-Za-z0-9_]+", destination):
        raise ValueError(f"Carpeta de salida F02 inválida: {destination}")
    label = destination.rsplit("/", 1)[-1]
    route = label.split("_", 2)[1]
    size = job["size"]
    if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_]*", size):
        raise ValueError(f"Talla inválida: {size}")
    editor = unreal.get_editor_subsystem(unreal.EditorAssetSubsystem)
    if editor.list_assets(destination, True, False):
        raise FileExistsError(destination)
    mesh = unreal.load_asset(job["mesh"])
    body = unreal.load_asset(job["body"])
    if not isinstance(mesh, unreal.StaticMesh) or not isinstance(body, unreal.SkeletalMesh):
        raise TypeError("Se requiere Static Mesh de prenda y Skeletal Mesh de cuerpo fuente.")
    tool = unreal.get_default_object(unreal.DataflowAgentToolset)
    start = time.perf_counter()
    # La copia local sirve como entrada común y permite sustituir un material por slot.
    working_mesh = require(editor.duplicate_loaded_asset(mesh, f"{destination}/SM_{label}"), "copia de geometría")
    for slot, path in job.get("materials", {}).items():
        material = unreal.load_asset(path)
        if not isinstance(material, unreal.MaterialInterface):
            raise TypeError(path)
        if not 0 <= int(slot) < len(working_mesh.get_editor_property("static_materials")):
            raise IndexError(slot)
        working_mesh.set_material(int(slot), material)
    require(editor.save_loaded_asset(working_mesh, False), working_mesh.get_name())
    prepared = working_mesh
    if route == "B":
        prepared = prepare_skeletal_mesh(working_mesh, body, destination, label, editor)
    preparation = time.perf_counter() - start
    cloth = build_cloth(tool, editor, prepared, body, destination, label, job.get("include_sim_mesh", route == "A"))
    outfit = build_outfit(tool, editor, cloth, body, size, destination, label)
    item = build_wardrobe(editor, outfit, destination, label)
    return {
        "input": working_mesh.get_path_name(), "prepared": prepared.get_path_name(),
        "cloth": cloth.get_path_name(), "outfit": outfit.get_path_name(), "item": item.get_path_name(),
        "preparation_seconds": round(preparation, 3), "seconds": round(time.perf_counter() - start, 3),
    }


def main():
    manifest = json.loads(Path(os.environ["PARAMETRIC_F02_JOB"]).read_text(encoding="utf-8-sig"))
    output = Path(manifest["output"])
    results = {}
    for name, job in manifest["jobs"].items():
        results[name] = convert(job)
        output.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
        unreal.log(f"PARAMETRIC_F02_OK {name} {results[name]['item']}")


if __name__ == "__main__":
    main()
