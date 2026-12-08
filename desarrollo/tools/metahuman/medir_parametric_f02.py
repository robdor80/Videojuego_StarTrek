"""Resume capturas F02 con Blender y las funciones de medida de la PR #248."""

from collections import Counter
import hashlib
import json
from pathlib import Path
import statistics
import sys

from mathutils import Vector


def load(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def weight_buffer(path):
    buffer = load(path)
    bones = [name for name, _ in buffer["bones"]]
    weights = []
    for row in buffer["vertices"]:
        section = buffer["sections"][int(row[3])][2:]
        weights.append({bones[section[int(index)]]: value / buffer["weight_unit"]
                        for index, value in zip(row[4::2], row[5::2], strict=True) if value > 0})
    return [Vector(row[:3]) for row in buffer["vertices"]], weights


def weight_summary(weights):
    counts = Counter(map(len, weights))
    return {
        "vertices": len(weights), "influences_per_vertex": counts,
        "unique_bones": len(set().union(*weights)),
        "root_only": sum(set(row) <= {"Root", "root"} for row in weights),
        "max_normalization_error": max(abs(sum(row.values()) - 1) for row in weights),
    }


def uv_buffer(path):
    return [tuple(map(float, line.split())) for line in path.read_text().splitlines()]


def signature(points, faces, uv=None):
    # La ordenación por esquina es independiente de las separaciones y reordenaciones de vértices.
    corners = [tuple(round(value * 10000) for value in p) for p in points]
    if uv is not None:
        corners = [p + tuple(round(value * 10000) for value in t) for p, t in zip(corners, uv, strict=True)]
    return Counter(tuple(sorted(corners[index] for index in face)) for face in faces)


def digest(counter):
    return hashlib.sha256(repr(sorted(counter.items())).encode()).hexdigest()[:16]


def geometry_summary(points, faces, uv):
    return {
        "triangles": len(faces), "geometry_sha16": digest(signature(points, faces)),
        "geometry_uv0_sha16": digest(signature(points, faces, uv)),
        "bounds_cm": [[round(fn(p[axis] for p in points) * 100, 4) for axis in range(3)] for fn in (min, max)],
    }


def weights_by_position(points, weights):
    # Coincidencias inequívocas en la misma superficie de bind, por posición de 0,1 mm.
    result = {}
    ambiguous = set()
    for point, row in zip(points, weights, strict=True):
        key = tuple(round(value * 10000) for value in point)
        if key in result and result[key] != row:
            ambiguous.add(key)
        result[key] = row
    return {key: row for key, row in result.items() if key not in ambiguous}


def compare_weights(first, second):
    deltas = [sum(abs(a.get(bone, 0) - b.get(bone, 0)) for bone in a.keys() | b.keys())
              for key in first.keys() & second.keys() for a, b in [(first[key], second[key])]]
    return {
        "positions_matched": len(deltas), "positions_available": [len(first), len(second)],
        "mean_l1": round(statistics.fmean(deltas), 6) if deltas else None,
        "l1_above_0.01": sum(value > 0.01 for value in deltas),
    }


def displacement(measure, first, second):
    a, af = first
    b, bf = second
    if af != bf or len(a) != len(b):
        raise ValueError("Topología distinta entre muestras de la misma malla.")
    return measure.distribution([(p - q).length for p, q in zip(a, b, strict=True)])


def matrix_delta(first, second):
    result = {}
    for bone, points in first["bones"].items():
        a = list(map(Vector, points))
        b = list(map(Vector, second["bones"][bone]))
        result[bone] = {
            "translation_cm": round((b[0] - a[0]).length, 4),
            "basis_delta": round(max(((y - b[0]) - (x - a[0])).length
                                     for x, y in zip(a[1:], b[1:], strict=True)), 6),
        }
    return result


def measure_capture(folder, measure):
    capture = load(folder / "capture.json")
    if not capture.pop("complete", False):
        raise RuntimeError(capture.get("error", "Captura incompleta"))
    report, buffers = {}, {}
    for case, row in capture.items():
        path = folder / case
        cloth_bind, weights = weight_buffer(path / "resize-weights.json")
        body_bind, _ = weight_buffer(path / "body-weights.json")
        uv = uv_buffer(path / "resize-uv.json")
        data = report[case] = {"weights": weight_summary(weights), "materials": row["materials"],
                               "equipped": row["equipped"], "samples": {}, "motion": {}}
        phases = {tag: {part: measure.mesh(path / f"{tag}_{part}_matrix.obj") for part in ("body", "cloth")}
                  for tag in row["samples"]}
        faces = phases["bind"]["cloth"][1]
        data["bind"] = geometry_summary(cloth_bind, faces, uv)
        data["bind"]["evaluated_delta"] = displacement(measure, (cloth_bind, faces), phases["bind"]["cloth"])
        buffers[case] = (cloth_bind, weights, faces, uv)
        if (path / "ca-collection.json").is_file():
            ca = load(path / "ca-collection.json")
            ca_points = [Vector(v[:3]) for v in ca["vertices"]]
            ca_weights = [{ca["bones"][int(index)][0]: value
                           for index, value in zip(v[3::2], v[4::2], strict=True) if value > 0}
                          for v in ca["vertices"]]
            data["ca"] = {"weights": weight_summary(ca_weights), "sim_vertices": ca["sim_vertices"],
                          "geometry_sha16": digest(signature(ca_points, ca["faces"])),
                          "triangles": len(ca["faces"])}
            data["ca_vs_resize"] = compare_weights(weights_by_position(ca_points, ca_weights),
                                                  weights_by_position(cloth_bind, weights))
            if (path / "skeletal-weights.json").is_file():
                sk_points, sk_weights = weight_buffer(path / "skeletal-weights.json")
                data["skeletal"] = weight_summary(sk_weights)
                data["skeletal"]["matching_local_bind_bones"] = [
                    bone for bone, transform in row["skeletal_bind"].items() if row["body_bind"][bone] == transform
                ]
                data["skeletal_vs_ca"] = compare_weights(weights_by_position(sk_points, sk_weights),
                                                        weights_by_position(ca_points, ca_weights))
        for tag, parts in phases.items():
            body, cloth = parts["body"], parts["cloth"]
            contacts = measure.compare(cloth, {"Body": body}, row["samples"][tag]["joints_cm"])
            collapsed, stretched = map(sum, zip(*measure.strain_faces((cloth_bind, faces), cloth), strict=True))
            contacts["strain_from_bind"] = {"area_collapse": collapsed, "edge_stretch": stretched}
            data["samples"][tag] = contacts
        data["body_bind"] = {
            "vertices": len(body_bind),
            "geometry_sha16": digest(signature(body_bind, phases["bind"]["body"][1])),
            "evaluated_delta": displacement(measure, (body_bind, phases["bind"]["body"][1]), phases["bind"]["body"]),
        }
        for clip, frames in row["frames"].items():
            first, second = f"{clip}_0", f"{clip}_1"
            matrices = matrix_delta(row["samples"][first], row["samples"][second])
            movement = {part: displacement(measure, phases[first][part], phases[second][part])
                        for part in ("cloth", "body")}
            frame_count = len(list((path / clip).glob("*.png")))
            data["motion"][clip] = {
                "sample_times": [row["samples"][tag]["seconds"] for tag in (first, second)],
                "matrices": matrices, **movement, "rendered_frames": frame_count, "fps": frames["fps"],
                "verified": (
                    sum(bone["basis_delta"] > 0.0001 for bone in matrices.values()) >= 2
                    and all(part["median_mm"] > 0.1 for part in movement.values())
                    and frame_count == len(frames["times"]) > 1
                ),
            }
    for case, (points, weights, faces, uv) in buffers.items():
        prefix, route, target = case.rsplit("_", 2)
        original = f"{prefix}_CONTROL_{target}"
        if original != case and original in buffers:
            a, w, f, u = buffers[original]
            ours, theirs = signature(points, faces, uv), signature(a, f, u)
            comparison = report[case]["compare_control"] = {
                "matched_triangles_position_and_uv0": sum((ours & theirs).values()),
                "same_triangle_order": faces == f, "same_uv0_buffer": uv == u,
                "weights": compare_weights(weights_by_position(a, w), weights_by_position(points, weights)),
            }
            if faces == f and uv == u:
                comparison["bind_position_delta"] = displacement(measure, (a, f), (points, faces))
        route_a = f"{prefix}_A_{target}"
        if route == "B" and route_a in buffers:
            a, w, f, u = buffers[route_a]
            report[case]["compare_a"] = {
                "same_triangle_order": faces == f, "same_uv0_buffer": uv == u,
                "same_bind_positions": points == a, "same_named_weights": weights == w,
                "weights": compare_weights(weights_by_position(a, w), weights_by_position(points, weights)),
            }
        source = f"{prefix}_{route}_source"
        if target == "other" and source in buffers:
            a, _, f, u = buffers[source]
            if faces == f and uv == u:
                report[case]["resize_from_source"] = displacement(measure, (a, f), (points, faces))
            else:
                source_surface, target_surface = measure.tree((a, f)), measure.tree((points, faces))
                report[case]["resize_from_source_surface"] = measure.distribution(
                    [source_surface.find_nearest(p)[3] for p in points] +
                    [target_surface.find_nearest(p)[3] for p in a]
                )
    return report


if __name__ == "__main__":
    capture_path, historical_tool, output_path = map(Path, sys.argv[sys.argv.index("--") + 1:])
    sys.path.insert(0, str(historical_tool.resolve()))
    import medir_pose

    report = measure_capture(capture_path, medir_pose)
    output_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
