"""Build the local MENU-06-P03-I01 Unreal packages. Run through Build-MenuEarth.ps1."""

import math
import os
from pathlib import Path
import tempfile

import unreal as ue

ROOT = "/Game/Menu/Earth"
HERE = Path(__file__).resolve().parent
SOURCES = HERE.parents[4] / "assets" / "menu_inicio" / "tierra"
ASSETS = ue.get_editor_subsystem(ue.EditorAssetSubsystem)
TOOLS = ue.AssetToolsHelpers.get_asset_tools()
EDITOR_ACTORS = ue.get_editor_subsystem(ue.EditorActorSubsystem)
MATERIALS = ue.MaterialEditingLibrary
V = ue.Vector
R = ue.Rotator
P = ue.MaterialProperty

RADIUS = 100_000.0  # cm
CLOUD_SCALE = 1.0027
ATMOSPHERE_SCALE = 1.032
SUN = V(0.58, -0.13, 0.804)
FOV = 36.0


def unit(vector):
    return vector * (1.0 / math.sqrt(vector.dot(vector)))


def look(direction):
    return R(pitch=math.degrees(math.atan2(direction.z, math.hypot(direction.x, direction.y))),
             yaw=math.degrees(math.atan2(direction.y, direction.x)))


def require(result, message):
    if not result:
        raise RuntimeError(message)
    return result


def create(name, cls, factory):
    return require(TOOLS.create_asset(name, ROOT, cls, factory), f"Cannot create {name}")


def import_file(filename, name, factory=None, options=None):
    task = ue.AssetImportTask()
    task.set_editor_properties({
        "filename": str(filename), "destination_path": ROOT, "destination_name": name,
        "automated": True, "replace_existing": False, "save": False,
    })
    if factory is not None:
        task.set_editor_property("factory", factory)
    if options is not None:
        task.set_editor_property("options", options)
    TOOLS.import_asset_tasks([task])
    objects = task.get_objects()
    expected = f"{ROOT}/{name}.{name}"
    return require(next((obj for obj in objects if obj.get_path_name() == expected), None),
                   f"Cannot import {filename} as {expected}: {objects}")


def import_textures():
    specs = (
        ("daymap.jpg", "T_EarthDay", "TC_DEFAULT", True),
        ("nightmap.jpg", "T_EarthNight", "TC_DEFAULT", True),
        ("clouds.jpg", "T_EarthClouds", "TC_GRAYSCALE", False),
        ("normal_map.tif", "T_EarthNormal", "TC_NORMALMAP", False),
        ("specular_map.tif", "T_EarthOcean", "TC_GRAYSCALE", False),
    )
    textures = {}
    for suffix, name, compression, srgb in specs:
        texture = import_file(SOURCES / f"8k_earth_{suffix}", name, ue.TextureFactory())
        require((texture.blueprint_get_size_x(), texture.blueprint_get_size_y()) == (8192, 4096),
                f"{name} must be 8192 x 4096")
        texture.set_editor_properties({
            "compression_settings": getattr(ue.TextureCompressionSettings, compression),
            "srgb": srgb, "lod_group": ue.TextureGroup.TEXTUREGROUP_WORLD,
            "lod_bias": 0, "max_texture_size": 8192,
            "mip_gen_settings": ue.TextureMipGenSettings.TMGS_SIMPLE_AVERAGE,
            "filter": ue.TextureFilter.TF_DEFAULT,
            "address_x": ue.TextureAddress.TA_WRAP, "address_y": ue.TextureAddress.TA_CLAMP,
            "virtual_texture_streaming": False, "never_stream": True,
        })
        require(ASSETS.save_loaded_asset(texture), f"Cannot save {name}")
        textures[name] = texture
    return textures


def write_sphere(path):
    # OBJ Y is vertical. The legacy Unreal importer mirrors the horizontal axis
    # and flips V. Duplicate the UV seam and split each pole by wedge longitude.
    columns, rows = 448, 224
    with path.open("w", encoding="ascii", newline="\n") as obj:
        obj.write("o EarthSphere\ns 1\n")
        for row in range(rows + 1):
            latitude = math.pi * (0.5 - row / rows)
            for column in range(columns + 1):
                u = column / columns
                lon = math.tau * (u - 0.5)
                x = math.cos(latitude) * math.cos(lon)
                y = math.sin(latitude)
                z = math.cos(latitude) * math.sin(lon)
                obj.write(f"v {100*x:.9f} {100*y:.9f} {100*z:.9f}\n")
                obj.write(f"vn {x:.9f} {y:.9f} {z:.9f}\n")
                pole_u = u + 0.5 / columns if row in (0, rows) else u
                obj.write(f"vt {pole_u:.9f} {1-row/rows:.9f}\n")

        def face(*indices):
            obj.write("f " + " ".join(f"{i}/{i}/{i}" for i in indices) + "\n")

        for row in range(rows):
            for col in range(columns):
                a = row * (columns + 1) + col + 1
                b = a + columns + 1
                if row != 0:
                    face(a, a + 1, b + 1)
                if row != rows - 1:
                    face(a, b + 1, b)


