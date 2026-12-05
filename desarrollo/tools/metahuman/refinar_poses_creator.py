"""Refine a fitted cloth FBX with Creator captures and a measured skinning basis."""

import json
from pathlib import Path
import time

import bpy
import numpy as np
from mathutils import Vector

from ajustar_talla import load_mesh, triangles
from medir_pose import mesh, tree


def weld(points, tolerance):
    by_position = {}
    mapping = []
    unique = []
    for point in points:
        key = tuple(round(float(c) / tolerance) for c in point)
        if key not in by_position:
            by_position[key] = len(unique)
            unique.append(tuple(point))
        mapping.append(by_position[key])
    return np.asarray(unique), np.asarray(mapping)


def adjacency(count, faces):
    neighbors = [set() for _ in range(count)]
    face_counts = [0] * count
    for a, b, c in faces:
        for i, j, k in ((a, b, c), (b, a, c), (c, a, b)):
            neighbors[i].update((j, k))
            face_counts[i] += 1
    return neighbors, face_counts


def match_topology(source, source_faces, bind, render_faces):
    unique, split = weld(bind, 1.e-6)
    if len(unique) != len(source):
        unique, split = weld(bind, 1.e-5)
    if len(unique) != len(source):
        raise ValueError(f'La malla de render soldada tiene {len(unique)} vértices, la fuente {len(source)}.')

    n = len(source)
    source_graph, source_counts = adjacency(n, source_faces)
    bind_graph, bind_counts = adjacency(n, split[render_faces])
    graphs = source_graph + [{n + neighbor for neighbor in group} for group in bind_graph]
    colors = [(len(group), count) for group, count in zip(graphs, source_counts + bind_counts, strict=True)]
    for _ in range(50):
        signatures = [(color, tuple(sorted(colors[j] for j in neighbors)))
                      for color, neighbors in zip(colors, graphs, strict=True)]
        ids = {}
        updated = [ids.setdefault(signature, len(ids)) for signature in signatures]
        colors, previous = updated, colors
        if len(set(colors[:n])) == n or colors == previous:
            break

    if len(set(colors[:n])) != n or set(colors[:n]) != set(colors[n:]):
        raise ValueError('La topología del FBX y de Creator no tiene una correspondencia única.')
    by_color = {color: i for i, color in enumerate(colors[:n])}
    render_to_source = np.array([by_color[color] for color in colors[n:]])[split]
    mapped = sorted(tuple(sorted(tri)) for tri in render_to_source[render_faces])
    if mapped != sorted(tuple(sorted(tri)) for tri in source_faces):
        raise ValueError('La correspondencia cambia la conectividad de los triángulos.')
    return render_to_source, source_graph


def surface_normals(points, faces):
    normals = np.zeros_like(points)
    a, b, c = points[faces].transpose(1, 0, 2)
    face_normals = np.cross(b - a, c - a)
    for corner in range(3):
        np.add.at(normals, faces[:, corner], face_normals)
    return normals / np.linalg.norm(normals, axis=1)[:, None]


def local_resize(source, faces, bind, render_to_source, graph):
    """Estimate the local map of the parametric resize, using its measured rest geometry."""
    target = np.zeros_like(source)
    target[render_to_source] = bind
    normals = surface_normals(source, faces)
    target_normals = surface_normals(target, faces)
    transforms = []
    for i, group in enumerate(graph):
        near = sorted(group)
        x, y = source[near] - source[i], target[near] - target[i]
        scale = np.linalg.norm(x, axis=1).mean()
        a = np.vstack((x, normals[i] * scale))
        b = np.vstack((y, target_normals[i] * scale))
        transforms.append(np.linalg.lstsq(a, b, rcond=None)[0].T)
    result = np.asarray(transforms)
    if not np.isfinite(result).all() or np.linalg.det(result).min() <= 0 or np.linalg.cond(result).max() > 5:
        raise ValueError('No se puede invertir de forma fiable la aproximación local de redimensionado.')
    return result[render_to_source]


