"""Build a native render-only Chaos Outfit from a fitted Unreal StaticMesh.

Run inside NPC_MetaHuman_LAB with PythonScriptPlugin and DataflowAgent enabled.
NPC02_JOB points to a JSON file with a destination and one or more fitted sizes.
"""
import hashlib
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


def build_cloth(tool, editor, mesh, body, destination, label, transfer_method):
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
        ("DressWeights", "TransferMethod", transfer_method),
    )
    for node, prop, value in settings:
        require(nodes.set_dataflow_node_property(graph, node, prop, value), f"{node}.{prop}")
    require(nodes.connect_dataflow_nodes(graph, "DressRender", "Collection", "DressWeights", "Collection"),
            "conexión de la malla a la transferencia")
    require(nodes.connect_dataflow_nodes(graph, "DressWeights", "Collection", "ClothAssetTerminal", "CollectionLods[0]"),
            "conexión de la transferencia al terminal")
    evaluate_and_save(editor, cloth)
    return cloth


def configure_outfit(tool, outfit, sizes):
    graph = graph_for(outfit)
    lods = len(sizes[0][1].get_editor_property("lod_info"))
    sources = []
    for name, cloth, body in sizes:
        if len(cloth.get_editor_property("lod_info")) != lods:
            raise ValueError(f"{name}: todas las tallas deben usar el mismo número de LOD.")
        sources.append(
            f'(SourceAsset={asset_reference(cloth)},SizeName="{name}",SourceBodyParts=({asset_reference(body)}))'
        )
    require(tool.call_method("SetVariable", (graph, "SizedOutfitSource", "(" + ",".join(sources) + ")")),
            "asociación de tallas y cuerpos")


def build_outfit(tool, editor, sizes, destination, label):
    outfit = create_from_template(tool, OUTFIT_CLASS, OUTFIT_TEMPLATE, destination, "OA_" + label)
    configure_outfit(tool, outfit, sizes)
    evaluate_and_save(editor, outfit)
    return outfit


def resolve_body_mask(value):
    path = Path(value).resolve()
    if not path.is_file() or path.suffix.lower() != '.png':
        raise ValueError('body_hidden_face_map requiere un PNG generado por el conversor.')
    report = json.loads(path.with_suffix('.json').read_text(encoding='utf-8'))
    if report.get('mode', 'strict') != 'strict':
        raise ValueError('Una máscara regional es un diagnóstico y requiere validación visual en su Outfit.')
    if report.get('candidate') is not True or report.get('png_sha256') != hashlib.sha256(path.read_bytes()).hexdigest():
        raise ValueError('La máscara no tiene una comprobación geométrica válida o ha cambiado.')
    require(getattr(unreal, 'NPC02MeshProbeLibrary', None), 'complemento NPC02MeshProbe')
    return path


def import_body_mask(path, destination, label, editor):
    task = unreal.AssetImportTask()
    task.filename = str(path)
    task.destination_path = destination
    task.destination_name = 'T_BodyHidden_' + label
    task.automated = True
    task.save = False
    unreal.AssetToolsHelpers.get_asset_tools().import_asset_tasks([task])
    texture, = [asset for asset in task.get_objects() if isinstance(asset, unreal.Texture2D)]
    texture.set_editor_properties({
        'srgb': False,
        'mip_gen_settings': unreal.TextureMipGenSettings.TMGS_NO_MIPMAPS,
        'filter': unreal.TextureFilter.TF_NEAREST,
        'compression_settings': unreal.TextureCompressionSettings.TC_GRAYSCALE,
    })
    require(editor.save_loaded_asset(texture, False), 'guardado de la máscara corporal')
    return texture


def build_wardrobe(editor, outfit, destination, label, body_mask=None):
    tools = unreal.AssetToolsHelpers.get_asset_tools()
    wardrobe = require(tools.create_asset(
        "WI_OA_" + label, destination, unreal.MetaHumanWardrobeItem, unreal.MetaHumanWardrobeItemFactory()
    ), "Wardrobe Item")
    ref = wardrobe.get_editor_property("principal_asset")
    path = outfit.get_path_name()
    ref.import_text(f'(Asset="{path}",AssetIdentifier="{path}")')
    wardrobe.set_editor_property("principal_asset", ref)
    wardrobe.set_editor_property("pipeline", unreal.new_object(unreal.MetaHumanOutfitPipeline, outer=wardrobe))
    if body_mask is not None:
        texture = import_body_mask(body_mask, destination, label, editor)
        require(unreal.NPC02MeshProbeLibrary.set_body_hidden_face_map(wardrobe, texture),
                'asignación nativa del Body Hidden Face Map')
    require(editor.save_loaded_asset(wardrobe, False), "guardado de Wardrobe Item")
    return wardrobe


def import_fitted_mesh(fbx, materials, destination, name, editor):
    task = unreal.AssetImportTask()
    task.filename = str(fbx)
    task.destination_path = destination
    task.destination_name = "SM_" + name
    task.automated = True
    task.save = False
    options = unreal.FbxImportUI()
    options.import_mesh = True
    options.import_as_skeletal = False
    options.import_materials = False
    options.import_textures = False
    options.automated_import_should_detect_type = False
    options.mesh_type_to_import = unreal.FBXImportType.FBXIT_STATIC_MESH
    options.static_mesh_import_data.set_editor_properties({
        "combine_meshes": True,
        "normal_import_method": unreal.FBXNormalImportMethod.FBXNIM_IMPORT_NORMALS,
    })
    task.options = options
    unreal.AssetToolsHelpers.get_asset_tools().import_asset_tasks([task])
    mesh, = [asset for asset in task.get_objects() if isinstance(asset, unreal.StaticMesh)]
    names = [str(slot.material_slot_name) for slot in mesh.get_editor_property("static_materials")]
    missing = [slot for slot in names if not materials.get(slot)]
    if not names or missing:
        raise ValueError(f"{name}: faltan materiales para {missing or 'todos los slots'}.")
    for index, slot in enumerate(names):
        mesh.set_material(index, materials[slot])
    require(editor.save_loaded_asset(mesh, False), f"guardado de {mesh.get_name()}")
    return mesh


