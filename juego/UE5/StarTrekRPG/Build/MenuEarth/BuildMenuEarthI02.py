"""Upgrade the approved Earth packages, or reconstruct I01 then apply I02."""

import math
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
import BuildMenuEarth as earth
import unreal as ue


SKIES = (
    # Asset, filename, U/V aim, clockwise screen slope, gain, linear HDR.
    ("Stars", "8k_stars.jpg", 0.50, 0.50, 0, 3.0, False),
    ("MilkyWay", "8k_stars_milky_way.jpg", 0.50, 0.49, -42, 3.2, False),
    ("NASA", "starmap_2020_8k.exr", 0.745, 0.65, 0, 0.60, True),
)
LAYERS = ("Surface", "Clouds", "Atmosphere")


def basis(forward, roll):
    right = earth.unit(earth.V(0, 0, 1).cross(forward))
    up = forward.cross(right)
    angle = math.radians(roll)
    return (forward, right * math.cos(angle) + up * math.sin(angle),
            up * math.cos(angle) - right * math.sin(angle))


def load(name):
    return earth.require(earth.ASSETS.load_asset(f"{earth.ROOT}/{name}"), f"Missing {name}")


def build_sky(name, filename, u, v, roll, gain, hdr):
    texture_name = f"T_MenuSky_{name}"
    texture = earth.import_file(earth.SOURCES.parent / "espacio" / filename, texture_name, ue.TextureFactory())
    earth.require(isinstance(texture, ue.Texture2D) and
                  (texture.blueprint_get_size_x(), texture.blueprint_get_size_y()) == (8192, 4096),
                  f"{filename} must import as a 8192 x 4096 Texture2D")
    texture.set_editor_properties({
        "compression_settings": (ue.TextureCompressionSettings.TC_HDR_COMPRESSED if hdr
                                 else ue.TextureCompressionSettings.TC_BC7),
        "srgb": not hdr, "lod_group": ue.TextureGroup.TEXTUREGROUP_WORLD,
        "lod_bias": 0, "max_texture_size": 8192,
        "mip_gen_settings": ue.TextureMipGenSettings.TMGS_SIMPLE_AVERAGE,
        "filter": ue.TextureFilter.TF_DEFAULT,
        "address_x": ue.TextureAddress.TA_WRAP, "address_y": ue.TextureAddress.TA_CLAMP,
        "virtual_texture_streaming": False, "never_stream": True,
    })
    earth.require(earth.ASSETS.save_loaded_asset(texture), f"Cannot save {texture_name}")

    graph = earth.MaterialGraph(f"Sky_{name}", ue.BlendMode.BLEND_OPAQUE)
    graph.material.set_editor_properties({"two_sided": True, "is_sky": True})
    sample = (ue.MaterialSamplerType.SAMPLERTYPE_LINEAR_COLOR if hdr
              else ue.MaterialSamplerType.SAMPLERTYPE_COLOR)
    world_axes = basis(earth.edge_ray(0.82, 0.12), roll)
    lon, lat = math.tau * (u - 0.5), math.pi * (0.5 - v)
    texture_axes = basis(earth.V(math.cos(lat)*math.cos(lon), math.cos(lat)*math.sin(lon), math.sin(lat)), 0)
    inputs = [
        ("Pws", graph.add(ue.MaterialExpressionWorldPosition, world_position_shader_offset=
                          ue.WorldPositionIncludedOffsets.WPT_CAMERA_RELATIVE_NO_OFFSETS)),
        ("Panorama", graph.add(ue.MaterialExpressionTextureObjectParameter, parameter_name="Panorama",
                               texture=texture, sampler_type=sample)),
        ("Gain", graph.scalar("Sky Gain", gain, 0.0, 8.0)),
    ]
    for index, key in enumerate(("Forward", "Right", "Up")):
        coeff = [getattr(axis, "xyz"[index]) for axis in texture_axes]
        axis = world_axes[0] * coeff[0] + world_axes[1] * coeff[1] + world_axes[2] * coeff[2]
        inputs.append((key, graph.vector(key, (axis.x, axis.y, axis.z, 1.0)), "RGB"))
    graph.custom("Sky.hlsl", ue.CustomMaterialOutputType.CMOT_FLOAT3, inputs)
    return graph.finish()


