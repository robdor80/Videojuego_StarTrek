"""Small synthetic fixtures for F03, no Blender or external dependencies."""
import copy
import math
import unittest
from analizar_prenda import analyze


def tube(name, rings, sides=32, offset=0, slit=False):
    p = [(offset+r*math.cos(2*math.pi*i/sides), r*math.sin(2*math.pi*i/sides), z)
         for z, r in rings for i in range(sides)]
    f = []
    for j in range(len(rings)-1):
        for i in range(sides-int(slit)):
            a, b = j*sides+i, j*sides+(i+1)%sides
            c, d = a+sides, b+sides
            f.extend([(a,b,d),(a,d,c)])
    return {'name': name, 'vertices': p, 'triangles': f, 'polygon_count': len(f),
            'triangle_materials': [0]*len(f)}


def run(*objects, **kwargs):
    return analyze({'objects': list(objects)}, up_axis='Z', metres_per_unit=1, **kwargs)


def voxel_shell(cells, opening):
    p, index, f = [], {}, []
    for cell in sorted(cells):
        for axis in range(3):
            for sign in (-1,1):
                neighbor = list(cell)
                neighbor[axis] += sign
                if tuple(neighbor) in cells or opening(cell, axis, sign):
                    continue
                ring = []
                for u,v in ((0,0),(1,0),(1,1),(0,1)):
                    q = list(cell)
                    q[axis] += int(sign == 1)
                    q[(axis+1)%3] += u
                    q[(axis+2)%3] += v
                    q = tuple(q)
                    if q not in index:
                        index[q] = len(p)
                        p.append(q)
                    ring.append(index[q])
                if sign == -1:
                    ring.reverse()
                a,b,c,d = ring
                f.extend([(a,b,c),(a,c,d)])
    return {'name':'generic','vertices':p,'triangles':f}


class F03(unittest.TestCase):
    def test_tapered_skirt_and_preservation(self):
        obj = tube('unnamed', [(0,.45),(.6,.15)])
        original = copy.deepcopy(obj)
        report = run(obj, category='skirt')
        c = report['measured']['objects'][0]['components'][0]
        self.assertEqual(len(c['boundary_contours']), 2)
        self.assertTrue(all(b['closed'] for b in c['boundary_contours']))
        self.assertGreater(c['sections'][0]['contours'][0]['length'], c['sections'][-1]['contours'][0]['length'])
        self.assertEqual({r['role'] for r in report['inferred']['opening_candidates']}, {'waist_opening_candidate','hem_candidate'})
        self.assertEqual(obj, original)
        self.assertIn('original_ease', report['unknown'])

    def test_open_jacket(self):
        c = run(tube('x', [(0,.3),(.5,.3)], slit=True), category='jacket')['measured']['objects'][0]['components'][0]
        self.assertFalse(c['closed_by_edges'])
        self.assertTrue(all(not s['contours'][0]['closed'] for s in c['sections']))

    def test_top_and_detached_component(self):
        obj = tube('top', [(0,.2),(.4,.25)])
        extra = tube('decoration', [(0,.02),(.03,.02)], offset=.2)
        r = run(obj, extra, category='top')
        self.assertEqual(len(r['measured']['objects']), 2)
        self.assertEqual(r['measured']['objects'][0]['components'][0]['material_faces'], {0:64})

    def test_two_independent_legs_not_connected(self):
        a, b = tube('a', [(0,.1),(.8,.1)], offset=-.15), tube('b', [(0,.1),(.8,.1)], offset=.15)
        n = len(a['vertices'])
        a['vertices'] += b['vertices']
        a['triangles'] += [tuple(i+n for i in t) for t in b['triangles']]
        a['triangle_materials'] += b['triangle_materials']
        self.assertEqual(len(run(a)['measured']['objects'][0]['components']), 2)

    def test_connected_trousers(self):
        cells = {(x,y,z) for x in range(3) for y in range(2) for z in range(3)
                 if x != 1 or z == 2}
        obj = voxel_shell(cells, lambda c,a,d: a == 2 and ((d == -1 and c[2] == 0) or (d == 1 and c[2] == 2)))
        r = run(obj, category='trousers')
        self.assertEqual(len(r['measured']['objects'][0]['components']), 1)
        roles = [x['role'] for x in r['inferred']['opening_candidates']]
        self.assertEqual(roles.count('leg_opening_candidate'), 2)
        self.assertEqual(roles.count('waist_opening_candidate'), 1)
        bracket = r['inferred']['section_patterns'][0]['transition_bracket']
        self.assertLess(bracket[0], 2)
        self.assertGreater(bracket[1], 2)

    def test_upper_garment_with_sleeves(self):
        cells = {(x,y,z) for x in range(3,6) for y in range(2) for z in range(4)}
        cells |= {(x,y,3) for x in range(9) for y in range(2)}
        obj = voxel_shell(cells, lambda c,a,d: (a == 0 and ((c[0] == 0 and d == -1) or (c[0] == 8 and d == 1)))
                          or (a == 2 and ((c[2] == 0 and d == -1) or (c[2] == 3 and d == 1 and 3 <= c[0] <= 5))))
        r = run(obj, category='top', lateral_axis='X')
        roles = [x['role'] for x in r['inferred']['opening_candidates']]
        self.assertEqual(roles.count('sleeve_or_arm_opening_candidate'), 2)
        self.assertEqual(roles.count('neck_opening_candidate'), 1)
        self.assertEqual(roles.count('hem_candidate'), 1)

    def test_unknown_scale_and_orientation(self):
        r = analyze({'objects':[tube('x', [(0,1),(2,1)])]})
        self.assertEqual(r['measured']['units'], 'imported_units')
        self.assertIn('pose', r['unknown'])
        self.assertFalse(r['inferred']['opening_candidates'])

    def test_defects_reported_without_repair(self):
        obj = tube('x', [(0,.2),(1,.2)])
        obj['triangles'] += [obj['triangles'][0], (0,0,1)]
        obj['triangle_materials'] += [0,0]
        r = run(obj)['measured']['objects'][0]['incidences']
        self.assertGreaterEqual(r['coincident_triangles'], 1)
        self.assertGreaterEqual(r['degenerate_triangles'], 1)
        self.assertGreaterEqual(r['nonmanifold_edges'], 1)

    def test_section_perimeter_and_scale(self):
        obj = tube('x', [(0,100),(200,100)], sides=32)
        r = analyze({'objects':[obj]}, up_axis='Z', metres_per_unit=.01)
        c = r['measured']['objects'][0]['components'][0]
        self.assertAlmostEqual(c['bounds']['extent'][2], 2)
        self.assertAlmostEqual(c['sections'][0]['contours'][0]['length'], 64*math.sin(math.pi/32), places=5)

    def test_invalid_mesh(self):
        obj = tube('x', [(0,.2),(1,.2)])
        obj['triangles'][0] = (0,1,9999)
        with self.assertRaises(ValueError):
            run(obj)


if __name__ == '__main__':
    unittest.main()
