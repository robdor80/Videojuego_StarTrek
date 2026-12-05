"""Fit an aligned garment to a MetaHuman Full Body by regional radial clearance.

The input can be a named BLEND object, GLB or FBX. Coordinates and offsets are
in metres. Outputs with unresolved intersections require diagnostic mode.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path
import sys
import time

import bmesh
import bpy
from mathutils import Euler, Matrix, Vector
from mathutils.bvhtree import BVHTree

sys.path.insert(0, str(Path(__file__).parent))
from ajustar_talla import load_mesh, overlap, self_contacts, smoothstep, triangles
from medir_pose import distribution
from preparar_geometria import prepare


def import_garment(path, name):
    if path.suffix.casefold() == '.blend':
        with bpy.data.libraries.load(str(path)) as (source, imported):
            if name not in source.objects:
                raise ValueError(f'La prenda {name} no existe en el BLEND.')
            imported.objects = [name]
        garment = imported.objects[0]
        bpy.context.collection.objects.link(garment)
    elif path.suffix.casefold() in {'.glb', '.gltf'}:
        previous = set(bpy.data.objects)
        bpy.ops.import_scene.gltf(filepath=str(path))
        (garment,) = [obj for obj in bpy.data.objects if obj not in previous and obj.type == 'MESH'
                      and (not name or obj.name == name)]
    else:
        return load_mesh(path, object_name=name)
    bpy.context.view_layer.update()
    world = garment.matrix_world.copy()
    garment.parent = None
    garment.matrix_world = Matrix.Identity(4)
    garment.data.transform(world)
    return garment


def centerline(point, joints, category):
    side = 'l' if point.x > 0 else 'r'
    z = point.z
    if z >= joints['neck_01'].z:
        lower, upper = joints['neck_01'], joints['neck_02']
    elif z >= joints['spine_05'].z:
        lower, upper = joints['spine_05'], joints['neck_01']
    elif z >= joints['spine_04'].z:
        lower, upper = joints['spine_04'], joints['spine_05']
    else:
        lower, upper = joints['pelvis'], joints['spine_04']
    fraction = min(1.0, max(0.0, (z - lower.z) / (upper.z - lower.z)))
    torso = Vector((0, lower.y + (upper.y - lower.y) * fraction, z))
    if category in {'pantalon', 'mono'} and z < joints['pelvis'].z:
        thigh, knee, ankle = (joints[bone + side] for bone in ('thigh_', 'calf_', 'foot_'))
        start, end = (thigh, knee) if z >= knee.z else (knee, ankle)
        fraction = min(1.0, max(0.0, (z - start.z) / (end.z - start.z)))
        leg = start.lerp(end, fraction)
        leg.z = z
        influence = smoothstep((joints['pelvis'].z - z) / .12)
        influence *= smoothstep(abs(point.x) / .04)
        return torso.lerp(leg, influence), 0.0
    if category in {'falda', 'pantalon'}:
        return torso, 0.0
    start, end = (joints[bone + side] for bone in ('upperarm_', 'lowerarm_'))
    axis = end - start
    along = (point - start).dot(axis) / axis.length_squared
    arm_center = start + axis * min(.90, max(-.15, along))
    width = abs(start.x)
    arm = smoothstep((abs(point.x) - width * .92) / .062) * smoothstep((z - start.z + .26) / .10)
    if category == 'vestido':
        arm *= smoothstep((z - joints['spine_04'].z + .02) / .06)
    return torso.lerp(arm_center, arm), arm


def clearance_floor(body, point, center, offset, limit):
    outward = point - center
    if outward.length < 1e-5:
        return None, None
    outward.normalize()
    # Search a bounded corridor around the garment. This avoids collecting
    # a distant limb or the opposite side of the torso.
    hit, normal, _, _ = body.ray_cast(point + outward * limit, -outward, limit * 1.72)
    if hit is None or normal.dot(outward) < .20:
        return outward, None
    return outward, (hit - point).dot(outward) + offset / max(.45, normal.dot(outward))


def vertex_neighbors(mesh):
    neighbors = {}
    for vertex in mesh.verts:
        weighted = [(edge.other_vert(vertex), 1 / max(.002, edge.calc_length())) for edge in vertex.link_edges]
        total = sum(weight for _, weight in weighted)
        neighbors[vertex] = [(other, weight / total) for other, weight in weighted]
    return neighbors


def shift_field(mesh, body, joints, category, clearance, preserve, limit):
    initial = {vertex: vertex.co.copy() for vertex in mesh.verts}
    neighbors = vertex_neighbors(mesh)
    normal = {}
    floor = {}
    wanted = {}
    shifts = {}
    for vertex, point in initial.items():
        center, _ = centerline(point, joints, category)
        hem = category in {'vestido', 'falda'} and point.z < joints['pelvis'].z - .09
        margin = clearance + (.006 if hem else 0)
        direction, required = clearance_floor(body, point, center, margin, limit)
        normal[vertex] = direction or Vector((0, 0, 1))
        floor[vertex] = required if required is not None and required > 0 else 0.0
        if required is None:
            desired = 0.0
        elif required > 0:
            desired = required
        else:
            inward = .12 if hem else (1 - preserve)
            desired = max(-.025, required * inward)
        wanted[vertex] = normal[vertex] * desired
        shifts[vertex] = wanted[vertex].copy()

    for _ in range(16):
        proposals = {}
        for vertex, links in neighbors.items():
            neighbor = sum((shifts[other] * weight for other, weight in links), Vector())
            field = wanted[vertex].lerp(neighbor, .74)
            protected = floor[vertex]
            if protected > 0:
                field += normal[vertex] * max(0.0, protected - field.dot(normal[vertex]))
            if field.length > limit:
                field.length = limit
            proposals[vertex] = field
        shifts = proposals
    for vertex, point in initial.items():
        vertex.co = point + shifts[vertex]
    return initial, normal, neighbors


def refine_crossings(mesh, body, initial, directions, neighbors, clearance, limit):
    history = []
    for _ in range(12):
        crossing = overlap(mesh, body)
        history.append(len(crossing))
        if not crossing:
            break
        pushes = {}
        for face_idx in crossing:
            face = mesh.faces[face_idx]
            points = [v.co for v in face.verts]
            for i in range(6):
                for j in range(6 - i):
                    bary = (1 - (i + j) / 5, i / 5, j / 5)
                    sample = sum((p * w for p, w in zip(points, bary)), Vector())
                    hit, normal, _, _ = body.find_nearest(sample)
                    need = clearance - (sample - hit).dot(normal)
                    if need < 0:
                        continue
                    for vert, weight in zip(face.verts, bary):
                        alignment = directions[vert].dot(normal)
                        if weight > 0 and alignment > .23:
                            push = min(.012, need / alignment)
                            pushes[vert] = max(pushes.get(vert, 0.0), push)
        if not pushes:
            break
        for vertex, links in neighbors.items():
            relax = sum(pushes.get(other, 0.0) * weight for other, weight in links)
            move = max(pushes.get(vertex, 0.0), relax * .44)
            delta = vertex.co - initial[vertex] + directions[vertex] * move
            if delta.length > limit:
                delta.length = limit
            vertex.co = initial[vertex] + delta
    return history


def fit(source, reference, output, config):
    start = time.perf_counter()
    category = config.get('category', 'camiseta')
    clearance = config.get('clearance_mm', 4) / 1000
    limit = config.get('max_mm', 95) / 1000
    preserve = config.get('preserve', .70)
    weld = config.get('weld_m', 0)
    subdivision = config.get('subdivide', 0)
    geometry_options = config.get('geometry')
    offset = config.get('offset_m', (0, 0, 0))
    scale = config.get('scale_xyz', (1, 1, 1))
    rotation = config.get('rotation_deg', (0, 0, 0))
    if geometry_options is not None and (not isinstance(geometry_options, dict) or subdivision):
        raise ValueError('geometry requiere un objeto de configuración y no admite subdivide.')
    if (category not in {'camiseta', 'vestido', 'falda', 'pantalon', 'mono'} or not 0 <= preserve <= 1
        or not 0 <= clearance < limit or weld < 0 or subdivision < 0
            or len(offset) != 3 or len(scale) != 3 or len(rotation) != 3 or min(scale) <= 0
            or not all(math.isfinite(value) for value in (clearance, limit, weld, subdivision, *offset, *scale, *rotation))):
        raise ValueError('Configuración anatómica o transformación inválida.')
    bpy.ops.wm.read_factory_settings(use_empty=True)
    obj = import_garment(source, config.get('object'))
    joints = {}
    body_obj = load_mesh(reference, joints)
    joints = {name: Vector(position) for name, position in joints.items()}
    body_points = [v.co.copy() for v in body_obj.data.vertices]
    surface = BVHTree.FromPolygons(body_points, triangles(body_obj), all_triangles=True)
    mesh = bmesh.new()
    mesh.from_mesh(obj.data)
    matrix = Matrix.Translation(Vector(offset))
    matrix @= Euler(tuple(map(math.radians, rotation)), 'XYZ').to_matrix().to_4x4()
    matrix @= Matrix.Diagonal((*scale, 1.0))
    mesh.transform(matrix)
    report_path = output.with_suffix('.json')
    result = {'input': source.name, 'body': reference.name, 'config': config}
    if geometry_options is not None:
        max_faces = geometry_options.get('max_triangles', 100000)
        if type(max_faces) is not int or max_faces < 1:
            raise ValueError('max_triangles debe ser un entero positivo.')
        triangle_count = sum(len(face.verts) - 2 for face in mesh.faces)
        if not 0 < triangle_count <= max_faces:
            result.update(accepted=False, geometry={'reasons': ['triangle_budget'], 'input_triangles': triangle_count},
                          seconds=round(time.perf_counter() - start, 3))
            report_path.write_text(json.dumps(result, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
            mesh.free()
            raise RuntimeError(f'Prenda fuera del presupuesto geométrico. Véase {report_path}.')
    vertices_before_weld = len(mesh.verts)
    if weld:
        bmesh.ops.remove_doubles(mesh, verts=list(mesh.verts), dist=weld)
    if subdivision:
        edges = [edge for edge in mesh.edges if edge.calc_length() > subdivision]
        bmesh.ops.subdivide_edges(mesh, edges=edges, cuts=1, use_grid_fill=True)
    bmesh.ops.triangulate(mesh, faces=list(mesh.faces))
    mesh.normal_update()
    if geometry_options is not None:
        geometry = prepare(mesh, geometry_options, not any(
            not attr.is_internal and attr.domain == 'CORNER' and attr.name not in obj.data.uv_layers
            for attr in obj.data.attributes
        ))
        geometry['weld_m'] = weld
        geometry['welded_vertices'] = vertices_before_weld - len(mesh.verts)
        result['geometry'] = geometry
        if geometry['reasons']:
            result.update(accepted=False, seconds=round(time.perf_counter() - start, 3))
            report_path.write_text(json.dumps(result, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
            mesh.free()
            raise RuntimeError(f'Preparación geométrica rechazada. Véase {report_path}.')
    start_crossings = len(overlap(mesh, surface))
    start_self = self_contacts(mesh)
    initial, directions, neighbors = shift_field(mesh, surface, joints, category, clearance, preserve, limit)
    shifted = len(overlap(mesh, surface))
    history = refine_crossings(mesh, surface, initial, directions, neighbors, clearance / 2, limit)
    remaining = overlap(mesh, surface)
    now = len(remaining)
    new_self = self_contacts(mesh)
    new_points = [v.co.copy() for v in mesh.verts]
    start_points = list(initial.values())
    result.update({
        'vertices':len(mesh.verts),'triangles':len(mesh.faces),
        'start_intersections':start_crossings,'initial_fit_intersections':shifted,'intersections_after':now,
        'self_contacts_before':start_self,'self_contacts_after':new_self,'correction_history':history,
        'nonmanifold_edges':sum(len(edge.link_faces)>2 for edge in mesh.edges),
        'degenerate_faces':sum(face.calc_area()<1e-10 for face in mesh.faces),
        'boundary_edges':sum(edge.is_boundary for edge in mesh.edges),
        'displacement':distribution([(vertex.co-pos).length for vertex,pos in initial.items()]),
        'gap_before':distribution([surface.find_nearest(p)[3] for p in start_points]),
        'gap_after':distribution([surface.find_nearest(p)[3] for p in new_points]),
        'width_before_cm':round(100*(max(p.x for p in start_points)-min(p.x for p in start_points)),3),
        'width_after_cm':round(100*(max(p.x for p in new_points)-min(p.x for p in new_points)),3),
        'residual_centers_cm':[[round(float(v)*100,2) for v in mesh.faces[i].calc_center_median()]
                               for i in sorted(remaining)[:25]],
        'largest_moves_cm':[[round(float(v)*100,2) for v in vert.co] for vert,pos in
                            sorted(initial.items(),key=lambda row:(row[0].co-row[1]).length,reverse=True)[:8]],
        'materials':[slot.name for slot in obj.material_slots],
        'seconds':round(time.perf_counter()-start,3)
    })
    accepted = not any(result[key] for key in ('intersections_after', 'self_contacts_after',
                                                'nonmanifold_edges', 'degenerate_faces'))
    if geometry_options is not None:
        result['accepted'] = False
    report_path.write_text(json.dumps(result, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    if not accepted and not config.get('diagnostic'):
        mesh.free()
        raise RuntimeError(f'Ajuste con defectos pendientes. Véase {report_path}.')
    mesh.normal_update()
    mesh.to_mesh(obj.data)
    mesh.free()
    bpy.ops.object.select_all(action='DESELECT')
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj
    exported = bpy.ops.export_scene.fbx(filepath=str(output), use_selection=True, object_types={'MESH'},
                                        mesh_smooth_type='FACE', add_leaf_bones=False,
                                        path_mode='COPY', embed_textures=True)
    if 'FINISHED' not in exported:
        raise RuntimeError(f'No se pudo exportar {output}.')
    if geometry_options is not None and accepted:
        result['accepted'] = True
        result['fbx_sha256'] = hashlib.sha256(output.read_bytes()).hexdigest()
        report_path.write_text(json.dumps(result, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source',type=Path)
    parser.add_argument('reference',type=Path)
    parser.add_argument('output',type=Path)
    parser.add_argument('config',type=Path)
    args = parser.parse_args(sys.argv[sys.argv.index('--')+1:])
    if args.output.exists() or args.output.with_suffix('.json').exists():
        parser.error('Usa archivos nuevos de salida.')
    fit(args.source,args.reference,args.output,json.loads(args.config.read_text(encoding='utf-8-sig')))