def import_sphere(folder):
    source = folder / "EarthSphere.obj"
    write_sphere(source)
    options = ue.FbxImportUI()
    options.set_editor_properties({
        "automated_import_should_detect_type": False,
        "mesh_type_to_import": ue.FBXImportType.FBXIT_STATIC_MESH,
        "import_as_skeletal": False, "import_mesh": True,
        "import_materials": False, "import_textures": False,
    })
    options.static_mesh_import_data.set_editor_properties({
        "auto_generate_collision": False, "generate_lightmap_u_vs": False,
        "normal_import_method": ue.FBXNormalImportMethod.FBXNIM_IMPORT_NORMALS,
    })
    mesh = import_file(source, "SM_EarthSphere", ue.FbxFactory(), options)
    bounds = mesh.get_bounding_box()
    for vec, target in ((bounds.min, -100.0), (bounds.max, 100.0)):
        require(all(abs(axis - target) < 0.01 for axis in (vec.x, vec.y, vec.z)),
                f"Unexpected sphere bounds {bounds}")
    # The OBJ is generated from this script, so the mesh has no reimport source.
    mesh.set_editor_property("asset_import_data", None)
    require(ASSETS.save_loaded_asset(mesh), "Cannot save sphere")
    return mesh


class MaterialGraph:
    def __init__(self, name, blend):
        self.name = name
        self.material = create(f"M_Earth{name}", ue.Material, ue.MaterialFactoryNew())
        self.material.set_editor_properties({
            "blend_mode": blend, "shading_model": ue.MaterialShadingModel.MSM_UNLIT,
            "two_sided": False,
        })
        self.rows = {}

    def add(self, cls, x=-640, **properties):
        row = self.rows.get(x, 0)
        self.rows[x] = row + 180
        node = MATERIALS.create_material_expression(self.material, cls, x, row)
        node.set_editor_properties(properties)
        return node

    def scalar(self, name, default, minimum=0.0, maximum=2.0):
        return self.add(ue.MaterialExpressionScalarParameter, parameter_name=name,
                        default_value=default, slider_min=minimum, slider_max=maximum)

    def vector(self, name, value):
        return self.add(ue.MaterialExpressionVectorParameter, parameter_name=name,
                        default_value=ue.LinearColor(*value))

    def texture(self, label, texture, kind):
        return self.add(ue.MaterialExpressionTextureSampleParameter2D, parameter_name=label,
                        texture=texture, sampler_type=kind)

    def custom(self, filename, output, inputs, opacity=False):
        custom_inputs = []
        for name, *_ in inputs:
            custom_input = ue.CustomInput()
            custom_input.set_editor_property("input_name", name)
            custom_inputs.append(custom_input)
        node = self.add(ue.MaterialExpressionCustom, x=-270,
                        description=self.name, output_type=output,
                        code=(HERE / filename).read_text(encoding="utf-8"),
                        inputs=custom_inputs)
        for name, expression, *channel in inputs:
            require(MATERIALS.connect_material_expressions(
                expression, channel[0] if channel else "", node, name), f"Cannot wire {name}")
        require(MATERIALS.connect_material_property(node, "", P.MP_EMISSIVE_COLOR),
                "Cannot wire emissive")
        if opacity:
            output_mask = self.add(ue.MaterialExpressionComponentMask, x=20, r=False, g=False, b=False, a=True)
            require(MATERIALS.connect_material_expressions(node, "", output_mask, ""),
                    "Cannot extract opacity")
            require(MATERIALS.connect_material_property(output_mask, "", P.MP_OPACITY),
                    "Cannot wire opacity")

    def common(self):
        return [
            ("Pws", self.add(ue.MaterialExpressionWorldPosition, world_position_shader_offset=
                             ue.WorldPositionIncludedOffsets.WPT_CAMERA_RELATIVE_NO_OFFSETS)),
            ("Center", self.add(ue.MaterialExpressionObjectPositionWS,
                                origin_type=ue.PositionOrigin.CAMERA_RELATIVE)),
            ("SunDirection", self.vector("Sun Direction", (SUN.x, SUN.y, SUN.z, 1.0)), "RGB"),
        ]

    def finish(self):
        MATERIALS.recompile_material(self.material)
        require(ASSETS.save_loaded_asset(self.material), f"Cannot save master {self.name}")
        instance = create(f"MI_Earth{self.name}", ue.MaterialInstanceConstant,
                          ue.MaterialInstanceConstantFactoryNew())
        MATERIALS.set_material_instance_parent(instance, self.material)
        require(ASSETS.save_loaded_asset(instance), f"Cannot save instance {self.name}")
        return instance


