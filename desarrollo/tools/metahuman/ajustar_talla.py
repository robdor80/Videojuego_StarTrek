"""Generate one fitted FBX on matching-topology MetaHuman bodies in Blender.

Read fitting settings and paths from the JSON following --. Work in metres.
Paired bodies must have compatible topology and UV correspondence.
"""
from collections import defaultdict
import json
import math
from pathlib import Path
import sys

import bmesh
import bpy
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree
from mathutils.geometry import barycentric_transform

sys.path.insert(0, str(Path(__file__).parent))
from perfiles_anatomicos import resolve_fit


def load_mesh(path, anchors=None, object_name=None):
    existing = set(bpy.data.objects)
    bpy.ops.import_scene.fbx(filepath=str(path), use_anim=False)
    meshes = [obj for obj in bpy.data.objects if obj not in existing and obj.type == "MESH"]
    candidates = [obj for obj in meshes if object_name is None or obj.name == object_name]
    if len(candidates) != 1:
        raise ValueError(f"{path}: selecciona una única malla entre {[obj.name for obj in meshes]}.")
    obj = candidates[0]
    bpy.context.view_layer.update()
    if anchors is not None:
        rig = obj.find_armature()
        if rig is None:
            raise ValueError(f'{path}: se necesita el esqueleto del FBX para las regiones normalizadas.')
        anchors.update({bone.name: tuple(rig.matrix_world @ bone.head_local) for bone in rig.data.bones})
    world = obj.matrix_world.copy()
    obj.parent = None
    obj.matrix_world = Matrix.Identity(4)
    obj.data.transform(world)
    return obj


def triangles(body):
    body.data.calc_loop_triangles()
    return [tuple(triangle.vertices) for triangle in body.data.loop_triangles]


def uv_groups(body):
    mesh = body.data
    if not mesh.uv_layers:
        raise ValueError(f"{body.name}: falta el UV corporal para identificar los vÃ©rtices.")
    uv_data = mesh.uv_layers[0].uv
    signatures = [set() for _ in mesh.vertices]
    for loop in mesh.loops:
        signatures[loop.vertex_index].add(tuple(round(float(v), 6) for v in uv_data[loop.index].vector))
    groups = defaultdict(list)
    for index, key in enumerate(signatures):
        groups[frozenset(key)].append(index)
    return groups


def vertex_map(source, target, source_tri, target_tri):
    if len(source.data.vertices) != len(target.data.vertices):
        raise ValueError("Los Full Body tienen distinto nÃºmero de vÃ©rtices.")
    a, b = uv_groups(source), uv_groups(target)
    if a.keys() != b.keys() or any(len(indices) != len(b[key]) for key, indices in a.items()):
        raise ValueError("Los Full Body difieren en su correspondencia UV.")
    mapped = {}
    for key, indices in a.items():
        available = set(b[key])
        for index in indices:
            if index in available:
                mapped[index] = index
                available.remove(index)
        for index in indices:
            if index not in mapped:
                nearest = min(available, key=lambda other: (
                    (source.data.vertices[index].co - target.data.vertices[other].co).length_squared, other
                ))
                mapped[index] = nearest
                available.remove(nearest)
    remapped = {tuple(sorted(mapped[i] for i in triangle)) for triangle in source_tri}
    topology = {tuple(sorted(triangle)) for triangle in target_tri}
    if remapped != topology:
        raise ValueError(f"Correspondencia incompleta: {len(remapped & topology)} de {len(topology)} triÃ¡ngulos.")
    return [mapped[i] for i in range(len(mapped))]


def bounds(points):
    lo = [min(v[i] for v in points) for i in range(3)]
    hi = [max(v[i] for v in points) for i in range(3)]
    return lo, hi


def smoothstep(t):
    t = min(1.0, max(0.0, t))
    return t * t * (3 - 2 * t)


