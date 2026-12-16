"""Build the reusable Galaxy exterior and Enterprise-D presentation from M11 assets."""

import json
from pathlib import Path

import unreal as ue


PROFILE = Path(__file__).with_name("EnterpriseD.json")
ROOT = "/Game/Ships/Galaxy/EnterpriseD"
ASSETS = ue.get_editor_subsystem(ue.EditorAssetSubsystem)
TOOLS = ue.AssetToolsHelpers.get_asset_tools()
EDIT = ue.MaterialEditingLibrary


def require(result, message):
    if not result:
        raise RuntimeError(message)
    return result


def asset(path):
    return require(ASSETS.load_asset(path), f"Missing asset {path}")


def create(name, cls, factory):
    return require(TOOLS.create_asset(name, ROOT, cls, factory), f"Cannot create {name}")


def save(item):
    require(ASSETS.save_loaded_asset(item, False), f"Cannot save {item.get_path_name()}")


class MaterialGraph:
    def __init__(self, name, masked=False):
        self.item = create(f"M_Ship{name}", ue.Material, ue.MaterialFactoryNew())
        self.item.set_editor_properties({"two_sided": True, "used_with_nanite": True})
        if masked:
            self.item.set_editor_properties({"blend_mode": ue.BlendMode.BLEND_MASKED,
                                             "opacity_mask_clip_value": 0.3})
        self.row = 0

    def node(self, kind, x=-640, **properties):
        result = require(EDIT.create_material_expression(self.item, kind, x, self.row),
                         f"Cannot create {kind}")
        self.row += 180
        result.set_editor_properties(properties)
        return result

    def texture(self, name, texture, kind=ue.MaterialSamplerType.SAMPLERTYPE_COLOR):
        return self.node(ue.MaterialExpressionTextureSampleParameter2D,
                         parameter_name=name, texture=texture, sampler_type=kind)

    def scalar(self, name, value):
        return self.node(ue.MaterialExpressionScalarParameter, parameter_name=name, default_value=value)

    def vector(self, name, rgb):
        return self.node(ue.MaterialExpressionVectorParameter, parameter_name=name,
                         default_value=ue.LinearColor(*rgb, 1))

    def connect(self, expression, output, property_name):
        require(EDIT.connect_material_property(expression, output, property_name),
                f"Cannot connect {property_name}")

    def custom(self, code, inputs, target=ue.MaterialProperty.MP_EMISSIVE_COLOR):
        declarations = []
        for name, _, _ in inputs:
            declaration = ue.CustomInput()
            declaration.set_editor_property("input_name", name)
            declarations.append(declaration)
        output = self.node(ue.MaterialExpressionCustom, x=-220, code=code,
                           output_type=ue.CustomMaterialOutputType.CMOT_FLOAT3,
                           inputs=declarations)
        for name, expression, channel in inputs:
            require(EDIT.connect_material_expressions(expression, channel, output, name),
                    f"Cannot connect custom input {name}")
        self.connect(output, "", target)

    def finish(self):
        EDIT.recompile_material(self.item)
        save(self.item)
        return self.item


def instance(name, parent, textures=None, scalars=None, vectors=None):
    item = create(f"MI_EnterpriseD_{name}", ue.MaterialInstanceConstant,
                  ue.MaterialInstanceConstantFactoryNew())
    EDIT.set_material_instance_parent(item, parent)
    for property_name, kind, overrides in (
        ("texture_parameter_values", ue.TextureParameterValue, textures),
        ("scalar_parameter_values", ue.ScalarParameterValue, scalars),
        ("vector_parameter_values", ue.VectorParameterValue, vectors),
    ):
        values = []
        for parameter, value in (overrides or {}).items():
            info = ue.MaterialParameterInfo()
            info.set_editor_property("name", parameter)
            entry = kind()
            entry.set_editor_properties({"parameter_info": info, "parameter_value": value})
            values.append(entry)
        if values:
            item.set_editor_property(property_name, values)
    EDIT.update_material_instance(item)
    save(item)
    return item