def build_materials(textures, refined=False):
    blend = ue.BlendMode
    sample = ue.MaterialSamplerType
    output = ue.CustomMaterialOutputType
    suffix = "Refined" if refined else ""
    surface = MaterialGraph(f"Surface{suffix}", blend.BLEND_OPAQUE)
    normal = surface.texture("Normal", textures["T_EarthNormal"], sample.SAMPLERTYPE_NORMAL)
    surface.custom("Surface.hlsl", output.CMOT_FLOAT3, surface.common() + [
        ("Day", surface.texture("Day", textures["T_EarthDay"], sample.SAMPLERTYPE_COLOR), "RGB"),
        ("Night", surface.texture("Night", textures["T_EarthNight"], sample.SAMPLERTYPE_COLOR), "RGB"),
        ("Ocean", surface.texture("Ocean Mask", textures["T_EarthOcean"],
                                 sample.SAMPLERTYPE_LINEAR_GRAYSCALE), "R"),
        ("NormalTS", normal, "RGB"),
        ("Relief", surface.scalar("Relief", 0.28, 0.0, 1.0)),
        ("DayGain", surface.scalar("Day Gain", 1.15, 0.0, 4.0)),
        ("OceanGain", surface.scalar("Ocean Gain", 1.14 if refined else 1.0, 0.0, 2.0)),
        ("NightGain", surface.scalar("Night Lights", 0.13)),
        ("WaterGlint", surface.scalar("Water Glint", 0.18)),
    ])

    clouds = MaterialGraph(f"Clouds{suffix}", blend.BLEND_TRANSLUCENT)
    clouds.custom("Clouds.hlsl", output.CMOT_FLOAT4, clouds.common() + [
        ("Cloud", clouds.texture("Cloud Density Map", textures["T_EarthClouds"],
                                 sample.SAMPLERTYPE_LINEAR_GRAYSCALE), "R"),
        ("Density", clouds.scalar("Density", 0.84 if refined else 0.91)),
        ("CloudGain", clouds.scalar("Cloud Brightness", 1.02, 0.0, 4.0)),
    ], opacity=True)

    atmosphere = MaterialGraph(f"Atmosphere{suffix}", blend.BLEND_ADDITIVE)
    atmosphere.custom("Atmosphere.hlsl", output.CMOT_FLOAT3, atmosphere.common() + [
        ("GroundFraction", atmosphere.scalar("Ground Radius / Atmosphere Radius",
                                             1.0 / ATMOSPHERE_SCALE, 0.9, 0.999)),
        ("ScaleHeight", atmosphere.scalar("Scale Height / Ground Radius", 0.008 if refined else 0.007,
                                          0.001, 0.02)),
        ("Scattering", atmosphere.vector("Scattering Tint", (0.12, 0.54, 1.00, 1.0)), "RGB"),
        ("Intensity", atmosphere.scalar("Intensity", 4.0 if refined else 4.3, 0.0, 12.0)),
    ])
    return [graph.finish() for graph in (surface, clouds, atmosphere)]


def planet_blueprint(mesh, materials):
    factory = ue.BlueprintFactory()
    factory.set_editor_property("parent_class", ue.Actor.static_class())
    blueprint = create("BP_MenuEarth", ue.Blueprint, factory)
    subobjects = ue.get_engine_subsystem(ue.SubobjectDataSubsystem)
    library = ue.SubobjectDataBlueprintFunctionLibrary
    handles = subobjects.k2_gather_subobject_data_for_blueprint(blueprint)
    root = next(handle for handle in handles if library.is_default_scene_root(library.get_data(handle)))
    for index, (name, scale, material) in enumerate(zip(
            ("Surface", "Clouds", "Atmosphere"), (1.0, CLOUD_SCALE, ATMOSPHERE_SCALE), materials)):
        params = ue.AddNewSubobjectParams(parent_handle=root, new_class=ue.StaticMeshComponent,
                                           blueprint_context=blueprint)
        handle, failure = subobjects.add_new_subobject(params)
        require(library.is_handle_valid(handle), f"Cannot create {name}: {failure}")
        subobjects.rename_subobject(handle, ue.Text(name))
        component = library.get_object_for_blueprint(library.get_data(handle), blueprint)
        component.set_static_mesh(mesh)
        component.set_material(0, material)
        component.set_collision_enabled(ue.CollisionEnabled.NO_COLLISION)
        component.set_editor_properties({
            "relative_scale3d": V(scale, scale, scale) * (RADIUS / 100.0),
            "cast_shadow": False, "translucency_sort_priority": max(0, index - 1),
        })
    require(ue.BlueprintEditorLibrary.compile_blueprint(blueprint), "Cannot compile planet")
    require(ASSETS.save_loaded_asset(blueprint), "Cannot save planet")
    return ue.BlueprintEditorLibrary.generated_class(blueprint)


