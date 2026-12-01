"""Regression gates for candidate comparison, including adversarial mutations."""
import copy
import hashlib
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET
from shapely.geometry import LineString, Point
from build import SITES, CANVAS, check, derived, generate, svg


class GeometryTests(unittest.TestCase):
    def test_all_three_hard_gates(self):
        for name, site in SITES.items():
            with self.subTest(name=name):
                self.assertEqual([], check(site, derived(site)))

    def test_three_distinct_voids(self):
        shapes=[derived(site)['void'] for site in SITES.values()]
        for i in range(3):
            for j in range(i+1,3):
                diff=1-shapes[i].intersection(shapes[j]).area/shapes[i].union(shapes[j]).area
                self.assertGreater(diff, .35)

    def test_stone_hatching_excludes_all_routes(self):
        for site in SITES.values():
            g=derived(site)
            for route in g['paths'].values():
                self.assertLess(g['solid'].intersection(route).area, .001)

    def test_outfall_is_open_and_water_has_head(self):
        for site in SITES.values():
            g=derived(site)
            self.assertTrue(g['water'].intersects(CANVAS.boundary))
            self.assertEqual(60,site['waterline'][-1][0])
            self.assertGreater(site['source_level'],site['outfall_level'])

    def test_gravity_cistern_has_normal_stage_head(self):
        s=SITES['b-fracture-cistern']
        self.assertGreater(s['overflow_levels'][-1],s['surface_levels'][3])
        self.assertGreater(s['source_level'],s['cistern_level'])
        self.assertLess(Point(s['collection']).distance(derived(s)['water']),.001)

    def test_bridge_connects_two_terraces(self):
        s=SITES['c-incised-gorge'];g=derived(s)
        bridge=g['paths'][s['bridge']]
        self.assertGreater(bridge.intersection(g['paths']['north']).area, 1)
        self.assertGreater(bridge.intersection(g['paths']['south']).area, 1)
        self.assertGreater(bridge.intersection(g['water']).area, 1)
        self.assertGreater(s['routes']['bridge'][2],s['flood_level'])
        self.assertLess(s['routes']['collector'][2],s['flood_level'])

    def test_reject_uphill_surface(self):
        s=copy.deepcopy(SITES['a-bedding-terrace'])
        s['surface_levels'][2]=s['surface_levels'][1]+.1
        self.assertIn('surface runs uphill',check(s,derived(s)))

    def test_reject_dry_stream_bed(self):
        s=copy.deepcopy(SITES['a-bedding-terrace'])
        s['bed_levels'][3]=s['surface_levels'][3]+.2
        self.assertIn('stream water below its bed',check(s,derived(s)))

    def test_reject_cistern_backwater(self):
        s=copy.deepcopy(SITES['b-fracture-cistern'])
        s['overflow_levels'][-1]=s['surface_levels'][3]-.1
        self.assertIn('overflow backwater at normal stage',check(s,derived(s)))

    def test_reject_bridge_without_south_abutment(self):
        s=copy.deepcopy(SITES['c-incised-gorge'])
        points,width,z=s['routes']['bridge']
        s['routes']['bridge']=([(20,12),(20,30)],width,z)
        self.assertIn('bridge misses far shelf',check(s,derived(s)))

    def test_reject_disconnected_collector(self):
        s=copy.deepcopy(SITES['a-bedding-terrace'])
        route,width,z=s['routes']['collector']
        s['routes']['collector']=([(37,26),(39,27)],width,z)
        self.assertIn('collector spur misses dry entry route',check(s,derived(s)))

    def test_stone_surface_is_svg_not_raster(self):
        for name,site in SITES.items():
            a=svg(name,site,derived(site));b=svg(name,site,derived(site))
            self.assertEqual(hashlib.sha256(a.encode()).digest(),hashlib.sha256(b.encode()).digest())
            root=ET.fromstring(a)
            self.assertEqual(root.tag,'{http://www.w3.org/2000/svg}svg')
            self.assertNotIn('<image',a)
            self.assertIn('fill-rule="evenodd"',a)

    def test_generation_matches_checked_in_outputs(self):
        generate()
        for name in SITES:
            self.assertEqual((Path(__file__).parent/(name+'.svg')).read_text(),svg(name,SITES[name],derived(SITES[name])))


if __name__=='__main__':unittest.main()
