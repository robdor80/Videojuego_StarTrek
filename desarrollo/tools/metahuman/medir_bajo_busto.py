"""Measure underbust shape on the source FBX and the Unreal rest/skinned mesh."""
import argparse
import json
from pathlib import Path
import statistics
import sys
import bpy
from mathutils import Vector

sys.path.insert(0,str(Path(__file__).parent))
from medir_pose import mesh, tree
from ajustar_talla import load_mesh, triangles


def patch(surface, z_start, z_stop, lateral):
    grid = []
    step = .004
    for iz in range(1 + round((z_stop - z_start) / step)):
        ray = [surface.ray_cast(Vector((ix * step, -1.0, z_start + iz * step)), Vector((0,1,0)))
               for ix in range(-round(lateral / step), round(lateral / step) + 1)]
        grid.append([hit[0].y if hit[0] is not None else None for hit in ray])
    rows = len(grid)
    cols = len(grid[0])
    bend = []
    for z in range(1, rows - 1):
        for x in range(1, cols - 1):
            values = [grid[z][x],grid[z][x-1],grid[z][x+1],grid[z-1][x],grid[z+1][x]]
            if any(val is None for val in values):
                continue
            center, left, right, bottom, top = values
            bend.append(max(abs(left - 2*center + right),abs(bottom - 2*center + top))*1000)
    if not bend:
        raise ValueError('La cuadrícula solicitada no cubre una superficie frontal.')
    bend.sort()
    return {'samples': len(bend), 'median_mm':round(statistics.median(bend),4),
            'p90_mm':round(bend[len(bend)*9//10],4), 'max_mm':round(bend[-1],4)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source',type=Path)
    parser.add_argument('bind',type=Path)
    parser.add_argument('skin',type=Path)
    parser.add_argument('--z',nargs=2,type=float,default=(1.16,1.30))
    args = parser.parse_args(sys.argv[sys.argv.index('--')+1:])
    bpy.ops.wm.read_factory_settings(use_empty=True)
    obj = load_mesh(args.source)
    source = ([v.co for v in obj.data.vertices],triangles(obj))
    result = {label:patch(tree(snapshot),*args.z,.096) for label,snapshot in
              [('source',source),('bind',mesh(args.bind)),('skin',mesh(args.skin))]}
    print('NPC02_BAJO_BUSTO '+json.dumps(result))


if __name__ == '__main__':
    main()