def trim_position(point, regions):
    result = point.copy()
    for region in regions:
        low, high = region["height_m"]
        ramp = region["blend_m"]
        influence = smoothstep((point.z - low) / ramp) * smoothstep((high - point.z) / ramp)
        min_x = region.get("min_abs_x_m", 0)
        if min_x:
            influence *= smoothstep((abs(point.x) - min_x) / ramp)
        max_x = region.get("max_abs_x_m")
        if max_x is not None:
            influence *= smoothstep((max_x - abs(point.x)) / ramp)
        front_y = region.get("front_below_y_m")
        if front_y is not None:
            influence *= smoothstep((front_y - point.y) / ramp)
        x, y = region.get("scale_xy", [1, 1])
        result.x *= 1 + (x-1)*influence
        pivot_y = region.get("pivot_y_m", 0)
        result.y = pivot_y + (result.y - pivot_y) * (1 + (y - 1) * influence)
        z = region.get("scale_z", 1)
        if z != 1:
            pivot_z = region["pivot_z_m"]
            result.z = pivot_z + (result.z - pivot_z) * (1 + (z - 1) * influence)
        result += Vector(region.get("offset_m", (0, 0, 0))) * influence
    return result


def deform(mesh, source, target, settings):
    anchor = BVHTree.FromPolygons(source[0], source[1], all_triangles=True)
    offsets = {}
    for vertex in mesh.verts:
        position = vertex.co
        loc, _, idx, _ = anchor.find_nearest(position)
        indexes = source[1][idx]
        projected = barycentric_transform(
            loc, *(source[0][i] for i in indexes), *(target[0][i] for i in indexes)
        )
        offsets[vertex] = projected - loc
    weight = settings.get("smooth_weight", 0.30)
    for _ in range(settings.get("smooth_iterations", 3)):
        smoothed = {}
        for v in mesh.verts:
            adj = [edge.other_vert(v) for edge in v.link_edges]
            if adj:
                smoothed[v] = offsets[v].lerp(sum((offsets[a] for a in adj), Vector())/len(adj), weight)
            else:
                smoothed[v] = offsets[v]
        offsets = smoothed
    for v in mesh.verts:
        transported = trim_position(v.co, settings.get("regions", [])) + offsets[v]
        v.co = trim_position(transported, settings.get("target_regions", []))


def bridge_front(mesh, settings):
    for profile in settings.get("front_envelopes", []):
        low, high = profile["height_m"]
        lateral = profile["max_abs_x_m"]
        fade = profile["blend_m"]
        limit = profile["max_mm"] / 1000
        tree = BVHTree.FromBMesh(mesh)
        depth = min(v.co.y for v in mesh.verts) - 1
        direction = Vector((0, 1, 0))
        for vertex in mesh.verts:
            x, y, z = vertex.co
            if not (low < z < high and abs(x) < lateral and y < profile["front_below_y_m"]):
                continue
            visible, _, _, _ = tree.ray_cast(Vector((x, depth, z)), direction)
            if visible is None or y - visible.y > .003:
                continue
            bottom, _, _, _ = tree.ray_cast(Vector((x, depth, low)), direction)
            top, _, _, _ = tree.ray_cast(Vector((x, depth, high)), direction)
            if bottom is None or top is None:
                continue
            t = smoothstep((z - low) / (high - low))
            front = bottom.y + (top.y - bottom.y) * t
            influence = smoothstep((lateral - abs(x)) / fade)
            vertex.co.y -= min(limit, max(0, y - front)) * influence


def overlap(mesh, body):
    mesh.faces.ensure_lookup_table()
    mesh.faces.index_update()
    return {i for i, _ in BVHTree.FromBMesh(mesh).overlap(body)}


def contact_samples(face, dense):
    yield face.calc_center_median()
    for edge in face.edges:
        yield (edge.verts[0].co + edge.verts[1].co) / 2
    if dense:
        points = [v.co for v in face.verts]
        first = points[0]
        steps = 8
        for second, third in zip(points[1:], points[2:]):
            for i in range(steps + 1):
                for j in range(steps + 1 - i):
                    yield first + (second - first) * (i / steps) + (third - first) * (j / steps)


