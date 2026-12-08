"""Measure probe OBJ snapshots exported in a common metre-space frame."""
from collections import defaultdict
import argparse
import json
from pathlib import Path
import statistics
import sys

from mathutils import Vector
from mathutils.bvhtree import BVHTree


def mesh(path):
    vertices, triangles = [], []
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        if not line.strip():
            continue
        label, *values = line.split()
        if label == "v":
            vertices.append(Vector(tuple(map(float, values))))
        elif label == "f":
            triangles.append(tuple(int(index) - 1 for index in values))
    return vertices, triangles


def tree(snapshot):
    return BVHTree.FromPolygons(*snapshot, all_triangles=True)


def mm(distance_metres):
    return round(1000 * distance_metres, 3)


def distribution(distances):
    values = sorted(distances)
    if not values:
        return None
    return {"count": len(values), "min_mm": mm(values[0]), "p10_mm": mm(values[len(values)//10]),
            "median_mm": mm(statistics.median(values)), "p90_mm": mm(values[len(values)*9//10]),
            "max_mm": mm(values[-1])}


def z_region(z, anchors):
    pelvis, chest, neck = (anchors[key][2] / 100 for key in ('pelvis','spine_05','neck_01'))
    if z >= neck - (neck - chest) * .32:
        return "cuello_hombros"
    if z >= chest - (chest - pelvis) * .34:
        return "torso_superior"
    if z >= pelvis:
        return "torso_inferior_cadera"
    return "falda_bajo"


def self_contact_pairs(points, faces, surface):
    unique = [{tuple(round(float(v), 6) for v in points[i]) for i in tri} for tri in faces]
    return {(a, b) for a, b in surface.overlap(surface) if a < b and not unique[a] & unique[b]}


def pose_strain(bind, posed, anchors):
    current, faces = posed
    by_region = defaultdict(lambda: {'area_collapse': 0, 'edge_stretch': 0})
    for (a, b, c), (collapse, stretch) in zip(faces, strain_faces(bind, posed), strict=True):
        center = (current[a] + current[b] + current[c]) / 3
        region = by_region[z_region(center.z, anchors)]
        region['area_collapse'] += collapse
        region['edge_stretch'] += stretch
    return dict(by_region)


def strain_faces(bind, posed):
    initial, bind_faces = bind
    current, faces = posed
    if bind_faces != faces or len(initial) != len(current):
        raise ValueError('La malla de bind y la pose no comparten topología.')
    for a, b, c in faces:
        cross_before = (initial[b]-initial[a]).cross(initial[c]-initial[a]).length
        cross_after = (current[b]-current[a]).cross(current[c]-current[a]).length
        collapse = cross_before > 1e-10 and cross_after < .35 * cross_before
        stretch = any((current[i]-current[j]).length > 1.5 * (initial[i]-initial[j]).length
                      for i, j in ((a, b), (b, c), (c, a)))
        yield collapse, stretch


def compare(garment, parts, anchors):
    points, faces = garment
    cloth = tree(garment)
    contacts = defaultdict(set)
    nearest = defaultdict(list)
    closest = [float('inf')] * len(points)
    for label, snapshot in parts.items():
        surface = tree(snapshot)
        for dress, _ in cloth.overlap(surface):
            center = sum((points[index] for index in faces[dress]), Vector()) / 3
            contacts[(label, z_region(center.z, anchors))].add(dress)
        for index, point in enumerate(points):
            location, _, _, distance = surface.find_nearest(point)
            if location is not None:
                nearest[(label, z_region(point.z, anchors))].append(distance)
                closest[index] = min(closest[index], distance)
    direct = defaultdict(list)
    for index, point in enumerate(points):
        direct[z_region(point.z, anchors)].append(closest[index])
    self_contacts = len(self_contact_pairs(points, faces, cloth))
    return {"triangle_contacts": {"/".join(key):len(ids) for key,ids in sorted(contacts.items())},
            "unsigned_vertex_gaps": {"/".join(key):distribution(values) for key,values in sorted(nearest.items())},
            "nearest_skin_by_region": {key:distribution(values) for key,values in sorted(direct.items())},
            "self_contacts": self_contacts}


def main(folder, output):
    capture = json.loads((folder / "visual_final.json").read_text(encoding="utf-8"))
    report = {}
    rows = dict(capture["profiles"])
    base = next((row for row in rows.values() if "anatomical_joints_cm" in row), None)
    if base:
        for clip in capture.get("animation", {}).values():
            for name, frame in clip.get("frames", {}).items():
                rows[name] = {**base, "skinning": frame["skinning"]}
        for name, skinning in capture.get("lod", {}).items():
            if "Body" in skinning and "Face" in skinning:
                rows[name] = {**base, "skinning": skinning}
    for name, row in rows.items():
        if "skinning" not in row:
            continue
        modes = {}
        motions = {}
        for label in row["skinning"]:
            bind_path = folder / f"{name}_{label}_bind.obj"
            skin_path = folder / f"{name}_{label}_skin.obj"
            if not bind_path.exists() or not skin_path.exists():
                raise FileNotFoundError(skin_path)
            bind, skin = mesh(bind_path), mesh(skin_path)
            if bind[1] != skin[1] or len(bind[0]) != len(skin[0]):
                raise ValueError(f"{name}/{label}: no hay correspondencia entre muestras.")
            motions[label] = distribution([(a-b).length for a,b in zip(bind[0],skin[0])])
            gpu_path = folder / f"{name}_{label}_gpu.obj"
            modes[label] = {"bind":bind, "skin":skin, "gpu":mesh(gpu_path) if gpu_path.exists() else None}
        cloth, = set(modes) - {"Face","Body"}
        selected = {}
        for key in ("bind", "skin", "gpu"):
            if all(row[key] for row in modes.values()):
                selected[key] = compare(modes[cloth][key], {part:modes[part][key] for part in ("Face","Body")},
                                        row["anatomical_joints_cm"])
        report[name] = {"component_skinning_displacement":motions, "comparisons":selected,
                        "capture_modes":row["skinning"], "materials":row["outfits"][0]["materials"]}
    output.write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    return report


def measure_transitions(folder, pose, sequences):
    report = {}
    for sequence in sequences:
        previous = None
        for name in sequence:
            components = pose[name]["capture_modes"]
            cloth, = set(components) - {"Face", "Body"}
            surfaces = {
                role: mesh(folder / f"{name}_{label}_skin.obj")
                for role, label in (("vestido", cloth), ("cuerpo", "Body"))
            }
            if previous is not None:
                before, old = previous
                distances = {}
                for role, surface in surfaces.items():
                    old_tree, new_tree = tree(old[role]), tree(surface)
                    distances[role] = distribution(
                        [new_tree.find_nearest(point)[3] for point in old[role][0]]
                        + [old_tree.find_nearest(point)[3] for point in surface[0]]
                    )
                report[f"{before}/{name}"] = distances
            previous = (name, surfaces)
    return report



def measure_creator(folder, output):
    capture = json.loads((folder / "creator.json").read_text(encoding="utf-8"))
    if not capture.get("complete") or capture.get("error"):
        raise ValueError("La captura de Creator está incompleta.")
    results = {}
    for garment, item in capture["items"].items():
        clips = results[garment] = {}
        for clip, frames in item["clips"].items():
            baseline = {}
            rows = []
            for index, frame in enumerate(frames):
                samples = {}
                metrics = {"time_seconds": frame["seconds"], "requested_seconds": frame["requested_seconds"]}
                for part in ("body", "cloth"):
                    samples[part] = mesh(folder / garment / f"{clip}_{index}_{part}_matrix.obj")
                    points, faces = samples[part]
                    first_points, first_faces = baseline.setdefault(part, (points, faces))
                    if len(points) != len(first_points) or faces != first_faces:
                        raise ValueError(f"{garment}/{clip}/{part}: topología variable entre muestras.")
                    displacement = max((a - b).length for a, b in zip(points, first_points, strict=True))
                    metrics[f"{part}_motion_cm"] = round(displacement * 100, 3)
                contacts = compare(samples["cloth"], {"Body": samples["body"]}, frame["joints_cm"])
                metrics["crossings_by_region"] = contacts["triangle_contacts"]
                metrics["cloth_self_contacts"] = contacts["self_contacts"]
                bind = folder / garment / f"{clip}_{index}_cloth_bind.obj"
                if bind.is_file():
                    metrics["strain_by_region"] = pose_strain(mesh(bind), samples["cloth"], frame["joints_cm"])
                rows.append(metrics)
            clips[clip] = rows
    output.write_text(json.dumps(results, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--creator", action="store_true", help="Medir mallas evaluadas en Creator")
    parser.add_argument("--transitions", type=Path, help="Informe de distancias entre anatomías consecutivas")
    parser.add_argument("--sequence", action="append", default=[], help="Nombres de perfiles separados por coma")
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    if args.creator:
        if args.transitions or args.sequence:
            parser.error("--creator no admite el análisis de transiciones de talla.")
        measure_creator(args.folder, args.output)
        sys.exit()
    pose = main(args.folder, args.output)
    if args.transitions:
        if not args.sequence:
            parser.error("--transitions requiere al menos una --sequence")
        rows = measure_transitions(args.folder, pose, [value.split(",") for value in args.sequence])
        args.transitions.write_text(json.dumps(rows, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
