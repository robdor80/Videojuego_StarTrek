"""Bounded local geometry preparation for the Blender garment fitting stage."""
from collections import Counter
import math

import bmesh
from mathutils.geometry import intersect_line_line


def triangle_quality(a, b, c):
    squared = (b-a).length_squared + (c-b).length_squared + (a-c).length_squared
    return 2 * math.sqrt(3) * (b-a).cross(c-a).length / squared if squared else 0.0


def face_quality(face):
    return triangle_quality(*(vertex.co for vertex in face.verts))


def center_mm(face):
    return [round(1000 * value, 2) for value in face.calc_center_median()]


def diagnose(mesh, min_quality, long_edge):
    mesh.faces.index_update()
    positions = {v: tuple(round(float(c), 6) for c in v.co) for v in mesh.verts}
    by_triangle = Counter(tuple(sorted(positions[v] for v in face.verts)) for face in mesh.faces)
    issues = {
        'degenerate_faces': sum(face.calc_area() < 1e-10 for face in mesh.faces),
        'duplicate_faces': sum(count - 1 for count in by_triangle.values()),
        'nonmanifold_edges': sum(len(edge.link_faces) > 2 for edge in mesh.edges),
        'inconsistent_winding_edges': sum(edge.is_manifold and not edge.is_contiguous for edge in mesh.edges),
        'irregular_boundary_vertices': sum(
            sum(edge.is_boundary for edge in vertex.link_edges) not in (0, 2)
            for vertex in mesh.verts
        ),
        'nonmanifold_interior_vertices': sum(
            bool(vertex.link_faces) and not vertex.is_boundary and not vertex.is_manifold
            for vertex in mesh.verts
        ),
        'wire_edges': sum(edge.is_wire for edge in mesh.edges),
        'loose_vertices': sum(not vertex.link_edges for vertex in mesh.verts),
    }
    remaining = set(mesh.faces)
    islands = []
    weak = 0
    long = 0
    locations = []
    while remaining:
        seed = remaining.pop()
        pending = [seed]
        size = 0
        while pending:
            face = pending.pop()
            size += 1
            q = face_quality(face)
            length = max(edge.calc_length() for edge in face.edges)
            weak += q < min_quality
            long += length > long_edge
            if q < min_quality or length > long_edge:
                locations.append((q, -length, face.index, center_mm(face)))
            for edge in face.edges:
                for neighbor in edge.link_faces:
                    if neighbor in remaining:
                        remaining.remove(neighbor)
                        pending.append(neighbor)
        islands.append(size)
    return {
        **issues,
        'faces': len(mesh.faces),
        'low_quality_faces': weak,
        'long_edge_faces': long,
        'island_face_counts': sorted(islands, reverse=True)[:12],
        'islands': len(islands),
        'boundary_edges': sum(edge.is_boundary for edge in mesh.edges),
        'risk_samples': [
            {'face': index, 'center_mm': center, 'quality': round(q, 4), 'longest_edge_mm': round(-1000 * neg, 2)}
            for q, neg, index, center in sorted(locations)[:16]
        ],
    }


