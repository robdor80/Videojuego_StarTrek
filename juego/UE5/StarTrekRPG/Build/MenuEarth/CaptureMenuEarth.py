"""Capture both cameras and profile the menu camera in the Unreal Editor."""

import os
from pathlib import Path
import statistics
import time
import traceback

import unreal as ue

ROOT = "/Game/Menu/Earth"
OUT = Path(os.environ["MENU_EARTH_WORK"])
WIDTH, HEIGHT = 2560, 1600
WARMUP = 90
SAMPLES = 600


def console(command):
    ue.SystemLibrary.execute_console_command(None, command)


def run():
    world = ue.EditorLoadingAndSavingUtils.load_map(f"{ROOT}/L_MenuEarth")
    if not world:
        raise RuntimeError("Cannot load L_MenuEarth")
    editor = ue.get_editor_subsystem(ue.LevelEditorSubsystem)
    if editor:
        editor.editor_set_viewport_realtime(False)
    actors = ue.get_editor_subsystem(ue.EditorActorSubsystem)
    cameras = {actor.get_actor_label(): actor for actor in actors.get_all_level_actors()
               if isinstance(actor, ue.CameraActor)}
    names = ("Camera_Menu_16x10", "Camera_Diagnostic_16x10")
    files = ("L_MenuEarth_Menu.png", "L_MenuEarth_Diagnostic.png")
    camera = cameras[names[0]]
    capture = actors.spawn_actor_from_class(
        ue.SceneCapture2D, camera.get_actor_location(), camera.get_actor_rotation(), transient=True)
    target = ue.RenderingLibrary.create_render_target2d(
        world, WIDTH, HEIGHT, ue.TextureRenderTargetFormat.RTF_RGBA8_SRGB)
    component = capture.get_editor_property("capture_component2d")
    component.set_editor_properties({
        "texture_target": target, "capture_source": ue.SceneCaptureSource.SCS_FINAL_COLOR_LDR,
        "capture_every_frame": False, "capture_on_movement": False,
        "always_persist_rendering_state": True,
        "fov_angle": camera.get_editor_property("camera_component").get_editor_property("field_of_view"),
    })
    state = {"frame": 0, "last": None, "milliseconds": [], "exported": False, "camera": 0}
    for cmd in ("r.VSync 0", "r.VSyncEditor 0", "t.MaxFPS 0", "t.IdleWhenNotForeground 0", "r.ScreenPercentage 100",
                "Slate.bAllowThrottling 0", "csv.BlockOnCaptureEnd 1"):
        console(cmd)

    def poll(_):
        try:
            frame = state["frame"]
            state["frame"] += 1
            if state["camera"] == 0:
                if frame == WARMUP:
                    console("csvprofile start")
                    state["last"] = time.perf_counter()
                elif WARMUP < frame <= WARMUP + SAMPLES:
                    now = time.perf_counter()
                    state["milliseconds"].append((now - state["last"]) * 1000)
                    state["last"] = now
                if frame == WARMUP + SAMPLES + 1:
                    console("csvprofile stop")
                    samples = sorted(state["milliseconds"])
                    summary = (f"size={WIDTH}x{HEIGHT}, frames={len(samples)}, "
                               f"mean_ms={statistics.mean(samples):.3f}, "
                               f"median_ms={statistics.median(samples):.3f}, "
                               f"p95_ms={samples[round(0.95 * (len(samples) - 1))]:.3f}, "
                               f"mean_fps={1000 / statistics.mean(samples):.2f}\n")
                    (OUT / "frame-summary.txt").write_text(summary, encoding="utf-8")
                    (OUT / "frame-times-ms.txt").write_text(
                        "\n".join(f"{sample:.4f}" for sample in state["milliseconds"]), encoding="utf-8")
                if frame == WARMUP + SAMPLES + 5:
                    ue.RenderingLibrary.export_render_target(world, target, str(OUT), files[0])
                    camera2 = cameras[names[1]]
                    capture.set_actor_location_and_rotation(
                        camera2.get_actor_location(), camera2.get_actor_rotation(), False, True)
                    state["camera"] = 1
                    state["frame"] = 0
            elif frame == 45:
                ue.RenderingLibrary.export_render_target(world, target, str(OUT), files[1])
                state["exported"] = True
            if state["exported"]:
                for filename in files:
                    if not (OUT / filename).is_file():
                        raise RuntimeError(f"Unreal did not export {filename}")
                ue.log("MENU_EARTH_EVIDENCE_READY")
                ue.unregister_slate_post_tick_callback(handle)
                ue.SystemLibrary.quit_editor()
            else:
                component.capture_scene()
        except Exception:
            ue.log_error(traceback.format_exc())
            ue.unregister_slate_post_tick_callback(handle)
            ue.SystemLibrary.quit_editor()

    ue.EditorPythonScripting.set_keep_python_script_alive(True)
    handle = ue.register_slate_post_tick_callback(poll)


if __name__ == "__main__":
    run()
