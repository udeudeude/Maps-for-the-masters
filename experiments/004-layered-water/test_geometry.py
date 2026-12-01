"""Exact wet-floor, crossing, and vector-output regression tests."""
import hashlib
import unittest
from unittest.mock import patch
from xml.etree import ElementTree
from shapely.affinity import translate
from shapely.geometry import Polygon
import build

class LayeredHydrologyContract(unittest.TestCase):
    def test_all_stages_and_one_documented_loop(self):
        results = [build.check(stage) for stage in build.STAGES]
        self.assertEqual(results[-1]['independent_cycles'], 1)
        self.assertEqual(results[-1]['portal_count'], 11)

    def test_water_is_subtracted_from_each_floor(self):
        self.assertGreater(build.ROOMS['spring_cave'].intersection(build.WATER).area, 500)
        floors, deck = build.surfaces()
        for name, surface in floors.items():
            with self.subTest(room=name):
                self.assertLess(surface.intersection(build.WATER).area, 1e-7)
        self.assertGreater(deck.intersection(build.WATER).area, 300)

    def test_bridge_joins_dry_banks_and_water_continues_underneath(self):
        floors, deck = build.surfaces()
        self.assertGreater(floors['spring_cave'].intersection(deck).buffer(-1.5).area, 0)
        self.assertGreater(floors['east_approach'].intersection(deck).buffer(-1.5).area, 0)
        self.assertGreater(build.STREAM.intersection(deck).length, 15)
        self.assertLess(build.STREAM.difference(build.WATER).length, 1e-7)
        self.assertGreater(build.WATER.intersection(deck).area, 250)

    def test_bridge_removed_is_not_a_dry_crossing(self):
        with self.assertRaisesRegex(AssertionError, 'explicit bridge deck'):
            build.check(bridge=False)
        floors, _ = build.surfaces(bridge=False)
        self.assertFalse(floors['spring_cave'].intersects(floors['east_approach']))

    def test_drifted_water_trace_is_rejected(self):
        shifted = translate(build.STREAM, xoff=40)
        with self.assertRaisesRegex(AssertionError, 'Drawn stream leaves water polygon'):
            build.check(stream=shifted)

    def test_insufficient_deck_elevation_is_rejected(self):
        with self.assertRaisesRegex(AssertionError, 'Unsafe water clearance'):
            build.check(deck_z=18.3)

    def test_uphill_flow_is_rejected(self):
        altered = list(build.STATIONS)
        x,y,z=altered[2];altered[2]=(x,y,altered[1][2]+0.1)
        with patch.object(build,'STATIONS',altered):
            with self.assertRaisesRegex(AssertionError, 'Non-downhill'):
                build.check()

    def test_narrow_old_entrance_still_rejected(self):
        too_short=Polygon([(102,280),(194,280),(194,304),(102,304)])
        with patch.dict(build.ROOMS,{'old_approach':too_short}):
            with self.assertRaisesRegex(AssertionError, 'Blocked or narrow portal'):
                build.check()

    def test_unlisted_bridge_shortcut_rejected(self):
        too_long=Polygon([(315,294),(445,294),(445,312),(315,312)])
        with patch.object(build,'BRIDGE',too_long):
            with self.assertRaisesRegex(AssertionError, 'Unlisted dry shortcut'):
                build.check()

    def test_vector_svg_parse_and_deterministic_outputs(self):
        for stage in build.STAGES:
            xml=build.svg(stage)
            root=ElementTree.fromstring(xml)
            self.assertEqual(root.tag,'{http://www.w3.org/2000/svg}svg')
            self.assertNotIn('<image',xml)
            self.assertEqual(hashlib.sha256(xml.encode()).digest(),hashlib.sha256(build.svg(stage).encode()).digest())

if __name__=='__main__':
    unittest.main()
