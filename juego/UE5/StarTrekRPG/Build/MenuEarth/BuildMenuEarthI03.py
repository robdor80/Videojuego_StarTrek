"""Place the static Enterprise-D exterior in the approved I02 Earth map."""

import os
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "ShipVisuals")]
import BuildMenuEarth as earth
import BuildMenuEarthI02 as i02
import BuildEnterpriseD as ship
import unreal as ue


V = ue.Vector
COMPOSITIONS = {
    # Viewport center, scale, ship basis, Earth bounce, neutral key and key offset in cm.
    "A": ((0.357, 0.432), 1.00, (-0.61, 0.78, 0.12), (0.25, 0.05, 0.97),
          2.7, 9.2, (-107000, 68000, 8000)),
    "B": ((0.356, 0.448), 1.00, (-0.56, 0.82, 0.13), (0.26, 0.025, 0.966),
          3.6, 8.5, (-101000, 78000, 16000)),
    "C": ((0.351, 0.434), 1.04, (-0.68, 0.73, 0.11), (0.27, 0.105, 0.957),
          4.4, 7.6, (-112000, 53500, -6000)),
}


def evidence_camera(label, position, target, fov=36):
    actor = earth.camera(f"Camera_EnterpriseD_{label}", position, earth.look(target - position))
    actor.set_editor_property("tags", [f"MenuEarth.Evidence.{label}"])
    actor.get_editor_property("camera_component").set_editor_property("field_of_view", fov)


def main():
    if not earth.ASSETS.does_directory_exist(earth.ROOT):
        i02.main()
    path = f"{earth.ROOT}/L_MenuEarth"
    levels = ue.EditorLoadingAndSavingUtils
    world = earth.require(levels.load_map(path), f"Cannot load {path}")
    actors = {a.get_actor_label(): a for a in earth.EDITOR_ACTORS.get_all_level_actors()}
    earth.require("Space Panorama" in actors, "I03 expects the I02 panorama")
    earth.require("Enterprise-D" not in actors, "Map is already I03")
    camera = actors["Camera_Menu_16x10"]
    origin = camera.get_actor_location()
    variant = os.environ.get("MENU_EARTH_COMPOSITION", "A")
    frame, cinematic_scale, heading, dorsal, bounce, key, key_offset = COMPOSITIONS[variant]
    delta = earth.edge_ray(*frame) * 157000
    forward = earth.unit(V(*heading))
    up = earth.unit(V(*dorsal))
    rot = ue.MathLibrary.make_rot_from_xz(forward, up)
    right = earth.unit(up.cross(forward))
    up = forward.cross(right)

    def rotate(local):
        return forward * local.x + right * local.y + up * local.z

    # The Blueprint origin is the historic model origin near the saucer.
    # This scale belongs to the composition; the reusable exterior remains at 641 m.
    center_local = V(-13500, 0, -2500)
    center = origin + delta
    position = center - rotate(center_local) * cinematic_scale
    vessel = earth.spawn(ship.build(), position, rot, "Enterprise-D")
    vessel.set_actor_scale3d(V(cinematic_scale, cinematic_scale, cinematic_scale))
    earth.require(len(vessel.get_components_by_class(ue.StaticMeshComponent)) == 19,
                  "Expected 19 placed M11 mesh components")

    def ship_light(label, location, intensity, color, specular):
        light = earth.spawn(ue.PointLight, location, label=label)
        light.get_editor_property("light_component").set_editor_properties({
            "use_inverse_squared_falloff": False,
            "intensity": intensity,
            "light_falloff_exponent": 2.0,
            "attenuation_radius": 400000,
            "light_color": color,
            "specular_scale": specular,
            "mobility": ue.ComponentMobility.MOVABLE,
            "cast_shadows": False,
            "lighting_channels": ue.LightingChannels(channel0=False, channel1=True),
        })

    ship_light("Enterprise-D reflected Earth light", actors["Earth"].get_actor_location(),
               bounce, ue.Color(r=155, g=194, b=255, a=255), 0.18)
    ship_light("Enterprise-D hull key", center + V(*key_offset),
               key, ue.Color(r=245, g=248, b=255, a=255), 0.35)

    def point(local):
        return position + rotate(local) * cinematic_scale

    evidence_camera("Diagnostic", center + (origin - center) * 0.77 + V(0, 17000, -9000),
                    center, 39)
    evidence_camera("Nacelles", point(V(8000, 1000, -39000)),
                    point(V(-29800, 0, -4700)), 60)
    evidence_camera("Ventral", point(V(55000, 1800, -79000)),
                    point(V(600, 0, -2700)), 37)
    earth.require(levels.save_map(world, path), "Cannot save I03 map")
    ue.log(f"MENU_EARTH_I03_GENERATED /Game/Menu/Earth/L_MenuEarth composition={variant}")


if __name__ == "__main__":
    main()
