"""Tests of the flood-driven architectural distinction, including negative cases."""
import unittest
from xml.etree import ElementTree
from shapely.affinity import translate
from shapely.geometry import Point, Polygon
from unittest.mock import patch
import build

class CollectorTests(unittest.TestCase):
    def test_contract(self):
        result=build.check()
        self.assertTrue(result['new_high_route_flood_reachable'])
        self.assertFalse(result['old_flood_reachable'])

    def test_full_route_clearance(self):
        self.assertTrue(build.traversable(build.old_normal(),build.ENTRY_POINT,build.OLD_COLLECTOR))
        self.assertFalse(build.traversable(build.old_flood(),build.ENTRY_POINT,build.OLD_COLLECTOR))
        self.assertTrue(build.traversable(build.high_flood(),build.ENTRY_POINT,build.HIGH_COLLECTOR))
        self.assertFalse(build.traversable(build.high_flood(),build.ENTRY_POINT,build.HIGH_COLLECTOR,radius=9))

    def test_high_flood_free_footprint(self):
        self.assertLess(build.HIGH_WALK.intersection(build.FLOOD).area,1e-7)
        self.assertLess(build.high_flood().intersection(build.FLOOD).area,1e-7)
        self.assertGreater(build.OLD_WALK.intersection(build.FLOOD).area,100)

    def test_shelf_cannot_float_unconnected(self):
        self.assertFalse(build.traversable(build.high_flood(walk=Polygon()),build.ENTRY_POINT,build.HIGH_COLLECTOR))

    def test_short_high_route_is_rejected(self):
        broken=build.HIGH_WALK.difference(Point(229,216).buffer(13))
        self.assertFalse(build.traversable(build.high_flood(walk=broken),build.ENTRY_POINT,build.HIGH_COLLECTOR))

    def test_moved_stream_does_not_match_water(self):
        wrong=translate(build.STREAM,xoff=35)
        self.assertGreater(wrong.difference(build.WATER).length,1)

    def test_uphill_stations_detected(self):
        stations=list(build.STATIONS)
        x,y,z=stations[2];stations[2]=(x,y,stations[1][2]+0.1)
        with patch.object(build,'STATIONS',stations):
            with self.assertRaisesRegex(AssertionError,'Unphysical water grade'):
                build.check()

    def test_flood_relative_levels(self):
        self.assertLess(build.STATIONS[0][2],build.LOW_LIP_Z_M)
        self.assertGreater(build.FLOOD_STATIONS[0][2],build.LOW_LIP_Z_M)
        self.assertGreater(build.SHELF_Z_M,build.FLOOD_STATIONS[0][2]+0.5)
        with patch.object(build,'SHELF_Z_M',19.3):
            with self.assertRaisesRegex(AssertionError,'High collector below flood'):
                build.check()

    def test_artifacts_are_deterministic_editable_vectors(self):
        for stage in (1,2,3):
            a=build.svg(stage)
            self.assertEqual(a,build.svg(stage))
            self.assertEqual(ElementTree.fromstring(a).tag,'{http://www.w3.org/2000/svg}svg')
            self.assertNotIn('<image',a)

if __name__=='__main__':unittest.main()