def resolve_sizes(config):
    if "sizes" in config:
        if {"mesh", "body"} & config.keys():
            raise ValueError("Usa sizes o la configuración anterior mesh/body.")
        entries = config["sizes"]
    else:
        entries = [{"name": "Base", "mesh": config["mesh"], "body": config["body"]}]
    if not isinstance(entries, list) or not entries:
        raise ValueError("sizes debe contener al menos una talla.")
    sizes = []
    names = set()
    for entry in entries:
        name = entry["name"]
        if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_]{0,47}", name) or name.casefold() in names:
            raise ValueError(f"Nombre de talla no válido o repetido: {name}")
        names.add(name.casefold())
        inputs = set(entry) & {"mesh", "cloth", "fbx"}
        if len(inputs) != 1:
            raise ValueError(f"{name}: configura una StaticMesh, un Cloth Asset o un FBX.")
        kind, = inputs
        body = unreal.load_asset(entry["body"])
        if not isinstance(body, unreal.SkeletalMesh):
            raise TypeError(f"{name}: se requiere una SkeletalMesh Full Body.")
        materials = {}
        if kind == "fbx":
            garment = Path(entry["fbx"]).resolve()
            if not garment.is_file() or garment.suffix.lower() != ".fbx":
                raise ValueError(f"{name}: se requiere un FBX existente.")
            if 'material_template' in entry:
                template = unreal.load_asset(entry['material_template'])
                if not isinstance(template, unreal.StaticMesh):
                    raise TypeError(f"{name}: material_template debe ser una StaticMesh.")
                materials = {str(slot.material_slot_name): slot.material_interface
                             for slot in template.get_editor_property("static_materials")}
            for slot, path in entry.get('material_map', {}).items():
                material = unreal.load_asset(path)
                if not isinstance(material, unreal.MaterialInterface):
                    raise TypeError(f"{name}: {slot} requiere un MaterialInterface.")
                materials[slot] = material
            if not materials:
                raise ValueError(f"{name}: configura material_template o material_map para el FBX.")
        else:
            garment = unreal.load_asset(entry[kind])
            if not isinstance(garment, unreal.StaticMesh if kind == "mesh" else unreal.ChaosClothAsset):
                raise TypeError(f"{name}: tipo de recurso de prenda incorrecto.")
        if "fit_report" in entry:
            report = json.loads(Path(entry["fit_report"]).read_text(encoding="utf-8-sig"))
            if report.get('accepted') is False:
                raise ValueError(f"{name}: preparación geométrica rechazada.")
            if kind == 'fbx' and 'fbx_sha256' in report:
                if report['fbx_sha256'] != hashlib.sha256(garment.read_bytes()).hexdigest():
                    raise ValueError(f"{name}: el informe de ajuste corresponde a otro FBX.")
            if (report["intersections_after"] or report["nonmanifold_edges"] or report["degenerate_faces"]
                    or report.get("self_contacts_after", 0)):
                raise ValueError(f"{name}: el informe de ajuste tiene incidencias pendientes.")
        sizes.append((name, garment, body, materials))
    return sizes


def convert(config):
    if not (Path(unreal.Paths.project_dir()).resolve() / "NPC_MetaHuman_LAB.uproject").is_file():
        raise RuntimeError("Ejecutar exclusivamente en NPC_MetaHuman_LAB.")
    transfer_method = config.get("transfer_method", "InpaintWeights")
    if transfer_method not in ("InpaintWeights", "ClosestPointOnSurface"):
        raise ValueError(f"Método de transferencia de pesos desconocido: {transfer_method}")
    destination = config["destination"]
    label = destination.rsplit("/", 1)[-1]
    if not re.fullmatch(r"/Game/(?:[A-Za-z0-9_]+/)*NPC02_[A-Za-z0-9_]+", destination):
        raise ValueError("Usa una carpeta de salida nueva con nombre NPC02_* bajo /Game.")
    editor = unreal.get_editor_subsystem(unreal.EditorAssetSubsystem)
    if editor.does_directory_exist(destination) and editor.list_assets(destination, False, False):
        raise FileExistsError(destination)
    sizes = resolve_sizes(config)
    body_mask = resolve_body_mask(config['body_hidden_face_map']) if 'body_hidden_face_map' in config else None
    tool = unreal.get_default_object(unreal.DataflowAgentToolset)
    sources = []
    for name, garment, body, materials in sizes:
        if isinstance(garment, Path):
            garment = import_fitted_mesh(garment, materials, destination, label + '_' + name, editor)
        cloth = garment
        if isinstance(garment, unreal.StaticMesh):
            cloth_label = label if len(sizes) == 1 else label + "_" + name
            cloth = build_cloth(tool, editor, garment, body, destination, cloth_label, transfer_method)
        sources.append((name, cloth, body))
    outfit = build_outfit(tool, editor, sources, destination, label)
    wardrobe = build_wardrobe(editor, outfit, destination, label, body_mask)
    unreal.log(f"NPC02_CONVERSION_OK {wardrobe.get_path_name()} {[name for name, _, _ in sources]}")
    return wardrobe


def main():
    config = json.loads(Path(os.environ["NPC02_JOB"]).read_text(encoding="utf-8-sig"))
    convert(config)


if __name__ == "__main__":
    main()
