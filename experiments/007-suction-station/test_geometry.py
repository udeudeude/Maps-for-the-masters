"""Failure-oriented checks for experiment 007."""
import json
import math
import unittest
from pathlib import Path
from xml.etree import ElementTree
from shapely.geometry import Point, Polygon
from shapely.affinity import translate
import build

class SuctionStation(unittest.TestCase):
    def test_pump_lift_in_both_water_stages(self):
        d=build.evaluate()
        self.assertAlmostEqual(d['normal_suction_lift_m'],2.65)
        self.assertAlmostEqual(d['flood_suction_lift_m'],1.50)
        self.assertLess(d['normal_suction_lift_m'],build.MAX_SUCTION_LIFT_M)
        self.assertGreaterEqual(d['flood_freeboard_m'],.5)

    def test_all_footprints_supported_on_real_dry_shelf(self):
        p=build.placement()
        for k in ['basin_disk','stand_disk','person_disk']:
            self.assertTrue(build.base.SAFE_SHELF.covers(p[k]))
            self.assertLess(p[k].intersection(build.base.FLOOD).area,1e-7)
        self.assertFalse(p['basin_disk'].intersects(p['person_disk']))
        self.assertFalse(p['stand_disk'].intersects(p['person_disk']))
        self.assertFalse(p['basin_disk'].intersects(p['stand_disk']))

    def test_equipment_does_not_cut_off_operator(self):
        p=build.placement()
        self.assertTrue(build.base.traversable(p['remaining'],build.base.ENTRY_POINT,
                          (p['operator'].x,p['operator'].y)))

    def test_suction_pipe_is_in_cave_and_not_walkable(self):
        p=build.placement()
        from shapely.geometry import LineString
        axis=LineString([p['station'],p['intake']])
        self.assertTrue(build.base.CAVE.covers(axis))
        self.assertTrue(build.base.POOL.contains(p['intake']))
        self.assertGreater(axis.difference(build.base.high_flood()).length,8)

    def test_normal_inlet_dry_rejected(self):
        with self.assertRaisesRegex(ValueError,'submergence'):
            build.evaluate(inlet_z=18.0)

    def test_flood_above_discharge_rejected(self):
        with self.assertRaisesRegex(ValueError,'freeboard'):
            build.evaluate(flood_z=20.4)

    def test_excessive_suction_rejected(self):
        with self.assertRaisesRegex(ValueError,'suction lift'):
            build.evaluate(normal_z=13.0,low_z=12.6,inlet_z=12.8)

    def test_missing_safe_floor_rejected(self):
        with self.assertRaisesRegex(ValueError,'Missing real water or dry floor'):
            build.evaluate(floor=Polygon())

    def test_source_displacement_moves_intake(self):
        old=build.evaluate()
        shifted=build.evaluate(pool=translate(build.base.POOL,xoff=1.0))
        self.assertNotEqual(old['intake_xy_units'],shifted['intake_xy_units'])

    def test_low_stage_not_falsely_claimed(self):
        d=build.evaluate()
        self.assertFalse(d['low_stage_usable'])
        self.assertLess(d['low_intake_submergence_m'],0)

    def test_baseline_follows_prior_pump_landing(self):
        d=build.evaluate()
        # Exact predecessor JSON values, independent of drawing annotations.
        self.assertAlmostEqual(d['station_xy_units'][0],297.761,places=3)
        self.assertAlmostEqual(d['station_xy_units'][1],223.782,places=3)
        self.assertAlmostEqual(d['intake_xy_units'][0],303.303,places=3)
        self.assertAlmostEqual(d['intake_xy_units'][1],240.110,places=3)

    def test_vectors_deterministic_and_reproducible(self):
        d=build.evaluate()
        for filled in (False,True):
            s=build.svg(d,filled)
            self.assertEqual(s,build.svg(d,filled))
            self.assertEqual(ElementTree.fromstring(s).tag,'{http://www.w3.org/2000/svg}svg')
            self.assertNotIn('<image',s)
            self.assertEqual('data-layer="vertical-section"' in s,filled)
        report=build.build()
        self.assertEqual(report['model'],json.loads((Path(build.HERE)/'geometry.json').read_text())['model'])

if __name__=='__main__': unittest.main()
