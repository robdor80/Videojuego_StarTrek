"""Build regional dress fitting candidates from a control FBX and Full Body reference."""
import argparse
import json
from pathlib import Path
import sys
import time

import bmesh
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

sys.path.insert(0, str(Path(__file__).parent))
from ajustar_talla import load_mesh, self_contacts, smoothstep, triangles
from medir_pose import distribution


def mask(value, low, high, width):
    return smoothstep((value - low) / width) * smoothstep((high - value) / width)


def contacts(points, faces, body, share):
    cloth = BVHTree.FromPolygons(points, faces, all_triangles=True)
    skin = {a for a, _ in cloth.overlap(body)}
    crossed = {index for a, b in cloth.overlap(cloth)
               if a < b and not share[a] & share[b] for index in (a, b)}
    return skin, crossed


def fit(garment, reference, output, strength):
    start = time.perf_counter()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    obj = load_mesh(garment)
    joints = {}
    body_obj = load_mesh(reference, joints)
    body = BVHTree.FromPolygons([v.co for v in body_obj.data.vertices], triangles(body_obj), all_triangles=True)
    source = [v.co.copy() for v in obj.data.vertices]
    faces = triangles(obj)
    share = [{tuple(round(float(c), 6) for c in source[i]) for i in tri} for tri in faces]
    skin0, self0 = contacts(source, faces, body, share)
    pelvis = joints['pelvis'][2]
    chest = joints['spine_05'][2]
    neck = joints['neck_01'][2]
    shoulder = abs(joints['upperarm_r'][0] - joints['upperarm_l'][0]) / 2
    adj = [[] for _ in source]
    for edge in obj.data.edges:
        a, b = edge.vertices
        adj[a].append(b)
        adj[b].append(a)
    shifts = []
    zones = {'manga': [], 'torso': [], 'falda': [], 'bajo_busto': []}
    for i, point in enumerate(source):
        x, y, z = point
        sleeve = smoothstep((abs(x) - shoulder * .87) / .055) * mask(z, chest - .14, neck + .01, .045)
        torso = mask(z, pelvis - .035, neck - .025, .06) * (1 - smoothstep((abs(x) - shoulder * .73) / .06))
        skirt = smoothstep((pelvis + .015 - z) / .09)
        bust = (mask(z, chest - .14, chest + .025, .045)
                * (1 - smoothstep((abs(x) - shoulder * .43) / .09))
                * smoothstep((-y - .045) / .035))
        weights = {'manga': sleeve, 'torso': torso, 'falda': skirt, 'bajo_busto': bust}
        for label, weight in weights.items():
            if weight >= .5:
                zones[label].append(i)
        nearest, normal, _, distance = body.find_nearest(point)
        toward = nearest - point
        shift = Vector()
        outside = -toward.dot(normal)
        if outside > 0 and distance > .004:
            if skirt > .05:
                # At the skirt hem, a nearest leg must not pull the seam sideways.
                radial = Vector((x, y, 0))
                radial.normalize()
                shift -= radial * skirt * min(.020, max(0, distance - .023) * .28)
            elif torso or sleeve:
                shift += toward.normalized() * min(.022, distance - .004) * max(torso, sleeve)
        if bust and adj[i]:
            mean = sum((source[j] for j in adj[i]), Vector()) / len(adj[i])
            local = (mean - point) * bust * .40
            # Redistribute along the chest surface and lightly relax its normal.
            normal_move = normal * local.dot(normal)
            local -= normal_move * .80
            if local.length > .012:
                local.length = .012
            shift += local
        shifts.append(shift * strength)

    points = source
    accepted_scale = 0.0
    shares = [list(tri) for tri in faces]
    factors = [1.0] * len(source)
    for _ in range(10):
        attempt = [point + shift * factor for point, shift, factor in zip(source, shifts, factors)]
        skin, crossed = contacts(attempt, faces, body, share)
        bad = (skin - skin0) | (crossed - self0)
        if not bad:
            points = attempt
            accepted_scale = sum(factors) / len(factors)
            break
        for index in {j for face in bad for j in shares[face]}:
            factors[index] *= .45
    if not accepted_scale:
        raise RuntimeError('No se encontró un entalle que conservara los contactos del control.')
    skin, crossed = contacts(points, faces, body, share)
    for vertex, point in zip(obj.data.vertices, points):
        vertex.co = point
    obj.data.update()
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    bpy.ops.object.select_all(action='DESELECT')
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.export_scene.fbx(filepath=str(output), use_selection=True, object_types={'MESH'},
                             mesh_smooth_type='FACE', add_leaf_bones=False)
    report = {
        'input': Path(garment).name, 'reference': Path(reference).name, 'strength': strength,
        'vertices': len(points), 'triangles': len(faces), 'uv_corners': len(obj.data.loops),
        'materials': [slot.name for slot in obj.material_slots],
        'body_faces_before': len(skin0), 'body_faces_after': len(skin),
        'self_contact_faces_before': len(self0), 'self_contact_faces_after': len(crossed),
        'self_contact_pairs_after': self_contacts(bm), 'mean_guard_scale': round(accepted_scale, 5),
        'regions': {label: {
            'displacement': distribution([(points[i] - source[i]).length for i in indexes]),
            'gap_before': distribution([body.find_nearest(source[i])[3] for i in indexes]),
            'gap_after': distribution([body.find_nearest(points[i])[3] for i in indexes]),
        } for label, indexes in zones.items()},
        'seconds': round(time.perf_counter() - start, 3),
    }
    bm.free()
    output.with_suffix('.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('garment', type=Path)
    parser.add_argument('reference', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--strength', type=float, required=True)
    args = parser.parse_args(sys.argv[sys.argv.index('--') + 1:])
    if not 0 < args.strength <= 1 or args.output.exists() or args.output.with_suffix('.json').exists():
        parser.error('Usa un grado mayor que cero y hasta uno, y archivos de salida nuevos.')
    fit(args.garment, args.reference, args.output, args.strength)
