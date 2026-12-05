"""Derive a conservative MetaHuman Body Hidden Face Map from aligned surface pairs.

Each sample is a body and garment FBX in metres, or a pair of NPC02 probe OBJs
with the body UV0 sidecar from that capture. The PNG is a candidate for the
supplied poses and LODs. A sample with geometric contacts blocks publication.
"""
import argparse
from collections import Counter
import hashlib
import json
import math
from pathlib import Path
import struct
import sys
import time
import zlib

import bpy
from mathutils import Vector, kdtree
import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from ajustar_talla import load_mesh
from medir_pose import mesh, self_contact_pairs, tree


def load_sample(root, sample):
    body, garment = (root / sample[key] for key in ('body', 'garment'))
    if body.suffix.lower() == garment.suffix.lower() == '.obj':
        points, faces = mesh(body)
        values = [tuple(map(float, line.split())) for line in (root / sample['body_uv']).read_text().splitlines()]
        if len(values) != len(points) or any(len(uv) != 2 for uv in values):
            raise ValueError(f'{body.name}: UV0 no corresponde a los vértices exportados.')
        return (points, faces), [tuple(values[i] for i in face) for face in faces], mesh(garment), None
    if body.suffix.lower() != '.fbx' or garment.suffix.lower() != '.fbx':
        raise ValueError('Cada muestra requiere dos FBX o dos OBJ del mismo espacio.')
    obj = load_mesh(body, object_name=sample.get('body_object'))
    data = obj.data
    if not data.uv_layers:
        raise ValueError(f'{body.name}: falta UV0.')
    data.calc_loop_triangles()
    uv = data.uv_layers[0].uv
    faces = [tuple(t.vertices) for t in data.loop_triangles]
    corners = [tuple(tuple(uv[i].vector) for i in t.loops) for t in data.loop_triangles]
    full_faces = None
    if 'body_uv_tile' in sample:
        # A combined Full Body export may pack the head in its own tile.
        # The selected tile must be the one used by the assembled body UV0.
        u0, v0 = sample['body_uv_tile']
        if type(u0) is not int or type(v0) is not int:
            raise ValueError('body_uv_tile requiere dos índices enteros.')
        full_faces = faces
        if any(not all(math.isfinite(value) for point in coords for value in point) for coords in corners):
            raise ValueError(f'{body.name}: UV0 contiene valores no finitos.')
        for coords in corners:
            if any(math.floor(min(uv[axis] for uv in coords) + 1e-6) !=
                   math.floor(max(uv[axis] for uv in coords) - 1e-6)
                   and max(uv[axis] for uv in coords) - min(uv[axis] for uv in coords) > 2e-6
                   for axis in (0, 1)):
                raise ValueError(f'{body.name}: un triángulo UV0 cruza el límite de un tile.')
        mapped = [tuple((u-u0, v-v0) for u, v in coords) for coords in corners]
        indices = [i for i, coords in enumerate(mapped)
                   if all(-1e-6 <= u <= 1 + 1e-6 and -1e-6 <= v <= 1 + 1e-6 for u, v in coords)]
        faces, corners = ([values[i] for i in indices] for values in (faces, mapped))
    body_surface = ([v.co.copy() for v in data.vertices], faces)
    data = load_mesh(garment, object_name=sample.get('garment_object')).data
    data.calc_loop_triangles()
    garment_surface = ([v.co.copy() for v in data.vertices], [tuple(t.vertices) for t in data.loop_triangles])
    return body_surface, corners, garment_surface, full_faces


def opening_samples(points, faces, step):
    # Render vertices can be split at material or UV seams. Count incidence
    # at coincident positions, while preserving the original triangles.
    keys = [tuple(round(float(v), 6) for v in point) for point in points]
    edges = Counter(tuple(sorted((keys[i], keys[j]))) for a, b, c in faces for i, j in ((a, b), (b, c), (c, a)))
    samples = []
    for (a, b), count in edges.items():
        if count == 2:
            continue
        start, end = Vector(a), Vector(b)
        steps = max(1, math.ceil((end-start).length / step))
        samples.extend(start.lerp(end, i / steps) for i in range(steps + 1))
    if not samples:
        return None
    kd = kdtree.KDTree(len(samples))
    for index, point in enumerate(samples):
        kd.insert(point, index)
    kd.balance()
    return kd


def triangle_is_covered(a, b, c, surface, openings, gap, margin, spacing):
    normal = (b-a).cross(c-a)
    if normal.length_squared < 1e-18:
        return False
    normal.normalize()
    subdivisions = max(2, math.ceil(max((b-a).length, (c-b).length, (a-c).length) / spacing))
    if subdivisions > 64:
        return False
    for i in range(subdivisions + 1):
        for j in range(subdivisions + 1 - i):
            point = a + (b-a) * (i / subdivisions) + (c-a) * (j / subdivisions)
            hit, hit_normal, _, distance = surface.ray_cast(point, normal, gap)
            if hit is None or distance < .001 or hit_normal.dot(normal) < .45:
                return False
            if openings is not None and openings.find(hit)[2] <= margin + spacing / 2:
                return False
    return True


