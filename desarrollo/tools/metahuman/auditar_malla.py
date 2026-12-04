"""Audit one garment object in Blender without saving the source."""
import argparse
from collections import Counter
import json
import math
from pathlib import Path
import sys

import bmesh
import bpy
from mathutils import Matrix, Vector, kdtree
from mathutils.bvhtree import BVHTree


def audit(obj, body, offset_m=(0, 0, 0), weld_m=0):
    unit_scale = bpy.context.scene.unit_settings.scale_length
    world_to_m = Matrix.Scale(unit_scale, 4)
    mesh = bmesh.new()
    mesh.from_mesh(obj.data)
    mesh.transform(Matrix.Translation(Vector(offset_m)) @ world_to_m @ obj.matrix_world)
    if weld_m:
        bmesh.ops.remove_doubles(mesh, verts=list(mesh.verts), dist=weld_m)
    mesh.verts.ensure_lookup_table()
    mesh.verts.index_update()
    points = [v.co.copy() for v in mesh.verts]
    tree = kdtree.KDTree(len(points))
    for index, point in enumerate(points):
        tree.insert(point, index)
    tree.balance()
    pairs = sum(index < other for index, point in enumerate(points)
                for _, other, _ in tree.find_range(point, 0.00001))

    boundary = {v: set() for edge in mesh.edges if edge.is_boundary for v in edge.verts}
    for edge in mesh.edges:
        if edge.is_boundary:
            first, second = edge.verts
            boundary[first].add(second)
            boundary[second].add(first)
    components = []
    remaining = set(boundary)
    while remaining:
        group = set()
        pending = [remaining.pop()]
        while pending:
            vertex = pending.pop()
            group.add(vertex)
            adjacent = boundary[vertex] & remaining
            remaining.difference_update(adjacent)
            pending.extend(adjacent)
        components.append({
            'vertices': len(group),
            'bounds_m': bounds([v.co for v in group]),
            'valences': dict(Counter(len(boundary[v]) for v in group)),
        })
    mesh.normal_update()
    results = {
        'units': {'system': bpy.context.scene.unit_settings.system,
                  'scale': bpy.context.scene.unit_settings.scale_length},
        'vertices': len(mesh.verts), 'faces': len(mesh.faces),
        'bounds_m': bounds(points), 'world_matrix': [list(row) for row in obj.matrix_world],
        'near_duplicate_pairs_10um': pairs,
        'boundary_edges': sum(edge.is_boundary for edge in mesh.edges),
        'boundary_components': sorted(components, key=lambda group: (group['bounds_m'][0], group['vertices'])),
        'loose_vertices': sum(not v.link_edges for v in mesh.verts),
        'wire_edges': sum(edge.is_wire for edge in mesh.edges),
        'edges_with_more_than_two_faces': sum(len(edge.link_faces) > 2 for edge in mesh.edges),
        'inconsistent_winding_edges': sum(edge.is_manifold and not edge.is_contiguous for edge in mesh.edges),
        'degenerate_faces': sum(face.calc_area() < 1e-10 for face in mesh.faces),
        'uv_layers': {
            layer.name: {
                'nonfinite_corners': sum(not all(map(math.isfinite, corner.vector)) for corner in layer.uv),
                'faces_with_zero_uv_area': sum(
                    uv_area([layer.uv[index].vector for index in face.loop_indices]) < 1e-12
                    for face in obj.data.polygons
                ),
            }
            for layer in obj.data.uv_layers
        },
        'source_material_faces': dict(Counter(
            obj.material_slots[face.material_index].name
            for face in obj.data.polygons if face.material_index < len(obj.material_slots)
        )),
        'materials': {slot.name: sorted(node.image.name for node in slot.material.node_tree.nodes
                                        if node.type == 'TEX_IMAGE' and node.image)
                      for slot in obj.material_slots if slot.material and slot.material.node_tree},
    }
    if body:
        body_mesh = bmesh.new()
        body_mesh.from_mesh(body.data)
        body_mesh.transform(world_to_m @ body.matrix_world)
        cloth_bvh = BVHTree.FromBMesh(mesh)
        body_bvh = BVHTree.FromBMesh(body_mesh)
        results['intersection_faces_rest'] = len({a for a, _ in cloth_bvh.overlap(body_bvh)})
        results['reference_body_bounds_m'] = bounds([v.co for v in body_mesh.verts])
        body_mesh.free()
    mesh.free()
    return results