def self_contacts(mesh):
    mesh.faces.ensure_lookup_table()
    mesh.faces.index_update()
    tree = BVHTree.FromBMesh(mesh)
    corners = [set(face.verts) for face in mesh.faces]
    return sum(a < b and not corners[a] & corners[b] for a, b in tree.overlap(tree))


def check_settings(settings):
    clearance = settings.get("clearance_mm", 2)
    limit = settings.get("max_local_mm", 20)
    if not 0 <= clearance <= limit or not math.isfinite(limit):
        raise ValueError("La holgura y el lÃ­mite de correcciÃ³n deben ser finitos y no negativos.")
    if any(not (0 <= band.get("clearance_mm", clearance) <= limit)
           for band in settings.get("clearance_bands", ())):
        raise ValueError("La holgura regional debe estar dentro del límite de corrección.")
    if not 0 <= settings.get("smooth_weight", .30) <= 1:
        raise ValueError("El peso de suavizado debe estar en el intervalo 0â€“1.")
    for region in [*settings.get("regions", []), *settings.get("target_regions", [])]:
        low, high = region["height_m"]
        if not low < high or not region["blend_m"] > 0:
            raise ValueError("La regiÃ³n necesita un intervalo de altura y una transiciÃ³n positivos.")
        if any(not math.isfinite(scale) or scale <= 0
               for scale in [*region.get("scale_xy", [1, 1]), region.get("scale_z", 1)]):
            raise ValueError("Los factores de entalle deben ser finitos y positivos.")
    for envelope in settings.get("front_envelopes", []):
        low, high = envelope["height_m"]
        if not low < high or any(not math.isfinite(envelope[key]) or envelope[key] <= 0
                                 for key in ("blend_m", "max_mm", "max_abs_x_m")):
            raise ValueError("La envolvente frontal necesita una altura, anchura, transiciÃ³n y lÃ­mite vÃ¡lidos.")


def regional_clearance(point, bands, default):
    result = default
    influence_total = 0.0
    delta = 0.0
    for band in bands:
        if "clearance_mm" not in band:
            continue
        low, high = band["height_m"]
        ramp = band["blend_m"]
        influence = smoothstep((point.z - low) / ramp) * smoothstep((high - point.z) / ramp)
        if "min_abs_x_m" in band:
            influence *= smoothstep((abs(point.x) - band["min_abs_x_m"]) / ramp)
        if "max_abs_x_m" in band:
            influence *= smoothstep((band["max_abs_x_m"] - abs(point.x)) / ramp)
        delta += (band["clearance_mm"] / 1000 - default) * influence
        influence_total += influence
    result += delta / max(1.0, influence_total)
    return result


def correct_contacts(mesh, body, settings):
    clearance = settings.get("clearance_mm", 2) / 1000
    bands = settings.get("clearance_bands", ())
    limit = settings.get("max_local_mm", 20) / 1000
    initial = {v: v.co.copy() for v in mesh.verts}
    metrics = []
    for _ in range(settings.get("correction_steps", 16)):
        intersecting = overlap(mesh, body)
        metrics.append(len(intersecting))
        if not intersecting:
            break
        pushes = {}
        dense = len(intersecting) <= 16
        for idx in sorted(intersecting):
            face = mesh.faces[idx]
            for point in contact_samples(face, dense):
                loc, normal, _, _ = body.find_nearest(point)
                signed = (point - loc).dot(normal)
                regional = regional_clearance(point, bands, clearance)
                delta = regional - signed
                if delta <= 0:
                    continue
                for vert in face.verts:
                    pushes.setdefault(vert, []).append(normal * delta)
        if not pushes:
            break
        for vert, votes in pushes.items():
            step = sum(votes, Vector()) / len(votes)
            displacement = vert.co + step - initial[vert]
            if displacement.length > limit:
                displacement.length = limit
            vert.co = initial[vert] + displacement
    moved = [(v.co - initial[v]).length * 1000 for v in mesh.verts]
    return {
        "iterations": metrics,
        "intersections_after": len(overlap(mesh, body)),
        "vertices_corrected": sum(value > .05 for value in moved),
        "max_displacement_mm": round(max(moved), 4),
    }


