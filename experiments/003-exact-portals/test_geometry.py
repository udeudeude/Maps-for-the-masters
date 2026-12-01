"""Regression tests for exact-region portal validation.

Run: python -m unittest -v test_geometry.py
Requires shapely >= 2.
"""
import unittest
from unittest.mock import patch
from xml.etree import ElementTree
from shapely.geometry import Polygon
import build


class GeometryContract(unittest.TestCase):
    def test_baseline_has_one_documented_loop(self):
        self.assertEqual(build.test(), 1)

    def test_narrow_old_approach_is_rejected(self):
        former = Polygon([(102, 280), (194, 280), (194, 304), (102, 304)])
        with patch.dict(build.rooms, {'old_approach': former}):
            with self.assertRaisesRegex(AssertionError, 'Portal narrower'):
                build.test()

    def test_unlisted_bridge_shortcut_is_rejected(self):
        former = Polygon([(335, 261), (445, 261), (445, 279), (335, 279)])
        with patch.dict(build.rooms, {'bridge': former}):
            with self.assertRaisesRegex(AssertionError, 'Undocumented adjacency'):
                build.test()

    def test_water_is_not_registered_as_a_floor_region(self):
        for names in build.stages.values():
            self.assertNotIn('drain', names)
        self.assertGreater(build.rooms['spring_cave'].intersection(build.rooms['drain']).area, 0)

    def test_all_stage_svg_files_parse(self):
        for stage in build.stages:
            with self.subTest(stage=stage):
                root = ElementTree.fromstring(build.svg(stage))
                self.assertEqual(root.tag, '{http://www.w3.org/2000/svg}svg')
                self.assertIn('viewBox', root.attrib)


if __name__ == '__main__':
    unittest.main()
