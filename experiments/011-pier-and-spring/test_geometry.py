"""Independent and adversarial geometry and SVG checks for experiment 011."""
import unittest
from xml.etree import ElementTree as ET
from shapely import affinity
from shapely.geometry import box
from build import (checks,geometry,svg,generate,report,BRIDGE,PIER,CUT,BASIN,SERVICE,
                   DRY_LINE,BRANCH,SEEP,SECTION_X,roof_z,floor_z,shelf_z,bench_z,flood_z)

class StudyTests(unittest.TestCase):
    def test_original(self):self.assertEqual([],checks())
    def test_two_approaches_and_collector_reachable(self):
        g=geometry()
        self.assertEqual('Polygon',g['dry'].geom_type)
        self.assertLess(DRY_LINE.difference(g['dry']).length,.03)
        self.assertLess(BRANCH.difference(g['dry']).length,.03)
    def test_cave_is_connected_and_pier_is_solid(self):
        g=geometry()
        self.assertEqual('Polygon',g['cave'].geom_type)
        self.assertLess(g['pier'].intersection(g['cave']).area,1e-6)
    def test_bank_cut_is_substantially_smaller_than_old_one(self):
        self.assertLess(CUT.area,9.0)
        self.assertGreater(geometry()['cut'].difference(geometry()['original']).area,4.5)
    def test_counterfactual_basin_and_worker_loss(self):
        r=report();self.assertGreater(r['basin_counterfactual_loss_m2'],1)
        self.assertGreater(r['service_counterfactual_loss_m2'],1)
    def test_moderate_flood_strands_lower_bench_not_upper_route(self):
        g=geometry()
        self.assertLess(g['dry'].intersection(g['flood_moderate']).difference(g['bridge']).area,1e-6)
        self.assertGreater(r:=g['flood_moderate'].area,40)
    def test_severe_flood_drowns_shelf(self):
        self.assertGreater(flood_z(5,'severe')-shelf_z(5),.10)
    def test_reject_undersized_cut(self):
        err=checks(geometry(cut=box(9.1,3.3,10.1,4.2)))
        self.assertIn('cut does not create a springhouse',err)
    def test_reject_moved_bridge(self):
        err=checks(geometry(bridge=affinity.translate(BRIDGE,xoff=2.0)))
        self.assertIn('bridge no longer crosses the rill',err)
    def test_reject_pier_obstruction(self):
        err=checks(geometry(pier=affinity.translate(PIER,yoff=.9)))
        self.assertIn('route clear width obstructed by pier',err)
    def test_reject_basin_moved_off_source(self):
        err=checks(geometry(basin=affinity.translate(BASIN,xoff=2.0)))
        self.assertIn('source no longer feeds basin',err)
    def test_reject_service_moved_off_portal(self):
        err=checks(geometry(service=affinity.translate(SERVICE,yoff=3.0)))
        self.assertIn('door cannot reach service floor',err)
    def test_sections_are_internally_ordered(self):
        self.assertGreater(roof_z(6.5),floor_z(6.5)+2)
        self.assertGreater(roof_z(2.8),floor_z(2.8)+2)
        self.assertGreater(shelf_z(SECTION_X),bench_z(SECTION_X)+1)
    def test_distinct_svg_stages(self):
        a,b,c=[svg(i) for i in (1,2,3)]
        for s in (a,b,c):
            self.assertEqual(ET.fromstring(s).tag,'{http://www.w3.org/2000/svg}svg')
            self.assertNotIn('<image',s)
        self.assertNotIn('SECTION A',a)
        self.assertIn('SECTION A',b)
        self.assertIn('occupied flood envelope',c)
        self.assertNotEqual(a,b);self.assertNotEqual(b,c)
    def test_reproducible_build(self):
        a=svg(3);r=generate()
        self.assertEqual(a,svg(3))
        self.assertEqual([],r['errors'])
        self.assertFalse(r['accepted_map'])

if __name__=='__main__':unittest.main()
