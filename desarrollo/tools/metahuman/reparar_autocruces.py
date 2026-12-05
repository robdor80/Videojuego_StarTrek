"""Remove a small number of localized self crossings without adding skin crossings."""
import argparse
import json
from pathlib import Path
import sys

import bmesh
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

sys.path.insert(0,str(Path(__file__).parent))
from ajustar_talla import load_mesh, overlap, triangles


def pairs(mesh):
    surface = BVHTree.FromBMesh(mesh)
    corners = [set(face.verts) for face in mesh.faces]
    return {(a,b) for a,b in surface.overlap(surface) if a < b and not corners[a] & corners[b]}


def repair(source, reference, output):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    obj = load_mesh(source)
    body_obj = load_mesh(reference)
    body = BVHTree.FromPolygons([v.co.copy() for v in body_obj.data.vertices], triangles(body_obj), all_triangles=True)
    mesh = bmesh.new()
    mesh.from_mesh(obj.data)
    mesh.faces.ensure_lookup_table()
    mesh.faces.index_update()
    mesh.normal_update()
    initial = {vertex: vertex.co.copy() for vertex in mesh.verts}
    before_body = overlap(mesh, body)
    before_self = pairs(mesh)
    if before_body or len(before_self) > 16:
        raise ValueError('Esta reparación final requiere cero cruces con piel y un defecto localizado.')
    current = before_self
    for _ in range(len(before_self)):
        if not current:
            break
        best = None
        for index in sorted({i for pair in current for i in pair}):
            face = mesh.faces[index]
            patch = set(face.verts)
            ring = {edge.other_vert(v) for v in patch for edge in v.link_edges} - patch
            affected = {v: v.co.copy() for v in patch | ring}
            nearest_normals = [body.find_nearest(v.co)[1] for v in patch]
            skin_normal = sum(nearest_normals, Vector()).normalized()
            directions = (face.normal.normalized(), skin_normal)
            for direction in directions:
                for distance in (.001,.002,.003,.0045,.006,.008,.012,.017,.024):
                    for sign in (-1,1):
                        for v, pos in affected.items():
                            v.co = pos + direction * (distance * sign * (1 if v in patch else .22))
                        changed = pairs(mesh)
                        if len(changed) < len(current) and not overlap(mesh, body):
                            score = (len(changed), distance)
                            if best is None or score < best[0]:
                                best = score, {v:v.co.copy() for v in affected}, changed
                    if best and best[0][0] == 0:
                        break
                for v, pos in affected.items():
                    v.co = pos
                if best and best[0][0] == 0:
                    break
            if best and best[0][0] == 0:
                break
        if best is None:
            break
        for v, pos in best[1].items():
            v.co = pos
        current = best[2]
        mesh.normal_update()
    report = {
        'intersections_after':len(overlap(mesh, body)), 'self_contacts_before':len(before_self),
        'self_contacts_after':len(pairs(mesh)), 'nonmanifold_edges':sum(len(e.link_faces)>2 for e in mesh.edges),
        'degenerate_faces':sum(f.calc_area()<1e-10 for f in mesh.faces),
        'max_delta_mm':round(1000*max((v.co-p).length for v,p in initial.items()),3),
    }
    output.with_suffix('.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    if any(report[k] for k in ('intersections_after','self_contacts_after','nonmanifold_edges','degenerate_faces')):
        raise RuntimeError(f'La reparación localizada conserva defectos. Consulta {output.with_suffix(".json")}.')
    mesh.to_mesh(obj.data)
    mesh.free()
    bpy.ops.object.select_all(action='DESELECT')
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.export_scene.fbx(filepath=str(output),use_selection=True,object_types={'MESH'},
                             mesh_smooth_type='FACE',add_leaf_bones=False)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source',type=Path)
    parser.add_argument('reference',type=Path)
    parser.add_argument('output',type=Path)
    args = parser.parse_args(sys.argv[sys.argv.index('--')+1:])
    if args.output.exists() or args.output.with_suffix('.json').exists():
        parser.error('Usa archivos nuevos de salida.')
    repair(args.source,args.reference,args.output)
