"""Create the Basic shirt's PBR material and a slot-compatible import template."""
from pathlib import Path
import time

import unreal as u

from convertir_vestuario import require


def prepare(source, destination):
    project = Path(u.Paths.project_dir())
    if not (project / "NPC_MetaHuman_LAB.uproject").is_file():
        raise RuntimeError("Ejecutar exclusivamente en NPC_MetaHuman_LAB.")
    editor = u.get_editor_subsystem(u.EditorAssetSubsystem)
    if editor.list_assets(destination, False, False):
        raise FileExistsError(destination)
    start = time.perf_counter()
    source_mesh = require(u.load_asset(source + "/t_shirt_market"), "malla fuente")
    _, = source_mesh.get_editor_property("static_materials")
    template = require(editor.duplicate_asset(source_mesh.get_path_name(), destination + "/SM_BasicPlantilla"),
                       "copia de la plantilla")
    tools = u.AssetToolsHelpers.get_asset_tools()
    material = require(tools.create_asset("M_BasicPBR", destination, u.Material, u.MaterialFactoryNew()),
                       "material PBR")
    material.set_editor_property("two_sided", True)
    material.set_editor_property("used_with_clothing", True)

    graph = u.MaterialEditingLibrary
    sample_types = u.MaterialSamplerType
    properties = u.MaterialProperty
    mappings = (
        ("TShirt_Diffuse", "RGB", sample_types.SAMPLERTYPE_COLOR, properties.MP_BASE_COLOR),
        ("TShirtAlt_Normal", "RGB", sample_types.SAMPLERTYPE_NORMAL, properties.MP_NORMAL),
        ("TShirt_Rough", "R", sample_types.SAMPLERTYPE_LINEAR_COLOR, properties.MP_ROUGHNESS),
    )
    inputs = []
    for index, (name, channel, sampler, material_input) in enumerate(mappings):
        texture = require(u.load_asset(source + "/" + name), name)
        if material_input == properties.MP_ROUGHNESS:
            texture = require(editor.duplicate_asset(texture.get_path_name(), destination + "/T_BasicRoughness"),
                              "copia lineal de rugosidad")
            texture.set_editor_property("srgb", False)
            texture.set_editor_property("compression_settings", u.TextureCompressionSettings.TC_MASKS)
            require(editor.save_loaded_asset(texture, False), name)
            sampler = sample_types.SAMPLERTYPE_MASKS
        node = require(graph.create_material_expression(material, u.MaterialExpressionTextureSample, -380, index * 250),
                       name)
        node.set_editor_properties({"texture": texture, "sampler_type": sampler})
        require(graph.connect_material_property(node, channel, material_input), str(material_input))
        inputs.append({"property": str(material_input), "channel": channel, "srgb": texture.get_editor_property("srgb"),
                       "texture": texture.get_path_name()})
    graph.recompile_material(material)
    require(editor.save_loaded_asset(material, False), "guardado del material PBR")
    template.set_material(0, material)
    require(editor.save_loaded_asset(template, False), "guardado de la plantilla")
    return template, {"material": material.get_path_name(), "inputs": inputs,
                      "seconds": round(time.perf_counter() - start, 3)}