def materials(texture, profile):
    hull = MaterialGraph("Hull")
    albedo = hull.texture("Albedo", texture[0])
    hull.custom(
        "return saturate(lerp(Albedo, dot(Albedo, float3(0.2126, 0.7152, 0.0722)), Desaturation) * CoatGain);",
        [("Albedo", albedo, "RGB"),
         ("Desaturation", hull.scalar("Albedo Desaturation", 0.91), ""),
         ("CoatGain", hull.scalar("Coat Gain", 1.52), "")],
        ue.MaterialProperty.MP_BASE_COLOR)
    hull.connect(hull.texture("Normal", texture[3], ue.MaterialSamplerType.SAMPLERTYPE_NORMAL),
                 "RGB", ue.MaterialProperty.MP_NORMAL)
    surface = hull.texture("Roughness Map", texture[1], ue.MaterialSamplerType.SAMPLERTYPE_LINEAR_COLOR)
    hull.connect(surface, "G", ue.MaterialProperty.MP_ROUGHNESS)
    hull.connect(hull.scalar("Metallic", 0.19), "", ue.MaterialProperty.MP_METALLIC)
    hull.connect(hull.scalar("Specular", 0.45), "", ue.MaterialProperty.MP_SPECULAR)
    hull.custom(
        """
        float red = max(0, Map.r - max(Map.g, Map.b));
        float blue = max(0, Map.b - Map.r);
        float3 neutral = max(0, Map - float3(red, blue * 0.3, blue));
        float2 rim = min(UV - DishUVMin.xy, DishUVMax.xy - UV);
        float inset = smoothstep(0, 0.002, min(rim.x, rim.y)) * (1 - saturate(4 * blue));
        float relief = 0.46 + 0.54 * dot(Albedo, float3(0.2126, 0.7152, 0.0722));
        return pow(saturate(red), 0.78) * RedTint * RedGain
            + pow(saturate(blue), 0.87) * BlueTint * BlueGain + neutral * OtherGain
            + inset * DishTint * DishGain * relief;
        """,
        [
            ("Map", hull.texture("Emission Map", texture[2]), "RGB"),
            ("UV", hull.node(ue.MaterialExpressionTextureCoordinate), ""),
            ("Albedo", albedo, "RGB"),
            ("RedTint", hull.vector("Red Tint", (1.0, 0.035, 0.015)), "RGB"),
            ("BlueTint", hull.vector("Blue Tint", (0.045, 0.28, 1.0)), "RGB"),
            ("RedGain", hull.scalar("Red Gain", 0.9), ""),
            ("BlueGain", hull.scalar("Blue Gain", 0.85), ""),
            ("OtherGain", hull.scalar("Other Gain", 0.38), ""),
            ("DishTint", hull.vector("Dish Tint", (1.0, 0.59, 0.25)), "RGB"),
            ("DishGain", hull.scalar("Dish Gain", 0.0), ""),
            ("DishUVMin", hull.vector("Dish UV Minimum", (0, 0, 0)), "RGB"),
            ("DishUVMax", hull.vector("Dish UV Maximum", (0, 0, 0)), "RGB"),
        ])
    hull_master = hull.finish()

    windows = MaterialGraph("Windows", masked=True)
    window_base = windows.texture("Albedo", texture[9])
    windows.connect(window_base, "RGB", ue.MaterialProperty.MP_BASE_COLOR)
    windows.connect(window_base, "A", ue.MaterialProperty.MP_OPACITY_MASK)
    windows.connect(windows.scalar("Roughness", 0.58), "", ue.MaterialProperty.MP_ROUGHNESS)
    windows.custom(
        "return dot(Map, float3(0.2126, 0.7152, 0.0722)) * Tint * Gain;",
        [
            ("Map", windows.texture("Emission Map", texture[10]), "RGB"),
            ("Tint", windows.vector("Window Tint", (1.0, 0.73, 0.43)), "RGB"),
            ("Gain", windows.scalar("Window Gain", 2.15), ""),
        ])
    window_master = windows.finish()

    markings = MaterialGraph("Markings", masked=True)
    decal = markings.texture("Albedo", texture[5])
    markings.connect(decal, "RGB", ue.MaterialProperty.MP_BASE_COLOR)
    markings.connect(decal, "A", ue.MaterialProperty.MP_OPACITY_MASK)
    markings.connect(markings.scalar("Roughness", 0.6), "", ue.MaterialProperty.MP_ROUGHNESS)
    markings.connect(markings.scalar("Specular", 0.06), "", ue.MaterialProperty.MP_SPECULAR)
    markings_master = markings.finish()
    dish_min, dish_max = profile["deflector_inset_uv0"]
    return {
        "10": instance("Hull", hull_master),
        "10_nacelle_58": instance("NacellePort", hull_master, scalars={"Red Gain": 5.2, "Blue Gain": 2.45}),
        "10_nacelle_60": instance("NacelleStarboard", hull_master, scalars={"Red Gain": 5.2, "Blue Gain": 2.45}),
        "10_deflector": instance("DeflectorHull", hull_master,
                                 scalars={"Blue Gain": 1.23, "Dish Gain": 0.70},
                                 vectors={"Dish UV Minimum": ue.LinearColor(*dish_min, 0, 1),
                                          "Dish UV Maximum": ue.LinearColor(*dish_max, 0, 1)}),
        "24": instance("Windows", window_master),
        "25": instance("Decals", markings_master),
        "26": instance("Markings26", markings_master, {"Albedo": texture[8]}),
        "33": instance("Markings33", markings_master, {"Albedo": texture[6]}),
        "34": instance("Markings34", markings_master, {"Albedo": texture[7]}),
    }


