"""Refine a fitted FBX using cross-section and contact samples from the Unreal probe."""
from collections import defaultdict
import json
from pathlib import Path
import sys

import bmesh
import bpy
from mathutils import Vector
from mathutils.kdtree import KDTree

sys.path.insert(0, str(Path(__file__).parent))
from ajustar_talla import load_mesh, self_contacts, smoothstep, triangles
from medir_pose import mesh as read_obj, tree


def snapshot(folder, name, component):
    points, faces = read_obj(folder / f"{name}_{component}_skin.obj")
    # The probe writes render-buffer triangles for two-sided queries. Reverse
    # their winding here to obtain outward-facing normals in Blender.
    return points, [tuple(reversed(tri)) for tri in faces]


def match_vertices(reference, points):
    lookup = KDTree(len(points))
    for index, point in enumerate(points):
        lookup.insert(point, index)
    lookup.balance()
    mapping = []
    for point in reference:
        _, index, distance = lookup.find(point)
        if distance > .0003:
            raise ValueError(f"El FBX y la talla exacta en Unreal difieren {distance*1000:.3f} mm.")
        mapping.append(index)
    if len(set(mapping)) != len(points):
        raise ValueError("No todos los vÃ©rtices del FBX tienen correspondencia con el Outfit.")
    return mapping


def samples(a, b, c):
    segments = 8
    for i in range(segments + 1):
        for j in range(segments + 1 - i):
            yield a + (b - a) * (i / segments) + (c - a) * (j / segments)


def add_votes(garment, surfaces, source_map, clearance, votes):
    points, faces = garment
    garment_tree = tree(garment)
    counts = {}
    for name, body in surfaces.items():
        contacts = {a for a, _ in garment_tree.overlap(body)}
        counts[name] = len(contacts)
        for index in sorted(contacts):
            orig_indices = [source_map[i] for i in faces[index]]
            for point in samples(*(points[i] for i in faces[index])):
                where, normal, _, _ = body.find_nearest(point)
                delta = clearance - (point - where).dot(normal)
                if delta > 0:
                    for original in orig_indices:
                        votes[original].append(normal * delta)
    return counts


def relax_front(points, adjacency, hull, config):
    low, high = config["height_m"]
    width = config["half_width_m"]
    strength = config.get("weight", .3)
    margin = config.get("clearance_mm", 1.5) / 1000
    limit = config.get("max_mm", 25) / 1000
    step = config.get("iterations", 18)
    baseline = [p.copy() for p in points]
    direction = Vector((0, 1, 0))
    initial_tree = hull["garment"]
    depth = min(v.y for v in points) - 1
    weights = {}
    limits = {}
    for i, point in enumerate(points):
        x, y, z = point
        if not (low < z < high and abs(x) < width and adjacency[i] and y < config["front_below_y_m"]):
            continue
        origin = Vector((x, depth, z))
        front, _, _, _ = initial_tree.ray_cast(origin, direction)
        if front is None or y - front.y > .003:
            continue
        body, _, _, _ = hull["body"].ray_cast(origin, direction)
        limit_y = min(y + limit, body.y - margin) if body is not None else y + limit
        weights[i] = strength * smoothstep((z-low)/.035) * smoothstep((high-z)/.035) * smoothstep((width-abs(x))/.04)
        limits[i] = (y-limit, max(y-limit, limit_y))
    for _ in range(step):
        updates = {}
        for i, weight in weights.items():
            pos = points[i]
            neighbors = [points[j] for j in adjacency[i]]
            balance = sum(p.y for p in neighbors) / len(neighbors)
            minimum, maximum = limits[i]
            updates[i] = min(maximum, max(minimum, pos.y + (balance - pos.y) * weight))
        for i, y in updates.items():
            points[i].y = y
    return max(abs(pt.y - origin.y)*1000 for pt, origin in zip(points, baseline))


