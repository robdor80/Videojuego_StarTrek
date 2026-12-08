"""Captura comparable de Resize, bind y clips en el editor de Unreal.

PARAMETRIC_F02_CAPTURE indica un manifiesto con output, casos, clips y fps.
La sonda de #248 debe cargarse antes de ejecutar este script.
"""

import json
import math
import os
from pathlib import Path
import sys
import time
import traceback

import unreal as ue

sys.path.insert(0, str(Path(__file__).resolve().parent))
from convertir_vestuario import require, resize_outfit, transform_values


BONES = ("pelvis", "spine_05", "neck_01", "upperarm_l", "lowerarm_l", "thigh_l", "calf_l")


def spawn(actors, cls, angle=None):
    return require(actors.spawn_actor_from_class(cls, ue.Vector(), angle or ue.Rotator(), True), str(cls))


def materials(component):
    return [component.get_material(index).get_path_name()
            for index in range(component.get_num_materials()) if component.get_material(index)]


def capture_camera(actors, world):
    for pitch, yaw, intensity in ((-32, 0, 4), (-40, 90, 3), (-25, 180, 4), (-40, 270, 3)):
        light = spawn(actors, ue.DirectionalLight, ue.Rotator(pitch=pitch, yaw=yaw))
        light.light_component.set_editor_properties({"intensity": intensity, "cast_shadows": False})
    camera = spawn(actors, ue.SceneCapture2D)
    capture = camera.get_editor_property("capture_component2d")
    target = ue.RenderingLibrary.create_render_target2d(world, 540, 680, ue.TextureRenderTargetFormat.RTF_RGBA8)
    capture.set_editor_properties({
        "texture_target": target, "capture_every_frame": False, "capture_on_movement": False,
        "capture_source": ue.SceneCaptureSource.SCS_FINAL_COLOR_LDR,
        "projection_type": ue.CameraProjectionMode.ORTHOGRAPHIC, "ortho_width": 175.0,
        "primitive_render_mode": ue.SceneCapturePrimitiveRenderMode.PRM_USE_SHOW_ONLY_LIST,
        "always_persist_rendering_state": True,
    })
    return camera, capture, target


def aim(camera, capture, body, angle, detail=False):
    point = body.get_socket_location
    front = (point("ball_l") - point("foot_l")) + (point("ball_r") - point("foot_r"))
    norm = math.hypot(front.x, front.y)
    dx, dy = front.x / norm, front.y / norm
    rad = math.radians(angle)
    center = point("spine_05") if detail else ue.Vector(0, 0, (point("ball_l").z + point("head").z + 11) / 2)
    offset = ue.Vector(dx * math.cos(rad) - dy * math.sin(rad), dx * math.sin(rad) + dy * math.cos(rad), 0)
    location = center + offset * 360
    camera.set_actor_location_and_rotation(location, ue.MathLibrary.find_look_at_rotation(location, center), False, False)
    capture.set_editor_property("ortho_width", 94.0 if detail else 175.0)


def bones_in_pose(component):
    transforms = {}
    for bone in BONES:
        require(component.get_bone_index(bone) > 0, bone)
        transform = component.get_socket_transform(bone, ue.RelativeTransformSpace.RTS_COMPONENT)
        # La matriz afín queda determinada por el origen y los tres ejes unitarios transformados.
        transforms[bone] = [list(ue.MathLibrary.transform_location(transform, vector).to_tuple())
                            for vector in (ue.Vector(), ue.Vector(1, 0, 0), ue.Vector(0, 1, 0), ue.Vector(0, 0, 1))]
    return transforms


def export_sample(probe, body, cloth, folder, tag):
    for name, component in (("body", body), ("cloth", cloth)):
        outcome = probe.export_matrix_skinning(component, str(folder), f"{tag}_{name}")
        require(outcome.startswith("lod=0 "), f"{tag}/{name}: {outcome}")
    return {"bones": bones_in_pose(body),
            "joints_cm": {bone: list(body.get_socket_location(bone).to_tuple()) for bone in BONES}}