def uv_area(points):
    return abs(sum(a.x * b.y - a.y * b.x for a, b in zip(points, points[1:] + points[:1]))) / 2


def bounds(points):
    return [[round(fn(p[i] for p in points), 6) for i in range(3)] for fn in (min, max)]


def classify(report, category):
    if category in {"calzado", "multicapa", "proteccion_rigida"}:
        return "tratamiento_especializado"
    failures = ("loose_vertices", "wire_edges", "edges_with_more_than_two_faces",
                "inconsistent_winding_edges", "degenerate_faces")
    if any(report.get(k, 0) for k in failures) or not report["uv_layers"]:
        return "revision_manual"
    if any(uv["nonfinite_corners"] for uv in report["uv_layers"].values()):
        return "revision_manual"
    if "intersection_faces_rest" not in report:
        return "pendiente_de_alinear_cuerpo"
    if report["intersection_faces_rest"] > 0:
        return "candidata_a_correccion_local"
    if report["near_duplicate_pairs_10um"] > 0:
        return "revision_de_costuras"
    return "convertible_en_pose_de_referencia"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--object', required=True)
    parser.add_argument('--body')
    source_files = parser.add_mutually_exclusive_group()
    source_files.add_argument('--garment-blend', type=Path)
    source_files.add_argument('--garment-file', type=Path)
    parser.add_argument('--category', default='textil')
    parser.add_argument('--offset-m', nargs=3, type=float, default=(0, 0, 0))
    parser.add_argument('--weld-m', type=float, default=0)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args(sys.argv[sys.argv.index('--') + 1:])
    if args.weld_m < 0:
        parser.error('Weld tolerance must be nonnegative.')
    if args.garment_blend:
        with bpy.data.libraries.load(str(args.garment_blend)) as (source, imported):
            if args.object not in source.objects:
                parser.error('Garment object does not exist in the source file.')
            imported.objects = [args.object]
        obj = imported.objects[0]
        bpy.context.collection.objects.link(obj)
        bpy.context.view_layer.update()
    elif args.garment_file:
        path = args.garment_file
        existing = set(bpy.data.objects)
        if path.suffix.casefold() == '.fbx':
            bpy.ops.import_scene.fbx(filepath=str(path), use_anim=False)
        elif path.suffix.casefold() in {'.gltf', '.glb'}:
            bpy.ops.import_scene.gltf(filepath=str(path))
        else:
            parser.error('La auditoría directa admite FBX, GLTF y GLB.')
        imported = [o for o in bpy.data.objects if o not in existing and o.type == 'MESH']
        matching = [o for o in imported if o.name == args.object]
        if len(matching) == 1:
            obj = matching[0]
        elif args.object == '*' and len(imported) == 1:
            obj = imported[0]
        else:
            parser.error('Selecciona una malla importada: ' + ', '.join(o.name for o in imported))
    else:
        obj = bpy.context.scene.objects.get(args.object)
    body = bpy.context.scene.objects.get(args.body) if args.body else None
    if not obj or obj.type != 'MESH' or (args.body and (not body or body.type != 'MESH')):
        parser.error('The requested garment and reference body must be mesh objects in the scene.')
    report = audit(obj, body, args.offset_m, args.weld_m)
    report['source'] = (args.garment_blend or args.garment_file or Path(bpy.data.filepath)).name
    report['category'] = args.category
    report['classification'] = classify(report, args.category)
    report['body_object'] = args.body
    report['offset_m'] = list(args.offset_m)
    report['weld_m'] = args.weld_m
    report['blender'] = bpy.app.version_string
    args.output.write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
