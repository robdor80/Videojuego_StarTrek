"""Prepare the external red jacket shell for a MetaHuman A-pose reference."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
import time

import bmesh
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

sys.path.insert(0, str(Path(__file__).parent))
from ajustar_talla import correct_contacts, load_mesh, overlap, self_contacts, smoothstep, triangles


def place(point, joints):
    x, y, z = point
    arm = smoothstep((abs(x) - .009) / .012)
    shoulder = joints['upperarm_l']
    hand = joints['hand_l']
    cuff_y = -.00075
    cuff_z = .0518
    torso = Vector((x * 19, y * 24 - .014, (z - .043) * 20.5 + joints['pelvis'][2] + .003))
    cuff = Vector((abs(hand[0]) - .026, hand[1] + .013, hand[2] + .033))
    side = -1 if x < 0 else 1
    sleeve = Vector((side * (abs(x) * 16.9 + cuff.x - .02485 * 16.9),
                     (y - cuff_y) * 20 + cuff.y,
                     (z - cuff_z) * 19 + cuff.z))
    shoulder_band = 1 - smoothstep((abs(x) - .009) / .008)
    torso.z -= max(0, torso.z - shoulder[2] - .10) * shoulder_band * .38
    return torso.lerp(sleeve, arm)


def uv_signature(obj):
    signatures = []
    for layer in obj.data.uv_layers:
        digest = hashlib.sha256()
        for polygon in obj.data.polygons:
            for index in polygon.loop_indices:
                u, v = layer.uv[index].vector
                digest.update(f'{u:.7f},{v:.7f};'.encode('ascii'))
        signatures.append(digest.hexdigest())
    return signatures


def prepare(source, reference, output):
    start = time.perf_counter()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(source))
    shell = bpy.data.objects['Jacket_low_LeatherJacket_Mat1_0']
    uv_before = uv_signature(shell)
    matrix = shell.matrix_world.copy()
    materials = {m.name: sorted({n.image.name for n in m.node_tree.nodes if n.type == 'TEX_IMAGE' and n.image})
                 for m in shell.data.materials}
    joints = {}
    body_obj = load_mesh(reference, joints)
    body = BVHTree.FromPolygons([v.co for v in body_obj.data.vertices], triangles(body_obj), all_triangles=True)
    bm = bmesh.new()
    bm.from_mesh(shell.data)
    bm.transform(matrix)
    bmesh.ops.remove_doubles(bm, verts=list(bm.verts), dist=.00001)
    for vertex in bm.verts:
        vertex.co = place(vertex.co, joints)
    before = len(overlap(bm, body))
    self_before = self_contacts(bm)
    normal_fit = {'clearance_mm': 4, 'max_local_mm': 75, 'correction_steps': 32}
    # Correct intersections on the aligned shell before passing it to the size converter.
    result = correct_contacts(bm, body, normal_fit)
    bm.normal_update()
    result.update({
        'alignment_contacts': before, 'self_before': self_before, 'self_after': self_contacts(bm),
        'vertices': len(bm.verts), 'faces': len(bm.faces),
        'boundary_edges': sum(edge.is_boundary for edge in bm.edges),
        'nonmanifold_edges': sum(len(edge.link_faces) > 2 for edge in bm.edges),
        'degenerate_faces': sum(face.calc_area() < 1e-10 for face in bm.faces),
        'materials': materials,
    })
    shell.parent = None
    shell.matrix_world.identity()
    bm.to_mesh(shell.data)
    bm.free()
    result['uv_corner_sequence_preserved'] = uv_before == uv_signature(shell)
    result['seconds'] = round(time.perf_counter() - start, 3)
    output.with_suffix('.json').write_text(json.dumps(result, indent=2), encoding='utf-8')
    bpy.ops.object.select_all(action='DESELECT')
    shell.select_set(True)
    bpy.context.view_layer.objects.active = shell
    bpy.ops.export_scene.fbx(filepath=str(output), use_selection=True, object_types={'MESH'},
                             mesh_smooth_type='FACE', add_leaf_bones=False, path_mode='COPY', embed_textures=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('reference', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args(sys.argv[sys.argv.index('--') + 1:])
    if args.output.exists() or args.output.with_suffix('.json').exists():
        parser.error('Usa archivos de salida nuevos.')
    prepare(args.source, args.reference, args.output)