def crossings(points, faces, skin, count_self=False):
    cloth = tree(([Vector(point) for point in points], faces))
    contacts = sorted({a for a, _ in cloth.overlap(skin)})
    if not count_self:
        return contacts
    shared = [{tuple(round(float(v), 6) for v in points[i]) for i in tri} for tri in faces]
    return contacts, sum(a < b and not shared[a] & shared[b] for a, b in cloth.overlap(cloth))


BARYCENTRIC = np.asarray([(i / 4, j / 4, 1 - (i + j) / 4) for i in range(5) for j in range(5 - i)])


def contact_samples(faces, points, skin):
    samples = np.einsum('qj,fjk->fqk', BARYCENTRIC, points[faces])
    normals, signed = [], []
    for group in samples:
        for sample in group:
            point = Vector(sample)
            nearest, normal, _, _ = skin.find_nearest(point)
            normals.append(tuple(normal))
            signed.append((point - nearest).dot(normal))
    return np.asarray(normals).reshape(-1, len(BARYCENTRIC), 3), np.asarray(signed).reshape(-1, len(BARYCENTRIC))


def creator_poses(capture, case, first_bind, faces, resize, holdout):
    report = json.loads((capture / 'creator.json').read_text(encoding='utf-8-sig'))
    if not report.get('complete'):
        raise ValueError('La captura de Creator está incompleta.')
    folder = capture / case
    for clip, frames in report['items'][case]['clips'].items():
        for index, frame in enumerate(frames):
            tag = f'{clip}_{index}'
            if any(not frame[part].startswith('lod=0 ') for part in ('cloth', 'body')):
                raise ValueError(f'{tag}: se requiere LOD 0 para cuerpo y camiseta.')
            points, topology = mesh(folder / f'{tag}_cloth_matrix.obj')
            bind, bind_topology = mesh(folder / f'{tag}_cloth_bind.obj')
            if topology != faces or bind_topology != faces or bind != first_bind:
                raise ValueError(f'{tag}: cambiaron los vértices o la topología de render.')
            if len(points) != len(bind):
                raise ValueError(f'{tag}: cambió el número de vértices entre bind y pose.')
            body, body_faces = mesh(folder / f'{tag}_body_matrix.obj')
            skin = tree((body, [tuple(reversed(tri)) for tri in body_faces]))
            basis = np.loadtxt(folder / f'{tag}_cloth_basis.txt').reshape(-1, 3, 3).transpose(0, 2, 1)
            if len(basis) != len(bind) or not np.isfinite(basis).all() or np.linalg.cond(basis).max() > 25:
                raise ValueError(f'{tag}: transformación esquelética mal condicionada.')
            yield tag, frame['seconds'], np.asarray(points), basis @ resize, skin, tag not in holdout


def predicted_points(points, matrix, movement, render_to_source):
    return points + np.einsum('vij,vj->vi', matrix, movement[render_to_source])


