"""F03: read-only geometry analysis, standard-library Python. Coordinates are imported world units."""
from collections import Counter, defaultdict
import hashlib
import json
import math


def bounds(points):
    lo = [min(p[i] for p in points) for i in range(3)]
    hi = [max(p[i] for p in points) for i in range(3)]
    return {'min': lo, 'max': hi, 'extent': [b-a for a, b in zip(lo, hi)]}


def groups(edges, nodes=()):
    adj = defaultdict(set)
    for n in nodes:
        adj[n]
    for a, b in edges:
        adj[a].add(b)
        adj[b].add(a)
    remaining = set(adj)
    result = []
    for seed in sorted(adj):
        if seed not in remaining:
            continue
        todo = [seed]
        remaining.remove(seed)
        group = []
        while todo:
            n = todo.pop()
            group.append(n)
            neighbors = adj[n] & remaining
            remaining.difference_update(neighbors)
            todo.extend(neighbors)
        result.append(sorted(group))
    return result


def edges_of(face):
    return [tuple(sorted((a, b))) for a, b in zip(face, face[1:] + face[:1])]


def contours(segments):
    # Distinct geometric segments, with multiplicity reported rather than silently discarded.
    counts = Counter(tuple(sorted((a, b))) for a, b in segments if a != b)
    adj = Counter(n for edge in counts for n in edge)
    result = []
    membership = {n: i for i, g in enumerate(groups(counts)) for n in g}
    buckets = defaultdict(list)
    for edge in counts:
        buckets[membership[edge[0]]].append(edge)
    for i in sorted(buckets):
        edges = buckets[i]
        pts = sorted({n for e in edges for n in e})
        result.append({'bounds': bounds(pts), 'length': sum(math.dist(*e) for e in edges),
                       'closed': all(adj[p] == 2 for p in pts),
                       'branch_nodes': sum(adj[p] > 2 for p in pts),
                       'duplicate_segments': sum(counts[e]-1 for e in edges)})
    return result


def section(points, faces, axis, level, epsilon):
    segments = []
    coplanar = 0
    def key(p):
        return tuple(round(x / epsilon) * epsilon for x in p)
    for f in faces:
        tri = [points[i] for i in f]
        d = [p[axis] - level for p in tri]
        if all(abs(x) <= epsilon for x in d):
            coplanar += 1
            continue
        hits = set()
        for i, j in ((0, 1), (1, 2), (2, 0)):
            if abs(d[i]) <= epsilon:
                hits.add(key(tri[i]))
            elif d[i] * d[j] < 0 and abs(d[j]) > epsilon:
                t = d[i] / (d[i] - d[j])
                hits.add(key([a+t*(b-a) for a, b in zip(tri[i], tri[j])]))
        if len(hits) == 2:
            segments.append(tuple(sorted(hits)))
    return {'level': level, 'contours': contours(segments), 'coplanar_triangles': coplanar,
            'snap_grid': epsilon}