def refine(config):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    obj = load_mesh(config["garment"])
    source_points = [v.co.copy() for v in obj.data.vertices]
    revised = [v.copy() for v in source_points]
    folder = Path(config["snapshots"])
    output, report_path = Path(config["output"]), Path(config["report"])
    if output.exists() or report_path.exists() or output.resolve() == report_path.resolve():
        raise ValueError("Usa archivos nuevos y distintos para salida e informe.")
    cloth = config.get("component", "ChaosClothComponent_0")
    exact = config["reference_profile"]
    model, topology = snapshot(folder, exact, cloth)
    if "index_reference_fbx" in config:
        indexed_mesh = load_mesh(config["index_reference_fbx"])
        same_topology = triangles(indexed_mesh) == triangles(obj)
        if not same_topology or len(indexed_mesh.data.vertices) != len(source_points):
            raise ValueError("El FBX índice y la talla que se refina tienen distinta topología.")
        index_points, index_faces = snapshot(folder, config["index_reference_profile"], cloth)
        if index_faces != topology:
            raise ValueError("La captura índice tiene distinta topología de render.")
        src_map = match_vertices(index_points, [v.co for v in indexed_mesh.data.vertices])
    else:
        src_map = match_vertices(model, source_points)
    adjacency = [[] for _ in source_points]
    for e in obj.data.edges:
        a, b = e.vertices
        adjacency[a].append(b)
        adjacency[b].append(a)
    instances = {}
    for label in config["profiles"]:
        rendered, faces = snapshot(folder, label, cloth)
        if faces != topology or len(rendered) != len(model):
            raise ValueError(f"{label}: los Ã­ndices de render difieren de la talla fuente.")
        instances[label] = (rendered, faces, {role:tree(snapshot(folder,label,role)) for role in ("Body","Face")})

    if "front_relaxation" in config:
        exact_body = tree(snapshot(folder,exact,"Body"))
        relaxed = relax_front(revised, adjacency, {"body":exact_body,"garment":tree((model,topology))}, config["front_relaxation"])
    else:
        relaxed = 0

    clearance = config.get("clearance_mm", 1.5) / 1000
    limit = config.get("max_contact_mm", 12) / 1000
    contact_movement = [Vector() for _ in source_points]
    rounds = []
    for _ in range(config.get("steps", 14)):
        counts = {}
        votes = defaultdict(list)
        for profile, (rendered, faces, surfaces) in instances.items():
            predicted = [point + (revised[src]-source_points[src]) for point,src in zip(rendered,src_map)]
            counts[profile] = add_votes((predicted,faces), surfaces, src_map, clearance, votes)
        rounds.append(counts)
        if not votes:
            break
        for index, moves in votes.items():
            shift = sum(moves, Vector()) / len(moves)
            new = contact_movement[index] + shift
            if new.length > limit:
                new.length = limit
            revised[index] += new - contact_movement[index]
            contact_movement[index] = new

    bm = bmesh.new()
    bm.from_mesh(obj.data)
    before = self_contacts(bm)
    for vertex in bm.verts:
        vertex.co = revised[vertex.index]
    after = self_contacts(bm)
    bm.normal_update()
    bm.to_mesh(obj.data)
    bm.free()
    remaining = {
        label: add_votes(([pt + revised[i]-source_points[i] for pt,i in zip(rendered,src_map)],faces),
                         surfaces,src_map,clearance,defaultdict(list))
        for label,(rendered,faces,surfaces) in instances.items()
    }
    report = {"predicted_contacts_before":rounds[0], "predicted_contacts_after":remaining,
              "iterations":len(rounds),"self_contacts_before":before,"self_contacts_after":after,
              "front_relaxation_max_mm":round(relaxed,3),
              "total_max_mm":round(max((a-b).length*1000 for a,b in zip(revised,source_points)),3)}
    report_path.write_text(json.dumps(report,indent=2)+"\n", encoding="utf-8")
    if after > before or any(any(parts.values()) for parts in remaining.values()):
        raise RuntimeError("Persisten contactos en el modelo de correcciÃ³n. Consulta el informe.")
    bpy.ops.object.select_all(action="DESELECT")
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.export_scene.fbx(filepath=str(output), use_selection=True, object_types={"MESH"},
                             mesh_smooth_type="FACE", add_leaf_bones=False)


if __name__ == "__main__":
    path = Path(sys.argv[sys.argv.index("--") + 1])
    config = json.loads(path.read_text(encoding="utf-8-sig"))
    if "creator" in config:
        from refinar_poses_creator import refine_creator
        refine_creator(config)
    else:
        refine(config)
