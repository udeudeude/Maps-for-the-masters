"""10+ adversarial checks of particular geology, access, flood and counterfactual."""
import copy
import unittest
from xml.etree import ElementTree as ET
from shapely.geometry import Point
from build import S, geometry, check, drawing, generate, report

class Tests(unittest.TestCase):
    def test_original_passes(self):self.assertEqual([],check())
    def test_cave_is_a_real_jointed_polygon(self):
        g=geometry()
        self.assertEqual('Polygon',g['natural'].geom_type)
        self.assertGreater(len(g['natural'].exterior.coords),45)
    def test_rock_is_outside_floor_and_water(self):
        g=geometry();self.assertLess(g['rock'].intersection(g['route'].union(g['wet'])).area,1e-6)
    def test_entry_stairs_platform_reach(self):
        g=geometry();self.assertGreater(g['entry'].intersection(g['stairs']).area,.2)
        self.assertGreater(g['stairs'].intersection(g['service']).area,.03)
    def test_counterfactual_restores_stone_under_working_space(self):
        g=geometry()
        self.assertGreater(g['basin'].difference(g['natural']).area,.3)
        self.assertGreater(g['service'].difference(g['natural']).area,.25)
    def test_reject_false_masonry_portal(self):
        s=copy.deepcopy(S)
        s['entry_axis'][-3:]=[[19.4,29.9],[19.3,30.25],[19.3,31]]
        self.assertIn('entry centerline collides with masonry at threshold',check(s,geometry(s)))
    def test_reject_false_exposed_seep_clue(self):
        s=copy.deepcopy(S);s['seep_fracture'][0]=[2,2]
        self.assertIn('spring fracture has no exposed damp-wall clue',check(s,geometry(s)))
    def test_reject_false_geologic_contact(self):
        s=copy.deepcopy(S);s['lithological_contact']=[[1,1],[2,2]]
        self.assertIn('spring not on geological contact',check(s,geometry(s)))
    def test_reject_entry_stair_gap(self):
        s=copy.deepcopy(S);s['entry_axis']=[[0.6,29.7],[5,29.3],[10,29.3],[14.8,29.5],[17.5,28.7]]
        self.assertIn('entry misses top of stair',check(s,geometry(s)))
    def test_reject_submerged_normal_platform(self):
        s=copy.deepcopy(S);s['levels_m']['service_platform']=21.10
        self.assertIn('normal service platform submerged',check(s,geometry(s)))
    def test_reject_inverted_outlet_head(self):
        s=copy.deepcopy(S);s['levels_m']['river_normal_outlet']=20.50
        self.assertIn('normal gravity gradient or outlet head invalid',check(s,geometry(s)))
    def test_reject_unprotected_entrance(self):
        s=copy.deepcopy(S);s['levels_m']['river_flood_outlet']=22.70
        self.assertIn('upper entry lacks flood-model freeboard',check(s,geometry(s)))
    def test_reject_missed_outflow(self):
        s=copy.deepcopy(S);s['overflow'][-1]=[45,38]
        self.assertIn('overflow outlet misses stream',check(s,geometry(s)))
    def test_reject_false_riser_count(self):
        s=copy.deepcopy(S);s['stairs']['risers']=4
        self.assertIn('stairs do not reach platform elevation',check(s,geometry(s)))
    def test_reject_excavation_that_changes_nothing(self):
        s=copy.deepcopy(S);s['excavation']=[[20,21],[22,21],[22,24],[20,24]]
        self.assertIn('excavation has no meaningful effect on bedrock',check(s,geometry(s)))
    def test_stage_one_does_not_reveal_future_construction(self):
        source=drawing(stage=1)
        self.assertNotIn('SECTION / stair',source)
        self.assertNotIn('DETAIL / springhouse',source)
        self.assertNotIn('NORMAL BASIN',source)
        self.assertIn('BEFORE EXCAVATION',source)
    def test_three_valid_vector_svg_files(self):
        for n in (1,2,3):
            src=drawing(stage=n);root=ET.fromstring(src)
            self.assertEqual(root.tag,'{http://www.w3.org/2000/svg}svg')
            self.assertNotIn('<image',src)
            self.assertEqual(src,drawing(stage=n))
    def test_render_generation_measures(self):
        r=generate()
        self.assertEqual([],r['errors'])
        self.assertGreater(r['rock_cut_m2'],5)
        self.assertEqual(.3,r['flood_service_inundation_m'])
        self.assertEqual(.95,r['upper_entry_freeboard_m'])

if __name__=='__main__':unittest.main()