def edge_ray(x, y):
    half_width = math.tan(math.radians(FOV / 2))
    return unit(V(1, (2*x - 1)*half_width, (1 - 2*y)*half_width/1.6))


def menu_camera_location():
    # Solve the tangent cone through the two composition anchors.
    left, bottom = edge_ray(0, 0.62), edge_ray(0.50, 1)
    delta = left - bottom
    side = -0.37
    down = -(delta.x + side*delta.y) / delta.z
    axis = unit(V(1, side, down))
    distance = RADIUS / math.sqrt(1 - axis.dot(left)**2)
    return axis * -distance


def spawn(cls, position=V(), rotation=R(), label=None):
    actor = require(EDITOR_ACTORS.spawn_actor_from_class(cls, position, rotation),
                    f"Cannot spawn {cls}")
    if label:
        actor.set_actor_label(label)
    return actor


def camera(label, position, rotation):
    actor = spawn(ue.CameraActor, position, rotation, label)
    component = actor.get_editor_property("camera_component")
    component.set_editor_properties({
        "field_of_view": FOV, "aspect_ratio": 1.6, "constrain_aspect_ratio": True,
        "override_aspect_ratio_axis_constraint": True,
        "aspect_ratio_axis_constraint": ue.AspectRatioAxisConstraint.ASPECT_RATIO_MAINTAIN_XFOV,
        "post_process_blend_weight": 0.0,
    })
    return actor


def build_map(planet_class):
    levels = ue.EditorLoadingAndSavingUtils
    world = require(levels.new_blank_map(False), "Cannot create blank scene")
    planet = spawn(planet_class, rotation=R(yaw=263), label="Earth")
    require(len(planet.get_components_by_class(ue.StaticMeshComponent)) == 3,
            "Planet must contain three separate meshes")
    key = spawn(ue.DirectionalLight, rotation=look(SUN * -1), label="Sun")
    light = key.get_editor_property("light_component")
    light.set_editor_properties({"intensity": 3.0, "mobility": ue.ComponentMobility.MOVABLE})
    menu = camera("Camera_Menu_16x10", menu_camera_location(), R())
    menu.set_editor_property("auto_activate_for_player", ue.AutoReceiveInput.PLAYER0)
    diag_position = V(-450_000, -145_000, 335_000)
    camera("Camera_Diagnostic_16x10", diag_position, look(diag_position * -1))

    post = spawn(ue.PostProcessVolume, label="Fixed exposure")
    post.set_editor_property("unbound", True)
    settings = post.get_editor_property("settings")
    settings.set_editor_properties({
        "override_auto_exposure_method": True,
        "auto_exposure_method": ue.AutoExposureMethod.AEM_MANUAL,
        "override_auto_exposure_apply_physical_camera_exposure": True,
        "auto_exposure_apply_physical_camera_exposure": False,
        "override_auto_exposure_bias": True, "auto_exposure_bias": 0.0,
        "override_bloom_intensity": True, "bloom_intensity": 0.0,
        "override_motion_blur_amount": True, "motion_blur_amount": 0.0,
        "override_vignette_intensity": True, "vignette_intensity": 0.0,
        "override_lens_flare_intensity": True, "lens_flare_intensity": 0.0,
    })
    post.set_editor_property("settings", settings)
    world.get_world_settings().set_editor_property("default_game_mode", ue.GameModeBase.static_class())
    require(levels.save_map(world, f"{ROOT}/L_MenuEarth"), "Cannot save scene")


def main():
    for suffix in ("daymap.jpg", "nightmap.jpg", "clouds.jpg", "normal_map.tif", "specular_map.tif"):
        require((SOURCES / f"8k_earth_{suffix}").is_file(), f"Missing Earth source: {suffix}")
    # PowerShell also checks the physical folder, including incomplete previous runs.
    require(not ASSETS.does_directory_exist(ROOT), f"Destination already exists: {ROOT}")
    ue.SystemLibrary.execute_console_command(None, "Interchange.FeatureFlags.Import.FBX 0")
    ue.SystemLibrary.execute_console_command(None, "Interchange.FeatureFlags.Import.OBJ 0")
    with tempfile.TemporaryDirectory(prefix="earth-mesh-", dir=os.environ["MENU_EARTH_WORK"]) as tmp:
        mesh = import_sphere(Path(tmp))
    planet = planet_blueprint(mesh, build_materials(import_textures()))
    build_map(planet)
    ue.log("MENU_EARTH_GENERATED /Game/Menu/Earth/L_MenuEarth")


if __name__ == "__main__":
    main()
