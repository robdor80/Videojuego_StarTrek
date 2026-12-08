"""F03 Blender bridge. Start a separate background process; never save the scene."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import sys

import bpy
from mathutils.bvhtree import BVHTree

sys.path.insert(0, str(Path(__file__).parent))
from analizar_prenda import analyze


def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def images(tree, visited=None):
    visited = set() if visited is None else visited
    if not tree or tree.as_pointer() in visited:
        return []
    visited.add(tree.as_pointer())
    result = []
    for node in tree.nodes:
        image = getattr(node, 'image', None)
        if image:
            path = bpy.path.abspath(image.filepath, library=image.library)
            result.append({'name': image.name, 'reference': image.filepath,
                           'packed': bool(image.packed_file), 'source': image.source,
                           'file_exists': Path(path).is_file() if image.source == 'FILE' and path else None,
                           'colorspace': image.colorspace_settings.name})
        if node.type == 'GROUP':
            result.extend(images(node.node_tree, visited))
    return result


def snapshot_object(obj, contacts=False):
    mesh = obj.data
    mesh.calc_loop_triangles()
    p = [tuple(obj.matrix_world @ v.co) for v in mesh.vertices]
    f = [tuple(t.vertices) for t in mesh.loop_triangles]
    slots = [{'name': s.name, 'material': s.material.name if s.material else None,
              'images': images(s.material.node_tree) if s.material else []} for s in obj.material_slots]
    uvs = []
    for layer in mesh.uv_layers:
        uv = [tuple(c.vector) for c in layer.uv]
        finite = [q for q in uv if all(map(math.isfinite, q))]
        zeros = 0
        for poly in mesh.polygons:
            ring = [uv[i] for i in poly.loop_indices]
            if all(math.isfinite(x) for q in ring for x in q):
                zeros += abs(sum(a[0]*b[1]-a[1]*b[0] for a, b in zip(ring, ring[1:]+ring[:1]))) < 1e-12
        uvs.append({'name': layer.name, 'corners': len(uv), 'nonfinite': len(uv)-len(finite),
                    'zero_area_polygons': zeros,
                    'bounds': [[fn(q[i] for q in finite) for i in range(2)] for fn in (min, max)] if finite else None})
    rig = obj.find_armature()
    meta = {'world_matrix': [list(row) for row in obj.matrix_world], 'slots': slots, 'uv_layers': uvs,
            'marked_seams': [list(e.vertices) for e in mesh.edges if e.use_seam],
            'wire_edges': sum(e.is_loose for e in mesh.edges),
            'modifiers_not_evaluated': [m.type for m in obj.modifiers],
            'vertex_groups': [g.name for g in obj.vertex_groups],
            'armature': {'name': rig.name, 'pose_position': rig.data.pose_position,
                         'rest_bones': [{'name': b.name, 'head_world': list(rig.matrix_world @ b.head_local),
                                         'tail_world': list(rig.matrix_world @ b.tail_local)} for b in rig.data.bones]} if rig else None}
    if contacts and f:
        tree = BVHTree.FromPolygons(p, f, all_triangles=True)
        positions = [{p[i] for i in t} for t in f]
        meta['self_contact_pairs'] = sum(a < b and not positions[a] & positions[b] for a, b in tree.overlap(tree))
        meta['contact_warning'] = 'Contacts include intentional folds and layers; not a defect verdict.'
    return {'name': obj.name, 'vertices': p, 'triangles': f, 'polygon_count': len(mesh.polygons),
            'triangle_materials': [t.material_index for t in mesh.loop_triangles], 'metadata': meta}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--object', action='append', required=True, help='Exact mesh name, repeatable; * selects all meshes explicitly')
    parser.add_argument('--category', choices=['top', 'jacket', 'trousers', 'skirt', 'dress', 'jumpsuit', 'other'])
    parser.add_argument('--up-axis', choices=['X', 'Y', 'Z'])
    parser.add_argument('--lateral-axis', choices=['X', 'Y', 'Z'])
    parser.add_argument('--metres-per-unit', type=float)
    parser.add_argument('--pose')
    parser.add_argument('--regions', type=Path, help='Optional JSON with human observations')
    parser.add_argument('--contacts', action='store_true')
    args = parser.parse_args(sys.argv[sys.argv.index('--')+1:])
    source = args.source.resolve()
    output = args.output.resolve()
    if output.suffix.lower() != '.json' or output == source or output.exists():
        parser.error('Output must be a new JSON file')
    before = digest(source)
    suffix = source.suffix.lower()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    if suffix == '.blend':
        bpy.ops.wm.open_mainfile(filepath=str(source), load_ui=False, use_scripts=False)
    elif suffix == '.fbx':
        bpy.ops.import_scene.fbx(filepath=str(source), use_anim=False)
    elif suffix in ('.glb', '.gltf'):
        bpy.ops.import_scene.gltf(filepath=str(source))
    else:
        parser.error('Supported inputs: BLEND, FBX, GLB, GLTF')
    bpy.context.view_layer.update()
    meshes = {o.name: o for o in bpy.context.scene.objects if o.type == 'MESH'}
    if args.object == ['*']:
        selected = sorted(meshes)
    elif '*' in args.object or not set(args.object) <= set(meshes):
        parser.error('Choose exact mesh names: ' + ', '.join(sorted(meshes)))
    else:
        selected = sorted(set(args.object))
    units = bpy.context.scene.unit_settings
    snap = {'source': {'name': source.name, 'format': suffix[1:], 'sha256': before,
                       'blender': bpy.app.version_string, 'scene_units': units.system,
                       'scene_scale_length': units.scale_length, 'selected': selected,
                       'other_meshes': sorted(set(meshes)-set(selected)),
                       'geometry_stage': 'original mesh data in imported world frame, no evaluated modifiers'},
            'objects': [snapshot_object(meshes[name], args.contacts) for name in selected]}
    regions = json.loads(args.regions.read_text(encoding='utf-8')) if args.regions else None
    report = analyze(snap, category=args.category, up_axis=args.up_axis, metres_per_unit=args.metres_per_unit,
                     pose=args.pose, regions=regions, lateral_axis=args.lateral_axis)
    report['source']['sha256_after'] = digest(source)
    if report['source']['sha256_after'] != before:
        raise RuntimeError('Source file changed during analysis')
    with output.open('x', encoding='utf-8') as stream:
        json.dump(report, stream, indent=2, allow_nan=False)
        stream.write('\n')


if __name__ == '__main__':
    main()