def main(config):
    output = Path(config["output"])
    report_path = Path(config["report"])
    if report_path.resolve() == output.resolve():
        raise ValueError("Los archivos de malla e informe deben ser distintos.")
    for path in (output, report_path):
        if path.exists():
            raise FileExistsError(path)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    garment = load_mesh(config["garment"])
    settings = config.get("fit", {})
    normalized = settings.get("anatomical_profile") is not None
    source_joints, target_joints = ({}, {}) if normalized else (None, None)
    source = load_mesh(config["source_body"], source_joints)
    target = load_mesh(config["target_body"], target_joints)
    settings = resolve_fit(settings, source_joints, target_joints)
    check_settings(settings)
    source_tri, target_tri = triangles(source), triangles(target)
    source_pos = [v.co.copy() for v in source.data.vertices]
    target_pos = [v.co.copy() for v in target.data.vertices]
    mapping = vertex_map(source, target, source_tri, target_tri)
    corresponding = [target_pos[index] for index in mapping]
    if any(not all(map(math.isfinite, p)) for p in source_pos + target_pos):
        raise ValueError("Posiciones no finitas en el cuerpo.")
    mesh = bmesh.new()
    mesh.from_mesh(garment.data)
    if not mesh.verts or not mesh.faces:
        raise ValueError("La prenda necesita vÃ©rtices y caras.")
    target_bvh = BVHTree.FromPolygons(target_pos, target_tri, all_triangles=True)
    before = len(overlap(mesh, target_bvh))
    initial_self = self_contacts(mesh)
    deform(mesh, (source_pos, source_tri), (corresponding, source_tri), settings)
    bridge_front(mesh, settings)
    initial = len(overlap(mesh, target_bvh))
    report = correct_contacts(mesh, target_bvh, settings)
    final_self = self_contacts(mesh)
    report.update({"source_vertices": len(source_pos), "source_triangles": len(source_tri),
                   "normalized_fit": normalized, "regional_clearance": settings.get("clearance_bands", []),
                   "vertices_remapped": sum(index != other for index, other in enumerate(mapping)),
                   "intersections_before": before, "intersections_after_transfer": initial,
                   "self_contacts_before": initial_self, "self_contacts_after": final_self,
                   "boundary_edges": sum(edge.is_boundary for edge in mesh.edges),
                   "garment_bounds_m": bounds([v.co for v in mesh.verts]),
                   "nonmanifold_edges": sum(len(e.link_faces)>2 for e in mesh.edges),
                   "degenerate_faces": sum(f.calc_area()<1e-10 for f in mesh.faces)})
    report_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    needs_review = (report["intersections_after"] or report["nonmanifold_edges"]
                    or report["degenerate_faces"] or final_self > initial_self)
    if needs_review and not config.get("diagnostic_export", False):
        raise RuntimeError(f"Ajuste pendiente de revisiÃ³n. Consulta {report_path}.")
    mesh.normal_update()
    mesh.to_mesh(garment.data)
    mesh.free()
    bpy.ops.object.select_all(action="DESELECT")
    garment.select_set(True)
    bpy.context.view_layer.objects.active = garment
    bpy.ops.export_scene.fbx(filepath=str(output), use_selection=True, object_types={"MESH"},
                             mesh_smooth_type="FACE", add_leaf_bones=False)


if __name__ == "__main__":
    path = Path(sys.argv[sys.argv.index("--") + 1])
    main(json.loads(path.read_text(encoding="utf-8-sig")))
