"""Compare rendered cloth movement against a known-good reference in the same scene."""
import argparse
from array import array
import json
from pathlib import Path


def depth_changes(directory, frames, component, threshold_cm):
    paths = [directory / frame["render_depth"][component] for frame in frames]
    baseline = array("f", paths[0].read_bytes())
    if not baseline:
        raise ValueError(f"{paths[0]} has no depth samples.")
    changed = []
    for path in paths[1:]:
        data = array("f", path.read_bytes())
        if len(data) != len(baseline):
            raise ValueError(f"{path} has a different number of depth samples.")
        changed.append(sum(abs(pixel - start) > threshold_cm for pixel, start in zip(data, baseline)))
    return max(changed)


def read_capture(directory, threshold_cm):
    report = json.loads((directory / "visual_final.json").read_text(encoding="utf-8"))
    if not report.get("complete") or report.get("error"):
        raise ValueError(f"{directory} has an incomplete capture.")
    components = report["motion_components"]
    cloth, = (name for name in components if name not in {"Body", "Face"})
    clips = {}
    for name, clip in report["animation"].items():
        frames = list(clip["frames"].values())
        if clip.get("error") or len(frames) < 2:
            raise ValueError(f"{directory}/{name} has an incomplete animation.")
        clips[name] = {
            "asset": clip["clip"],
            "frame_times_seconds": [frame["time_seconds"] for frame in frames],
            "joint_displacement_cm": clip["max_joint_change_cm"],
            "body_changed_pixels": depth_changes(directory, frames, "Body", threshold_cm),
            "cloth_changed_pixels": depth_changes(directory, frames, cloth, threshold_cm),
        }
    if not clips:
        raise ValueError(f"{directory} has no animations.")
    return {"components": components, "persisted_items": report["persisted_items"],
            "selections": report["capture_selections"], "clips": clips}


def compare(control, candidate, threshold_cm):
    reference, result = (read_capture(directory, threshold_cm) for directory in (control, candidate))
    if reference["clips"].keys() != result["clips"].keys():
        raise ValueError("Both captures must contain the same clips.")
    verdicts = {}
    for name, expected in reference["clips"].items():
        observed = result["clips"][name]
        if any(expected[key] != observed[key] for key in ("asset", "frame_times_seconds")):
            raise ValueError(f"The two captures use different inputs for {name}.")
        if not (expected["body_changed_pixels"] and expected["cloth_changed_pixels"]):
            verdicts[name] = "invalid_control"
        elif not observed["body_changed_pixels"]:
            verdicts[name] = "invalid_candidate_body"
        elif not observed["cloth_changed_pixels"]:
            verdicts[name] = "cloth_static"
        else:
            verdicts[name] = "cloth_motion_observed"
    return {"depth_threshold_cm": threshold_cm, "control": reference, "candidate": result, "verdicts": verdicts}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("control", type=Path)
    parser.add_argument("candidate", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.write_text(json.dumps(compare(args.control, args.candidate, 0.1), indent=2) + "\n", encoding="utf-8")