def pixels(uv, size):
    if any(len(point) != 2 or not all(-1e-6 <= v <= 1 + 1e-6 for v in point) for point in uv):
        raise ValueError('UV0 corporal inválido o fuera del atlas 0–1.')
    points = np.clip(np.asarray(uv) * size, 0, size)
    # Pixel cells (including conservative contact on a shared edge) against
    # the three triangle side axes and the two pixel-grid axes.
    lo = np.maximum(0, np.ceil(points.min(axis=0)).astype(int) - 1)
    hi = np.minimum(size - 1, np.floor(points.max(axis=0)).astype(int))
    y, x = np.ogrid[lo[1]:hi[1]+1, lo[0]:hi[0]+1]
    overlap = np.ones((hi[1] - lo[1] + 1, hi[0] - lo[0] + 1), dtype=bool)
    for a, b in zip(points, np.roll(points, -1, axis=0)):
        axis = np.array((b[1] - a[1], a[0] - b[0]))
        projection = points @ axis
        center = (x + .5) * axis[0] + (y + .5) * axis[1]
        radius = .5 * np.abs(axis).sum()
        overlap &= (center + radius >= projection.min() - 1e-8) & (center - radius <= projection.max() + 1e-8)
    return (slice(lo[1], hi[1]+1), slice(lo[0], hi[0]+1)), overlap


def sample_mask(body, uv, garment, size, gap, margin, spacing, full_faces=None):
    cloth_surface = tree(garment)
    body_surface = tree((body[0], full_faces)) if full_faces is not None else tree(body)
    contacts = len({a for a, _ in cloth_surface.overlap(body_surface)})
    self_contacts = len(self_contact_pairs(*garment, cloth_surface))
    row = {'garment_contact_faces': contacts, 'self_contact_pairs': self_contacts, 'covered_body_triangles': 0}
    if contacts or self_contacts:
        return None, row
    openings = opening_samples(*garment, spacing)
    hide = np.zeros((size, size), dtype=bool)
    keep = np.zeros_like(hide)
    for face, coords in zip(body[1], uv, strict=True):
        region, raster = pixels(coords, size)
        safe = triangle_is_covered(*(body[0][i] for i in face), cloth_surface, openings, gap, margin, spacing)
        row['covered_body_triangles'] += safe
        (hide if safe else keep)[region] |= raster
    return hide & ~keep, row


def write_png(path, hidden):
    size = len(hidden)
    # White keeps geometry. Black is a candidate for native triangle culling.
    scanlines = b''.join(b'\0' + row.tobytes() for row in np.where(hidden[::-1], 0, 255).astype(np.uint8))
    def chunk(kind, data):
        return struct.pack('!I', len(data)) + kind + data + struct.pack('!I', zlib.crc32(kind + data))
    path.write_bytes(b'\x89PNG\r\n\x1a\n'
                     + chunk(b'IHDR', struct.pack('!2I5B', size, size, 8, 0, 0, 0, 0))
                     + chunk(b'IDAT', zlib.compress(scanlines))
                     + chunk(b'IEND', b''))


def generate(manifest, output):
    start = time.perf_counter()
    config = json.loads(manifest.read_text(encoding='utf-8-sig'))
    size = config.get('resolution', 1024)
    gap = config.get('max_gap_mm', 35) / 1000
    margin = config.get('opening_margin_mm', 15) / 1000
    spacing = config.get('sample_spacing_mm', 4) / 1000
    samples = config['samples']
    if (type(size) is not int or size not in (256, 512, 1024, 2048) or not samples
            or not .001 < gap <= .10 or not .005 <= margin <= .10 or not .001 <= spacing <= margin / 2):
        raise ValueError('Resolución, muestras o márgenes inválidos.')
    combined = np.ones((size, size), dtype=bool)
    rows = []
    uv_sets = []
    for sample in samples:
        bpy.ops.wm.read_factory_settings(use_empty=True)
        body, uv, cloth, full_faces = load_sample(manifest.parent, sample)
        for points, faces in (body, cloth):
            if (not faces or any(len(face) != 3 or min(face) < 0 or max(face) >= len(points) for face in faces)
                    or any(not all(map(math.isfinite, point)) for point in points)):
                raise ValueError('Malla vacía o con datos inválidos.')
        allowed, row = sample_mask(body, uv, cloth, size, gap, margin, spacing, full_faces)
        garment_path = manifest.parent / sample['garment']
        rows.append({'sample': sample.get('name', garment_path.name),
                     'garment': garment_path.name,
                     'garment_sha256': hashlib.sha256(garment_path.read_bytes()).hexdigest(),
                     'source': garment_path.suffix.lower().lstrip('.'), **row})
        combined &= allowed if allowed is not None else False
        uv_sets.append(uv)
    padded = np.pad(combined, 1)
    for y in range(3):
        for x in range(3):
            combined &= padded[y:y+size, x:x+size]
    hidden_count = int(combined.sum())
    for row, uv in zip(rows, uv_sets, strict=True):
        full = 0
        if hidden_count:
            for coords in uv:
                region, raster = pixels(coords, size)
                full += bool(raster.any() and combined[region][raster].all())
        row['fully_black_triangles'] = full
    report = {
        'candidate': hidden_count > 0 and all(row['fully_black_triangles'] for row in rows),
        'resolution': size, 'hidden_pixels': hidden_count, 'max_gap_mm': gap * 1000,
        'opening_margin_mm': margin * 1000, 'sample_spacing_mm': spacing * 1000, 'samples': rows,
        'seconds': round(time.perf_counter() - start, 3),
    }
    if report['candidate']:
        write_png(output, combined)
        report['png_sha256'] = hashlib.sha256(output.read_bytes()).hexdigest()
    output.with_suffix('.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    return report


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('manifest', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args(sys.argv[sys.argv.index('--')+1:])
    if args.output.suffix.lower() != '.png' or args.output.exists() or args.output.with_suffix('.json').exists():
        parser.error('Usa un PNG de salida nuevo y sin informe previo.')
    generate(args.manifest, args.output)
