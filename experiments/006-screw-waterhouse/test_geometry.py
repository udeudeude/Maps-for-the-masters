"""Regression tests for spatially derived and vertically plausible water lifting."""
import json
import math
import unittest
from xml.etree import ElementTree
from pathlib import Path
from shapely.geometry import Point, LineString, Polygon
from shapely.affinity import translate
import build

class WaterhouseTests(unittest.TestCase):
    def test_model_baseline(self):
        d=build.model()
        self.assertGreaterEqual(d['inclination_deg'],26)
        self.assertLessEqual(d['inclination_deg'],40)
        self.assertLessEqual(d['axis_length_m'],7)
        self.assertGreaterEqual(d['outlet_flood_freeboard_m'],.5)
        self.assertAlmostEqual(d['normal_intake_submergence_m'],.15)
        self.assertFalse(d['flood_pump_performance_verified'])
        self.assertFalse(d['rock_support_verified'])

    def test_accessible_dry_worksite(self):
        d=build.model()
        landing=Point(*d['landing_xy_units'])
        dry=build.base.high_flood()
        self.assertTrue(build.base.traversable(dry,build.base.ENTRY_POINT,(landing.x,landing.y)))
        self.assertGreaterEqual(landing.distance(dry.boundary),3.73)
        self.assertLess(dry.intersection(build.base.FLOOD).area,1e-7)

    def test_intake_is_in_real_source(self):
        d=build.model()
        intake=Point(*d['intake_xy_units'])
        self.assertTrue(build.base.POOL.contains(intake))
        self.assertLess(d['intake_z_m'],d['normal_source_z_m'])
        self.assertGreater(d['flood_source_z_m'],d['intake_z_m'])

    def test_machine_not_a_walkway(self):
        d=build.model()
        axis=LineString([d['landing_xy_units'],d['intake_xy_units']])
        self.assertTrue(build.base.CAVE.covers(axis))
        self.assertGreater(axis.difference(build.base.high_flood()).length,8)

    def test_physical_scale_and_angle(self):
        d=build.model()
        a=Point(*d['landing_xy_units']);b=Point(*d['intake_xy_units'])
        horizontal=a.distance(b)*build.base.UNIT_METRES
        self.assertAlmostEqual(horizontal,d['horizontal_run_m'],places=3)
        self.assertAlmostEqual(math.hypot(horizontal,d['vertical_lift_m']),d['axis_length_m'],places=3)
        self.assertAlmostEqual(math.degrees(math.atan2(d['vertical_lift_m'],horizontal)),d['inclination_deg'],places=2)

    def test_missing_route_rejected(self):
        with self.assertRaisesRegex(ValueError,'No entrance-connected'):
            build.model(floor=Polygon())

    def test_disconnected_worksite_rejected(self):
        cut=build.base.high_flood().difference(Point(229,216).buffer(14))
        with self.assertRaisesRegex(ValueError,'No entrance-connected|inaccessible'):
            build.model(floor=cut)

    def test_high_unsubmerged_intake_rejected(self):
        with self.assertRaisesRegex(ValueError,'not submerged'):
            build.model(inlet_z=18.1)

    def test_steep_pump_rejected(self):
        with self.assertRaisesRegex(ValueError,'angle'):
            build.model(outlet_z=22.2)

    def test_flooded_outlet_rejected(self):
        with self.assertRaisesRegex(ValueError,'freeboard'):
            build.model(flood_z=20.0)

    def test_intake_follows_pool_not_fixed_mark(self):
        original=build.model()
        shifted=build.model(pool=translate(build.base.POOL,xoff=1.5))
        self.assertNotEqual(original['intake_xy_units'],shifted['intake_xy_units'])

    def test_source_is_deterministic_true_vectors(self):
        data=build.model()
        for stage in (1,2,3):
            svg=build.svg(stage,data)
            root=ElementTree.fromstring(svg)
            self.assertEqual(root.tag,'{http://www.w3.org/2000/svg}svg')
            self.assertNotIn('<image',svg)
            self.assertEqual(svg,build.svg(stage,data))
            self.assertEqual('data-layer="vertical-section"' in svg,stage==3)

    def test_report_is_roundtrip_machine_readable(self):
        build.build()
        data=json.loads((Path(build.HERE)/'geometry.json').read_text())
        self.assertEqual(data['model'],build.model())

if __name__=='__main__':unittest.main()