def analyze_object(obj, axis, scale, samples):
    p = [tuple(float(x) * scale for x in v) for v in obj['vertices']]
    f = [tuple(t) for t in obj['triangles']]
    if not p or not f or any(len(v) != 3 or not all(map(math.isfinite, v)) for v in p):
        raise ValueError('Empty or nonfinite mesh: ' + obj['name'])
    if any(len(t) != 3 or any(type(i) is not int or not 0 <= i < len(p) for i in t) for t in f):
        raise ValueError('Invalid triangle indices: ' + obj['name'])
    box = bounds(p)
    eps = max(max(box['extent']) * 1e-8, 1e-12)
    # Edge-connected face islands; no welding, even at coincident positions.
    owners = defaultdict(list)
    directions = Counter()
    for i, t in enumerate(f):
        for a, b in zip(t, t[1:] + t[:1]):
            owners[tuple(sorted((a, b)))].append(i)
            directions[a, b] += 1
    links = [(ids[0], j) for ids in owners.values() for j in ids[1:]]
    islands = groups(links, range(len(f)))
    mats = obj.get('triangle_materials')
    if mats is not None and len(mats) != len(f):
        raise ValueError('Material/triangle count mismatch')
    components = []
    for ids in islands:
        faces = [f[i] for i in ids]
        verts = sorted({i for t in faces for i in t})
        b = bounds([p[i] for i in verts])
        boundary = [e for t in faces for e in edges_of(t) if len(owners[e]) == 1]
        bc = contours([(p[a], p[b]) for a, b in boundary])
        sections = []
        if axis is not None and b['extent'][axis] > eps:
            for k in range(samples):
                level = b['min'][axis] + (k + .5) / samples * b['extent'][axis]
                sections.append(section(p, faces, axis, level, eps))
        components.append({'id': len(components), 'triangles': len(ids), 'vertices': len(verts),
                           'bounds': b, 'boundary_edges': len(boundary), 'boundary_contours': bc,
                           'closed_by_edges': all(len(owners[e]) == 2 for t in faces for e in edges_of(t)),
                           'material_faces': dict(Counter(mats[i] for i in ids)) if mats is not None else None,
                           'sections': sections})
    def area(t):
        a, b, c = [p[i] for i in t]
        u, v = [b[i]-a[i] for i in range(3)], [c[i]-a[i] for i in range(3)]
        return math.hypot(*(u[i]*v[(i+1)%3]-u[(i+1)%3]*v[i] for i in range(3))) / 2
    pos_faces = Counter(tuple(sorted(p[i] for i in t)) for t in f)
    report = {'name': obj['name'], 'bounds': box, 'vertices': len(p), 'triangles': len(f),
              'polygons': obj.get('polygon_count'), 'components': components,
              'surface_area': sum(map(area, f)),
              'incidences': {'degenerate_triangles': sum(area(t) <= eps**2 for t in f),
                             'coincident_triangles': sum(n-1 for n in pos_faces.values()),
                             'coincident_vertices': len(p)-len(set(p)),
                             'loose_vertices': len(p)-len({i for t in f for i in t}),
                             'nonmanifold_edges': sum(len(ids)>2 for ids in owners.values()),
                             'winding_conflicts': sum(len(ids)==2 and (directions[e]==2 or directions[e[::-1]]==2)
                                                      for e, ids in owners.items())},
              'metadata': obj.get('metadata', {})}
    return report