def refine_creator(config):
    started = time.perf_counter()
    capture = Path(config['snapshots'])
    output, report_path = Path(config['output']), Path(config['report'])
    if output.suffix.lower() != '.fbx' or output.exists() or report_path.exists() or output.resolve() == report_path.resolve():
        raise ValueError('Usa un FBX de salida nuevo y un informe separado.')
    steps = config.get('steps', 24)
    limit = config.get('max_contact_mm', 12) / 1000
    if not isinstance(steps, int) or steps < 1 or not np.isfinite(limit) or limit <= 0:
        raise ValueError('Usa un límite de desplazamiento y un número de pasos positivos.')

    bpy.ops.wm.read_factory_settings(use_empty=True)
    obj = load_mesh(config['garment'])
    source = np.asarray([tuple(v.co) for v in obj.data.vertices])
    source_faces = np.asarray(triangles(obj))
    case = config['creator']
    bind, faces = mesh(capture / case / (config.get('bind_pose', 'rom_0') + '_cloth_bind.obj'))
    render_to_source, graph = match_topology(source, source_faces, np.asarray(bind), np.asarray(faces))
    resize = local_resize(source, source_faces, np.asarray(bind), render_to_source, graph)
    face_indices = np.asarray(faces)
    mapped_faces = render_to_source[face_indices]
    poses = list(creator_poses(capture, case, bind, faces, resize, set(config.get('holdout', []))))
    if not any(row[-1] for row in poses):
        raise ValueError('La captura no contiene poses para el ajuste.')

    initial = {tag: crossings(points, faces, skin, count_self=True) for tag, _, points, _, skin, _ in poses}
    movement = np.zeros_like(source)
    laplacian = np.zeros((len(source), len(source)))
    for i, neighbors in enumerate(graph):
        laplacian[i, sorted(neighbors)] = 1 / len(neighbors)
    active = {}
    for step in range(steps):
        update = np.zeros_like(source)
        total = np.zeros(len(source))
        for tag, _, points, matrix, skin, fit in poses:
            if not fit:
                continue
            moved = predicted_points(points, matrix, movement, render_to_source)
            if step % 5 == 0:
                active[tag] = sorted(set(initial[tag][0]) | set(crossings(moved, faces, skin)))
            indices = active[tag]
            if not indices:
                continue
            normals, signed = contact_samples(face_indices[indices], moved, skin)
            error = np.clip(.0008 - signed, 0, .035)
            # Pull back each posed contact normal through skinning and resize.
            gradient = np.einsum('fqk,fjki,qj->fqji', normals, matrix[face_indices[indices]], BARYCENTRIC)
            squared = (gradient**2).sum(axis=(2, 3))
            scale = np.divide(error, squared, out=np.zeros_like(error), where=squared > 1e-10)
            shift = np.einsum('fqji,fq->fji', gradient, scale)
            for corner in range(3):
                np.add.at(update, mapped_faces[indices, corner], shift[:, corner])
                np.add.at(total, mapped_faces[indices, corner], ((error > 0) * BARYCENTRIC[:, corner]).sum(axis=1))
        movement += .27 * update / np.maximum(total, 12)[:, None] + .16 * (laplacian @ movement - movement) - .025 * movement
        movement *= np.minimum(1, limit / np.maximum(np.linalg.norm(movement, axis=1), 1e-9))[:, None]

    body = load_mesh(config['reference'])
    skin = tree(([v.co.copy() for v in body.data.vertices], triangles(body)))
    rest_before = crossings(source[render_to_source], faces, skin, count_self=True)
    for _ in range(10):
        hits = crossings((source + movement)[render_to_source], faces, skin)
        if not hits:
            break
        movement[np.unique(mapped_faces[hits])] *= .5
    rest_after = crossings((source + movement)[render_to_source], faces, skin, count_self=True)

    def geometry(points, hits, self_hits, body_surface):
        _, signed = contact_samples(face_indices[hits], points, body_surface)
        depth = max(0., -signed.min()) if signed.size else 0.
        return {'faces': len(hits), 'self_pairs': self_hits, 'sample_depth_max_mm': round(1000 * depth, 3)}

    frames = {}
    for tag, seconds, points, matrix, skin, fit in poses:
        moved = predicted_points(points, matrix, movement, render_to_source)
        frames[tag] = {'seconds': seconds, 'fit': fit,
                       'before': geometry(points, *initial[tag], skin),
                       'predicted': geometry(moved, *crossings(moved, faces, skin, count_self=True), skin)}
    report = {'frames': frames, 'source_vertices': len(source), 'render_vertices': len(bind),
              'max_resize_mm': round(1000 * np.linalg.norm(np.asarray(bind) - source[render_to_source], axis=1).max(), 3),
              'max_source_shift_mm': round(1000 * np.linalg.norm(movement, axis=1).max(), 3),
              'rest_before': [len(rest_before[0]), rest_before[1]], 'rest_after': [len(rest_after[0]), rest_after[1]],
              'seconds': round(time.perf_counter() - started, 3)}
    report_path.write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    if rest_after[0] or rest_after[1] > rest_before[1]:
        raise RuntimeError('El ajuste añade defectos en reposo. Consulta el informe.')

    for vertex, delta in zip(obj.data.vertices, movement, strict=True):
        vertex.co += Vector(delta)
    obj.data.update()
    bpy.ops.object.select_all(action='DESELECT')
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.export_scene.fbx(filepath=str(output), use_selection=True, object_types={'MESH'},
                             mesh_smooth_type='FACE', add_leaf_bones=False)