def upgrade_planet(blueprint, materials):
    subobjects = ue.get_engine_subsystem(ue.SubobjectDataSubsystem)
    library = ue.SubobjectDataBlueprintFunctionLibrary
    handles = subobjects.k2_gather_subobject_data_for_blueprint(blueprint)
    root = next(handle for handle in handles if library.is_default_scene_root(library.get_data(handle)))
    layers = {}
    for handle in handles:
        component = library.get_object_for_blueprint(library.get_data(handle), blueprint)
        if isinstance(component, ue.StaticMeshComponent):
            saved_name = component.get_material(0).get_name()
            layers[saved_name.removeprefix("MI_Earth")] = component
    earth.require(sorted(layers) == sorted(LAYERS), "Expected the three approved I01 material layers")
    rotation, failure = subobjects.add_new_subobject(ue.AddNewSubobjectParams(
        parent_handle=root, new_class=ue.MenuEarthRotationComponent, blueprint_context=blueprint))
    earth.require(library.is_handle_valid(rotation), f"Cannot create runtime rotation: {failure}")
    subobjects.rename_subobject(rotation, ue.Text("PlanetaryMotion"))

    for name, material in zip(LAYERS, materials):
        layer = layers[name]
        layer.set_editor_property("override_materials", [material])
        if name != "Atmosphere":
            layer.set_editor_properties({
                "mobility": ue.ComponentMobility.MOVABLE,
                "component_tags": [f"MenuEarth.{name}"],
            })
    earth.require(ue.BlueprintEditorLibrary.compile_blueprint(blueprint), "Cannot compile planet")
    earth.require(earth.ASSETS.save_loaded_asset(blueprint), "Cannot save planet")


def main():
    for _, filename, *_ in SKIES:
        earth.require((earth.SOURCES.parent / "espacio" / filename).is_file(), f"Missing sky source {filename}")
    if not earth.ASSETS.does_directory_exist(earth.ROOT):
        earth.main()
    blueprint = load("BP_MenuEarth")
    textures = {f"T_Earth{name}": load(f"T_Earth{name}")
                for name in ("Day", "Night", "Clouds", "Normal", "Ocean")}
    map_path = f"{earth.ROOT}/L_MenuEarth"
    levels = ue.EditorLoadingAndSavingUtils
    world = earth.require(levels.load_map(map_path), f"Cannot load {map_path}")
    actors = earth.EDITOR_ACTORS.get_all_level_actors()
    earth.require(not any(isinstance(actor, ue.MenuEarthSky) for actor in actors), "Map is already I02")
    cameras = {actor.get_actor_label(): actor for actor in actors if isinstance(actor, ue.CameraActor)}
    earth.require(set(cameras) == {"Camera_Menu_16x10", "Camera_Diagnostic_16x10"}, "I01 cameras missing")

    sky_materials = [build_sky(*spec) for spec in SKIES]
    materials = earth.build_materials(textures, refined=True)
    upgrade_planet(blueprint, materials)
    # Existing I01 map instances can serialize their original material overrides.
    # Set only those slots; retain the placed actors and every transform.
    planet_class = ue.BlueprintEditorLibrary.generated_class(blueprint)
    planets = [actor for actor in earth.EDITOR_ACTORS.get_all_level_actors()
               if actor.get_class() == planet_class]
    earth.require(len(planets) == 1, "Expected the original placed planet")
    layers = {component.get_name(): component for component in planets[0].get_components_by_class(
        ue.StaticMeshComponent)}
    earth.require(set(layers) == set(LAYERS), "Placed planet layers changed")
    for name, material in zip(LAYERS, materials):
        layers[name].set_editor_property("override_materials", [material])
    diag = cameras["Camera_Diagnostic_16x10"]
    diag.set_editor_property("tags", list(diag.get_editor_property("tags")) + ["MenuEarth.Diagnostic"])
    sky = earth.spawn(ue.MenuEarthSky, label="Space Panorama")
    sky.set_editor_properties(dict(zip(("stars_material", "milky_way_material", "nasa_material"),
                                       sky_materials)))
    dome = sky.get_editor_property("dome")
    earth.require(dome.set_static_mesh(ue.load_asset("/Engine/BasicShapes/Sphere")), "Cannot set dome mesh")
    dome.set_editor_properties({"relative_scale3d": earth.V(160_000, 160_000, 160_000), "visible": False})
    earth.require(levels.save_map(world, map_path), "Cannot save I02 map")
    ue.log("MENU_EARTH_I02_GENERATED /Game/Menu/Earth/L_MenuEarth")


if __name__ == "__main__":
    main()
