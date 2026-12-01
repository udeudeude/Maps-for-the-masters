"""Negative and invariant checks for experiment 008. No invented survey."""
import json
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET
import build

class SurveyGates(unittest.TestCase):
    def test_fixed_inlet_fails_low_stage(self):
        d=build.model()
        self.assertEqual(d['low_stage_original_intake_dry_m'],.35)
        self.assertEqual(d['original_first_usable_source_z_m'],17.95)
        self.assertFalse(d['perennial_intake_feasible'] is True)

    def test_requires_more_than_dry_tip_drop(self):
        d=build.model()
        self.assertEqual(d['intake_lowering_needed_m'],.45)
        self.assertEqual(d['proposed_perennial_intake_z_m'],17.4)
        self.assertEqual(d['highest_permitted_pool_bed_z_m'],17.3)

    def test_unknown_bathymetry_is_not_pass(self):
        self.assertIsNone(build.model()['perennial_intake_feasible'])

    def test_shallow_survey_rejects_new_inlet(self):
        self.assertFalse(build.model(pool_bed_z=17.35)['perennial_intake_feasible'])

    def test_hypothetical_deep_survey_conditionally_passes(self):
        self.assertTrue(build.model(pool_bed_z=17.2)['perennial_intake_feasible'])
        self.assertFalse(build.model(pool_bed_z=17.2)['promote_architecture'])

    def test_bad_water_order_rejected(self):
        src=json.loads(build.SOURCE.read_text())['model']
        src['flood_source_z_m']=17.0
        with self.assertRaisesRegex(ValueError,'ordered'): build.model(source=src)

    def test_no_overflow_survey_is_not_verified(self):
        d=build.model()
        self.assertIsNone(d['drain_profile_passes_limited_test'])
        self.assertIsNone(d['drainage_route_clear_of_high_approach'])

    def test_uphill_drain_fails(self):
        d=build.model(surveyed_outfall=[(0,20.3),(5,20.34)])
        self.assertFalse(d['drain_profile_passes_limited_test'])

    def test_flood_backwater_fails(self):
        d=build.model(surveyed_outfall=[(0,20.3),(20,19.0)])
        self.assertFalse(d['drain_profile_passes_limited_test'])

    def test_synthetic_profile_is_only_partial_pass(self):
        d=build.model(surveyed_outfall=[(0,20.3),(10,19.6)])
        self.assertTrue(d['drain_profile_passes_limited_test'])
        self.assertIsNone(d['drainage_route_clear_of_high_approach'])
        self.assertFalse(d['promote_architecture'])

    def test_chainage_must_increase(self):
        with self.assertRaisesRegex(ValueError,'chainages'):
            build.model(surveyed_outfall=[(0,20.3),(0,19.7)])

    def test_svg_is_deterministic_vector_and_evidence_honest(self):
        d=build.model()
        a,b=build.drawing(d),build.drawing(d)
        self.assertEqual(a,b)
        self.assertEqual(ET.fromstring(a).tag,'{http://www.w3.org/2000/svg}svg')
        self.assertNotIn('<image',a)
        self.assertIn('NO BED CONTOUR DRAWN',a)
        self.assertIn('NOT SURVEYED',a)

    def test_writes_matching_report(self):
        d=build.build()
        self.assertEqual(d,json.loads((build.HERE/'geometry.json').read_text()))
        self.assertEqual(build.drawing(d),(build.HERE/'section.svg').read_text())

if __name__=='__main__': unittest.main()