def export_weights(probe, component, folder, tag):
    path = folder / f"{tag}-weights.json"
    outcome = probe.export_weight_evidence(component, str(path))
    require(path.is_file() and path.stat().st_size, outcome)
    return outcome


def run(job, output, report):
    actors = ue.get_editor_subsystem(ue.EditorActorSubsystem)
    characters = ue.get_editor_subsystem(ue.MetaHumanCharacterEditorSubsystem)
    editor = ue.get_editor_subsystem(ue.EditorAssetSubsystem)
    world = ue.get_editor_subsystem(ue.UnrealEditorSubsystem).get_editor_world()
    probe = getattr(ue, job.get("probe_class", "NPC02MeshProbeLibrary"))
    tool = ue.get_default_object(ue.DataflowAgentToolset)
    camera, capture, target = capture_camera(actors, world)
    save_image = ue.RenderingLibrary.export_render_target
    clips = {name: require(ue.load_asset(spec["path"]), name) for name, spec in job["clips"].items()}

    for name, case in job["cases"].items():
        ue.log(f"PARAMETRIC_F02_CAPTURE {name}")
        row = report[name] = {"samples": {}, "frames": {}}
        folder = output / name
        folder.mkdir()
        item = require(ue.load_asset(case["item"]), case["item"])
        outfit = require(ue.load_asset(case["outfit"]), case["outfit"])
        body_mesh = require(ue.load_asset(case["target"]), case["target"])
        body_actor = spawn(actors, ue.SkeletalMeshActor)
        body = body_actor.get_component_by_class(ue.SkeletalMeshComponent)
        body.set_skinned_asset_and_update(body_mesh)
        body.set_forced_lod(1)
        body.set_update_animation_in_editor(True)
        body.visibility_based_anim_tick_option = ue.VisibilityBasedAnimTickOption.ALWAYS_TICK_POSE_AND_REFRESH_BONES

        source = require(ue.load_asset(case["character"]), case["character"])
        character = require(editor.duplicate_loaded_asset(source, f"/Game/ParametricF02Preview/MH_{name}"), name)
        preview = None
        try:
            palette = character.internal_collection
            keys = list(palette.get_item_keys_for_wardrobe_item(item))
            if not keys:
                palette.try_add_item_from_wardrobe_item("Outfits", item)
                keys = list(palette.get_item_keys_for_wardrobe_item(item))
            key, = keys
            palette.default_instance.set_single_slot_selection("Outfits", key)
            require(characters.try_add_object_to_edit(character), name)
            preview = require(characters.spawn_meta_human_actor(character, True), name)
            characters.on_edit_preview_collection(character)
            characters.assemble_for_preview(character)
            for _ in range(40):
                yield 0.2
                matching = [part for part in preview.get_components_by_class(ue.ChaosClothComponent)
                            if any(case["material"] in path for path in materials(part))]
                if len(matching) == 1:
                    break
            cloth, = matching
            row["equipped"] = materials(cloth)
            row["creator_asset"] = cloth.get_asset().get_path_name()

            source_cloth = require(ue.load_asset(case["cloth"]), case["cloth"])
            if case.get("source_evidence"):
                cloth.set_asset(source_cloth)
                cloth.set_forced_lod(1)
                probe.export_cloth_source_weights(source_cloth, str(folder / "ca-collection.json"))
                yield 0.15
                require(probe.export_render_uv0(cloth, str(folder / "ca-uv.json")), "UV del CA")
                export_weights(probe, cloth, folder, "ca")
                if case.get("skeletal"):
                    prepared = require(ue.load_asset(case["skeletal"]), case["skeletal"])
                    body.set_skinned_asset_and_update(prepared)
                    yield 0.15
                    export_weights(probe, body, folder, "skeletal")
                    require(probe.export_render_uv0(body, str(folder / "skeletal-uv.json")), "UV de la Skeletal Mesh")
                    row["skeletal_bind"] = {
                        bone: transform_values(body.get_ref_pose_transform(body.get_bone_index(bone))) for bone in BONES
                    }
                    body.set_skinned_asset_and_update(body_mesh)

            generated = resize_outfit(tool, outfit, body_mesh, name, case.get("recalculate_normals", True))
            cloth.set_asset(generated)
            cloth.set_enable_simulation(False)
            cloth.set_leader_pose_component(body, True, False)
            cloth.set_forced_lod(1)
            capture.clear_show_only_components()
            capture.show_only_component(body)
            capture.show_only_component(cloth)
            yield 0.3
            require(probe.export_render_uv0(cloth, str(folder / "resize-uv.json")), "UV del Resize")
            export_weights(probe, cloth, folder, "resize")
            export_weights(probe, body, folder, "body")
            row["body_bind"] = {
                bone: transform_values(body.get_ref_pose_transform(body.get_bone_index(bone))) for bone in BONES
            }
            row["materials"] = materials(cloth)
            row["samples"]["bind"] = export_sample(probe, body, cloth, folder, "bind")
            for label, angle, detail in (("front", 0, False), ("side", 90, False),
                                         ("back", 180, False), ("detail", 25, True)):
                aim(camera, capture, body, angle, detail)
                capture.camera_cut_this_frame = True
                capture.capture_scene()
                yield 0.03
                capture.capture_scene()
                yield 0.03
                save_image(world, target, str(folder), f"bind-{label}.png")
            aim(camera, capture, body, 15)
            for clip_name, clip in clips.items():
                capture.camera_cut_this_frame = True
                spec = job["clips"][clip_name]
                body.play_animation(clip, False)
                body.set_play_rate(0.0)
                for index, seconds in enumerate(spec["samples"]):
                    require(probe.evaluate_preview_animation(body, seconds), clip_name)
                    row["samples"][f"{clip_name}_{index}"] = {
                        "seconds": seconds, **export_sample(probe, body, cloth, folder, f"{clip_name}_{index}"),
                    }
                frame_dir = folder / clip_name
                frame_dir.mkdir()
                fps = job["fps"]
                frames = [start + index / fps for start, end in spec["segments"]
                          for index in range(round((end - start) * fps))]
                row["frames"][clip_name] = {"fps": fps, "times": frames}
                for index, seconds in enumerate(frames):
                    require(seconds <= clip.get_play_length(), f"{clip_name}: tiempo fuera del clip")
                    require(probe.evaluate_preview_animation(body, seconds), clip_name)
                    capture.capture_scene()
                    yield 0
                    save_image(world, target, str(frame_dir), f"{index:04d}.png")
                    yield 0
            row["complete"] = True
        finally:
            if preview:
                actors.destroy_actor(preview)
            characters.remove_object_to_edit(character)
            actors.destroy_actor(body_actor)
        yield 0.1


def start():
    job = json.loads(Path(os.environ["PARAMETRIC_F02_CAPTURE"]).read_text(encoding="utf-8-sig"))
    output = Path(job["output"])
    output.mkdir()
    report = {}
    generator = run(job, output, report)
    due = time.monotonic() + 1

    def tick(_):
        nonlocal due
        if time.monotonic() < due:
            return
        try:
            due = float("inf")
            due = time.monotonic() + next(generator)
            return
        except StopIteration:
            report["complete"] = True
        except Exception:
            report["error"] = traceback.format_exc()
            ue.log_error(report["error"])
        (output / "capture.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
        ue.unregister_slate_post_tick_callback(handle)
        ue.EditorPythonScripting.set_keep_python_script_alive(False)
        ue.SystemLibrary.quit_editor()

    ue.EditorPythonScripting.set_keep_python_script_alive(True)
    handle = ue.register_slate_post_tick_callback(tick)


if __name__ == "__main__":
    start()