def create_blueprint(profile, meshes, finish_materials):
    factory = ue.BlueprintFactory()
    factory.set_editor_property("parent_class", ue.Actor.static_class())
    blueprint = create("BP_EnterpriseD_Exterior", ue.Blueprint, factory)
    subobjects = ue.get_engine_subsystem(ue.SubobjectDataSubsystem)
    library = ue.SubobjectDataBlueprintFunctionLibrary
    handles = subobjects.k2_gather_subobject_data_for_blueprint(blueprint)
    root = next(handle for handle in handles if library.is_default_scene_root(library.get_data(handle)))

    def component(parent, kind, name):
        handle, failure = subobjects.add_new_subobject(ue.AddNewSubobjectParams(
            parent_handle=parent, new_class=kind, blueprint_context=blueprint))
        require(library.is_handle_valid(handle), f"Cannot add {name}: {failure}")
        subobjects.rename_subobject(handle, ue.Text(name))
        template = library.get_object_for_blueprint(library.get_data(handle), blueprint)
        template.set_editor_property("mobility", ue.ComponentMobility.MOVABLE)
        return handle, template

    sections = {}
    for key, name in (("platillo", "Saucer"), ("batalla", "Stardrive")):
        handle, group = component(root, ue.SceneComponent, name)
        sections[key] = handle
        group.set_editor_property("relative_location", ue.Vector(*profile["dock_cm"]))
        component(handle, ue.SceneComponent, f"{name}_Dock")

    dock = ue.Vector(*profile["dock_cm"])
    for anchor in profile["visual_anchors"]:
        _, template = component(sections[anchor["section"]], ue.SceneComponent, anchor["name"])
        template.set_editor_properties({
            "relative_location": ue.Vector(*anchor["position_cm"]) - dock,
            "relative_rotation": ue.Rotator(**anchor["rotation_deg"]),
            "component_tags": ["ShipVisual.Reference"],
        })

    channels = ue.LightingChannels(channel0=True, channel1=True)
    for piece in profile["pieces"]:
        name = piece["mesh"]
        _, mesh_component = component(sections[piece["section"]], ue.StaticMeshComponent, name)
        mesh = meshes[name]
        mesh_component.set_static_mesh(mesh)
        mesh_component.set_material(0, finish_materials[piece["material"]])
        mesh_component.set_collision_enabled(ue.CollisionEnabled.NO_COLLISION)
        mesh_component.set_editor_properties({
            "relative_location": ue.Vector(*piece["offset_cm"]),
            "relative_rotation": ue.Rotator(**profile["piece_rotation_deg"]),
            "relative_scale3d": ue.Vector(*profile["piece_scale"]),
            "lighting_channels": channels,
        })
    require(ue.BlueprintEditorLibrary.compile_blueprint(blueprint), "Cannot compile Enterprise-D")
    save(blueprint)
    return ue.BlueprintEditorLibrary.generated_class(blueprint)


def build():
    profile = json.loads(PROFILE.read_text(encoding="utf-8"))
    imported = profile["historical_package_root"]
    meshes = {p["mesh"]: asset(f"{imported}/StaticMeshes/{p['mesh']}") for p in profile["pieces"]}
    require(len(meshes) == 19, "Expected 19 M11 mesh packages")
    textures = {i: asset(f"{imported}/Textures/Image_{i}") for i in range(11)}
    presentation = f"{ROOT}/BP_EnterpriseD_Exterior"
    if ASSETS.does_asset_exist(presentation):
        return ue.BlueprintEditorLibrary.generated_class(asset(presentation))

    finish = materials(textures, profile)
    for piece in profile["pieces"]:
        mesh = meshes[piece["mesh"]]
        slots = list(mesh.get_editor_property("static_materials"))
        require(len(slots) == 1, f"Unexpected slot count for {mesh.get_name()}")
        slots[0].set_editor_property("material_interface", finish[piece["material"]])
        mesh.set_editor_property("static_materials", slots)
        save(mesh)
        bounds = mesh.get_bounding_box()
        ue.log(f"I03_MESH {mesh.get_name()} triangles={mesh.get_num_triangles(0)} bounds={bounds}")
    return create_blueprint(profile, meshes, finish)