def analyze(snapshot, *, category=None, up_axis=None, metres_per_unit=None, pose=None, regions=None, lateral_axis=None, samples=11):
    if (up_axis not in (None, 'X', 'Y', 'Z') or lateral_axis not in (None, 'X', 'Y', 'Z')
            or (lateral_axis is not None and lateral_axis == up_axis) or not 3 <= samples <= 41):
        raise ValueError('Invalid axis or section count')
    if metres_per_unit is not None and (not math.isfinite(metres_per_unit) or metres_per_unit <= 0):
        raise ValueError('Invalid scale')
    axis = 'XYZ'.index(up_axis) if up_axis else None
    lateral = 'XYZ'.index(lateral_axis) if lateral_axis else None
    scale = metres_per_unit if metres_per_unit is not None else 1.0
    if regions is not None and not isinstance(regions, dict):
        raise ValueError('Regions must be a JSON object')
    if not snapshot.get('objects'):
        raise ValueError('No garment mesh selected')
    objects = [analyze_object(o, axis, scale, samples) for o in snapshot['objects']]
    total = bounds([p for o in objects for p in (o['bounds']['min'], o['bounds']['max'])])
    inferred = []
    profiles = []
    if axis is not None:
        for obj in objects:
            for c in obj['components']:
                # Describe contours only; anatomical meaning remains a candidate.
                lo, hi = c['bounds']['min'][axis], c['bounds']['max'][axis]
                for i, loop in enumerate(c['boundary_contours']):
                    if not loop['closed'] or hi == lo:
                        continue
                    b = loop['bounds']
                    rel = ((b['min'][axis]+b['max'][axis])/2-lo)/(hi-lo)
                    role = 'lower_opening_candidate' if rel < .15 else 'upper_opening_candidate' if rel > .85 else 'opening_candidate'
                    if category in ('top', 'jacket', 'dress', 'jumpsuit') and lateral is not None:
                        width = c['bounds']['extent'][lateral]
                        orthogonal = max(b['extent'][i] for i in range(3) if i != lateral)
                        midpoint = (b['min'][lateral]+b['max'][lateral])/2
                        loc = (midpoint-c['bounds']['min'][lateral])/width if width else .5
                        if orthogonal > 0 and b['extent'][lateral] < .25*orthogonal and (loc < .12 or loc > .88):
                            role = 'sleeve_or_arm_opening_candidate'
                        elif rel > .75 and .25 < loc < .75 and width and b['extent'][lateral] < .6*width:
                            role = 'neck_opening_candidate'
                    if category in ('skirt', 'trousers') and role == 'upper_opening_candidate':
                        role = 'waist_opening_candidate'
                    elif category in ('skirt', 'dress', 'top', 'jacket') and role == 'lower_opening_candidate':
                        role = 'hem_candidate'
                    elif category == 'trousers' and role == 'lower_opening_candidate':
                        role = 'leg_opening_candidate'
                    inferred.append({'object': obj['name'], 'component': c['id'], 'boundary': i,
                                     'role': role, 'relative_height': rel, 'confidence': 'low',
                                     'basis': 'closed boundary position; may be seam or panel edge'})
                counts = [sum(loop['closed'] and not loop['duplicate_segments'] for loop in s['contours'])
                          if not s['coplanar_triangles'] else None for s in c['sections']]
                if counts and counts[0] == 2 and counts[-1] == 1 and 2 in counts[:len(counts)//2]:
                    last_two = max(i for i, n in enumerate(counts) if n == 2)
                    first_one = next(i for i in range(last_two+1, len(counts)) if counts[i] == 1)
                    profiles.append({'object': obj['name'], 'component': c['id'],
                                     'pattern': 'two_lower_to_one_upper_closed_sections',
                                     'possible_category': 'trousers_or_bifurcated_garment',
                                     'basis': counts, 'confidence': 'low',
                                     'transition_bracket': [c['sections'][last_two]['level'], c['sections'][first_one]['level']]})
    return {'schema_version': 'parametric.f03/0.1', 'source': snapshot.get('source', {}),
            'measured': {'units': 'm' if metres_per_unit is not None else 'imported_units',
                         'bounds': total, 'objects': objects},
            'user_provided': {'category': category, 'up_axis': up_axis, 'metres_per_unit': metres_per_unit,
                              'pose': pose, 'lateral_axis': lateral_axis, 'regions': regions or {}},
            'inferred': {'opening_candidates': inferred, 'section_patterns': profiles},
            'unknown': ['original_body', 'original_ease', 'designer_intent', 'rigidity', 'layer_semantics',
                        'anatomical_landmarks_not_confirmed', 'import_losses_not_compared'] +
                       [k for k, v in [('category', category), ('up_axis', up_axis), ('pose', pose),
                                       ('physical_scale', metres_per_unit), ('lateral_axis', lateral_axis)] if v is None],
            'limitations': ['Raw edge connectivity; coincident vertices are not welded.',
                            'Sections are snapped triangle-plane segments, not body circumferences.',
                            'Open surfaces, overlaps and coincident faces are not automatic rejection.',
                            'Anatomical candidates use component-relative geometry, not verified anatomy; accessories may produce false candidates.'],
            'snapshot_sha256': hashlib.sha256(json.dumps(snapshot, sort_keys=True, allow_nan=False).encode()).hexdigest()}