def improve_diagonal(mesh, edge, layers, min_quality):
    if not edge.is_valid or not edge.is_manifold or not edge.is_contiguous or edge.seam or not edge.smooth:
        return False
    first, second = edge.link_faces
    if first.material_index != second.material_index or first.smooth != second.smooth:
        return False
    quality = min(face_quality(first), face_quality(second))
    if quality >= min_quality:
        return False
    a, b = edge.verts
    c = next(v for v in first.verts if v not in edge.verts)
    d = next(v for v in second.verts if v not in edge.verts)
    if c == d or mesh.edges.get((c, d)):
        return False
    # The diagonals must intersect inside the quad. This bounds any surface
    # change and rules out concave and folded pairs.
    intersection = intersect_line_line(a.co, b.co, c.co, d.co)
    if not intersection or (intersection[0] - intersection[1]).length > 1e-6:
        return False
    ab, cd = b.co - a.co, d.co - c.co
    if not ab.length_squared or not cd.length_squared:
        return False
    t = (intersection[0] - a.co).dot(ab) / ab.length_squared
    s = (intersection[1] - c.co).dot(cd) / cd.length_squared
    if not (1e-4 < t < 1 - 1e-4 and 1e-4 < s < 1 - 1e-4):
        return False
    improved = min(triangle_quality(a.co, c.co, d.co), triangle_quality(b.co, c.co, d.co))
    if improved <= quality + .03:
        return False
    corners = {}
    for layer in layers:
        values = {}
        for face in (first, second):
            for loop in face.loops:
                uv = loop[layer].uv.copy()
                if loop.vert in values and (uv - values[loop.vert]).length > 1e-7:
                    return False
                values[loop.vert] = uv
        if (values[a].lerp(values[b], t) - values[c].lerp(values[d], s)).length > 1e-6:
            return False
        corners[layer] = values
    material, smooth = first.material_index, first.smooth
    diagonal = bmesh.utils.edge_rotate(edge, True)
    if diagonal is None:
        return False
    for face in diagonal.link_faces:
        face.material_index, face.smooth = material, smooth
        for loop in face.loops:
            for layer in layers:
                loop[layer].uv = corners[layer][loop.vert]
    return tuple(diagonal.link_faces)


def prepare(mesh, options, allow_diagonals):
    quality = options.get('min_triangle_quality', .20)
    length = options.get('long_edge_mm', 60) / 1000
    budget = options.get('max_edited_fraction', .02)
    max_faces = options.get('max_triangles', 100000)
    if (not 0 < quality < 1 or not 0 < length < math.inf or not 0 <= budget <= .10
            or type(max_faces) is not int or max_faces < 1):
        raise ValueError('Umbrales de preparación geométrica inválidos.')
    report = {'before': diagnose(mesh, quality, length)}
    before = report['before']
    fatal = ('degenerate_faces', 'duplicate_faces', 'nonmanifold_edges',
             'inconsistent_winding_edges', 'irregular_boundary_vertices', 'nonmanifold_interior_vertices')
    reasons = [name for name in fatal if before[name]]
    if not 0 < before['faces'] <= max_faces:
        reasons.append('triangle_budget')
    wire, loose = before['wire_edges'], before['loose_vertices']
    max_edits = int(len(mesh.faces) * budget)
    if wire + loose > max_edits:
        reasons.append('loose_geometry_budget')
    layers = tuple(mesh.loops.layers.uv.values())
    if not layers or any(not all(map(math.isfinite, loop[layer].uv))
                         for face in mesh.faces for loop in face.loops for layer in layers):
        reasons.append('missing_or_invalid_uv')
    report.update(reasons=reasons, removed_wires=0, removed_loose_vertices=0, rotated_diagonals=0,
                  diagonal_editable=allow_diagonals)
    if not reasons:
        detached = [edge for edge in mesh.edges if edge.is_wire]
        bmesh.ops.delete(mesh, geom=detached, context='EDGES')
        isolated = [v for v in mesh.verts if not v.link_edges]
        bmesh.ops.delete(mesh, geom=isolated, context='VERTS')
        report.update(removed_wires=wire, removed_loose_vertices=loose)
        if allow_diagonals:
            used_faces = set()
            for edge in list(mesh.edges):
                if report['rotated_diagonals'] * 2 + wire + loose + 2 > max_edits:
                    break
                if edge.is_valid and not used_faces.intersection(edge.link_faces):
                    faces = improve_diagonal(mesh, edge, layers, quality)
                    if faces:
                        report['rotated_diagonals'] += 1
                        used_faces.update(faces)
            mesh.normal_update()
    report['after'] = diagnose(mesh, quality, length) if not reasons else before
    return report
