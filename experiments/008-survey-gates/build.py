"""Experiment 008: survey-gated source intake and basin overflow feasibility.

Architectural SECTION, not an as-built survey or a finished dungeon map.
Reads the committed experiment 007 measurements; never invents pool bed depth
or an unseen drainage route. Python 3.11+, standard library only.
"""
from pathlib import Path
from xml.etree import ElementTree as ET
import json

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / '007-suction-station' / 'geometry.json'
MIN_SUBMERGENCE_M = .10  # planning assumption, not a pump standard
MIN_BED_CLEARANCE_M = .10  # planning assumption; sediment may require more
ILLUSTRATIVE_DRAIN_GRADE = .01  # test constraint, NOT an as-built gradient
OVERFLOW_INVERT_Z_M = 20.30  # proposal: lower than documented 20.40 basin rim


def model(source=None, pool_bed_z=None, surveyed_outfall=None):
    """Only known source levels support unconditional claims.

    surveyed_outfall: [(distance_along_route_m, invert_z_m), ...],
    ending at receiver. This sequence is a survey INPUT, never generated.
    """
    if source is None:
        source = json.loads(SOURCE.read_text())['model']
    required = ['normal_source_z_m', 'low_source_z_m', 'flood_source_z_m',
                'inlet_z_m', 'cylinder_z_m', 'discharge_z_m',
                'basin_rim_z_m', 'basin_bottom_z_m',
                'suction_pipe_plan_length_m']
    if any(k not in source for k in required):
        raise ValueError('Missing predecessor measurements')
    normal, low, flood = (source[k] for k in ('normal_source_z_m',
        'low_source_z_m', 'flood_source_z_m'))
    original = source['inlet_z_m']
    if not low <= normal <= flood:
        raise ValueError('Source levels are not ordered')
    if source['cylinder_z_m'] <= flood:
        raise ValueError('Pump cylinder is submerged at flood')
    if source['discharge_z_m'] <= source['basin_rim_z_m']:
        raise ValueError('Discharge below basin rim')
    if not source['basin_bottom_z_m'] < OVERFLOW_INVERT_Z_M < source['basin_rim_z_m']:
        raise ValueError('Overflow invert outside basin')
    candidate = round(low - MIN_SUBMERGENCE_M, 3)
    max_bed = round(candidate - MIN_BED_CLEARANCE_M, 3)
    if pool_bed_z is not None and pool_bed_z >= low:
        raise ValueError('Surveyed pool bed is at or above low-stage surface')
    intake_possible = None if pool_bed_z is None else pool_bed_z <= max_bed
    if surveyed_outfall is None:
        grade_verified = None
        route_reason = 'No surveyed drain profile, outlet, or crossing geometry'
    else:
        if len(surveyed_outfall) < 2 or surveyed_outfall[0] != (0, OVERFLOW_INVERT_Z_M):
            raise ValueError('Drain survey must begin at proposed basin overflow')
        if any(d2 <= d1 for (d1,_),(d2,_) in zip(surveyed_outfall,surveyed_outfall[1:])):
            raise ValueError('Drain chainages must strictly increase')
        grades = [(z1-z2)/(d2-d1) for (d1,z1),(d2,z2)
                  in zip(surveyed_outfall,surveyed_outfall[1:])]
        grade_verified = all(g >= ILLUSTRATIVE_DRAIN_GRADE for g in grades)
        grade_verified &= surveyed_outfall[-1][1] > flood  # free outfall at flood
        route_reason = ('Profile satisfies assumed grade and flood tailwater elevation; '
                        'passage interference and rock cutting STILL unverified') if grade_verified else (
                        'Proposed drain fails grade or flood-tailwater test')
    return {
        'experiment': '008-survey-gates',
        'datum': 'hypothetical; not a cave survey',
        'minimum_submergence_m': MIN_SUBMERGENCE_M,
        'bed_clearance_m': MIN_BED_CLEARANCE_M,
        'low_stage_z_m': low,
        'normal_stage_z_m': normal,
        'flood_stage_z_m': flood,
        'original_intake_z_m': original,
        'original_first_usable_source_z_m': round(original + MIN_SUBMERGENCE_M, 3),
        'low_stage_original_intake_dry_m': round(max(0,original-low), 3),
        'intake_lowering_needed_m': round(max(0,original-candidate),3),
        'proposed_perennial_intake_z_m': candidate,
        'highest_permitted_pool_bed_z_m': max_bed,
        'surveyed_pool_bed_z_m': pool_bed_z,
        'perennial_intake_feasible': intake_possible,
        'normal_suction_lift_m': round(source['cylinder_z_m']-normal,3),
        'low_suction_lift_m': round(source['cylinder_z_m']-low,3),
        'flood_freeboard_m': round(source['discharge_z_m']-flood,3),
        'overflow_invert_z_m': OVERFLOW_INVERT_Z_M,
        'illustrative_minimum_drain_grade': ILLUSTRATIVE_DRAIN_GRADE,
        'necessary_max_run_to_flood_stage_receiver_m': round(
            (OVERFLOW_INVERT_Z_M-flood)/ILLUSTRATIVE_DRAIN_GRADE,2),
        'surveyed_outfall_profile': surveyed_outfall,
        'drain_profile_passes_limited_test': grade_verified,
        'drain_verdict': route_reason,
        'drainage_route_clear_of_high_approach': None,
        'pump_supports_and_service_access_verified': False,
        'promote_architecture': False,
    }


def drawing(data):
    """One-to-one metric plan distance and vertical scale; schematic section.

    Vertical position is measured elevation. Horizontal run is the known PLAN
    distance, NOT proof of straight pipe, cave wall section, or rock thickness.
    A bottom line is deliberately absent because pool bathymetry is unknown.
    """
    x0, scale = 154, 94
    run = json.loads(SOURCE.read_text())['model']['suction_pipe_plan_length_m']
    x1 = x0 + run * scale
    def y(z): return 102 + (21.1-z)*scale
    def line(xa,ya,xb,yb,klass='ink',extra=''):
        return f'<line x1="{xa:.2f}" y1="{ya:.2f}" x2="{xb:.2f}" y2="{yb:.2f}" class="{klass}" {extra}/>'
    def text(x,y,s,klass='label'):
        return f'<text x="{x:.2f}" y="{y:.2f}" class="{klass}">{s}</text>'
    parts=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 640" width="1120" height="640">',
      '<title>Experiment 008, conditional intake and missing drainage evidence</title>',
      '<style>.ink{stroke:#141414;stroke-width:2;fill:none}.thin{stroke:#141414;stroke-width:1;fill:none}.ghost{stroke:#555;stroke-width:1.5;stroke-dasharray:6 5;fill:none}.water{stroke:#111;stroke-width:1.5;stroke-dasharray:2 5}.label{font:14px Georgia,serif;fill:#111}.small{font:12px Georgia,serif;fill:#111}.major{font:bold 21px Georgia,serif;fill:#111}.rule{stroke:#aaa;stroke-width:1}</style>',
      '<rect width="1120" height="640" fill="white"/>',text(36,44,'THE MISSING MEASUREMENT IS THE POOL FLOOR','major'),
      text(36,66,'008 / true metric aspect / hypothetical levels / no rock section invented','small'),
      line(770,86,770,594,'rule'),text(796,111,'THE TWO SURVEY GATES','major'),
      text(796,150,'1 / INTAKE: POOL BOTTOM','label'),
      text(796,179,'Original minimum usable stage: 17.95 m','small'),
      text(796,202,'Proposed intake: 17.40 m','small'),
      text(796,225,'Requires pool bed at or below 17.30 m','small'),
      text(796,251,'Pool bed elevation: UNKNOWN','small'),
      line(796,265,1082,265,'rule'),text(796,296,'2 / BASIN OVERFLOW','label'),
      text(796,326,'Proposed invert: 20.30 m','small'),
      text(796,349,'Outfall route: NOT SURVEYED','small'),
      text(796,372,'Drain grade: NOT VERIFIED','small'),
      text(796,395,'High-route clearance: NOT VERIFIED','small'),
      line(796,415,1082,415,'rule'),
      text(796,450,'A lower inlet is NOT a design until','small'),
      text(796,470,'the source bottom is measured.','small'),
      text(796,501,'The basin is NOT a water system until','small'),
      text(796,521,'its receiving drainage is surveyed.','small'),
      text(46,116,'SECTION: SOURCE TO STATION','label'),
      text(46,136,'Horizontal dimension = 4.311 m plan run; not a surveyed pipe profile','small')]
    # Proposed bedrock surface only near pump, not carried beneath the pool.
    parts += [line(45,y(20.2),302,y(20.2),'ink'),
              text(45,219,'DRY SHELF +20.20 m','small'),
              line(x0,y(20.2),x0,y(20.65),'ink'),
              line(x0-16,y(20.65),x0+16,y(20.65),'ink'),
              text(214,163,'PUMP CYLINDER +20.65 m','small')]
    for name,z,klass in [('FLOOD',data['flood_stage_z_m'],'ghost'),('NORMAL',data['normal_stage_z_m'],'ink'),('LOW',data['low_stage_z_m'],'water')]:
        parts += [line(x1-27,y(z),735,y(z),klass),text(620,y(z)-10,f'{name} +{z:.2f} m','small')]
    # Original fixed inlet and conditional new position are TWO alternatives.
    parts += [line(x0,y(20.65),x1,y(data['original_intake_z_m']),'ghost'),
              line(x1-12,y(data['original_intake_z_m']),x1+12,y(data['original_intake_z_m']),'ghost'),
              text(59,343,'ORIGINAL INLET: DRY AT LOW','small'),
              line(x0,y(20.65),x1,y(data['proposed_perennial_intake_z_m']),'thin'),
              line(x1-12,y(data['proposed_perennial_intake_z_m']),x1+12,y(data['proposed_perennial_intake_z_m']),'thin'),
              text(322,y(data['proposed_perennial_intake_z_m'])+25,'LOWER INLET: UNBUILT','small'),
              line(x1+26,y(data['proposed_perennial_intake_z_m']),x1+26,y(data['original_intake_z_m']),'thin'),
              text(x1+37,y(data['proposed_perennial_intake_z_m'])+30,'0.45 m LOWER','small'),
              text(375,565,'POOL BED: NOT MEASURED. NO BED CONTOUR DRAWN.','small'),
              text(48,601,'NO CLAIM of year-round suction, working outfall, stable rock, valve access or complete architecture.','small')]
    parts.append('</svg>')
    svg='\n'.join(parts)+'\n'
    ET.fromstring(svg)
    assert '<image' not in svg
    return svg


def build():
    result=model()
    (HERE/'geometry.json').write_text(json.dumps(result,indent=2)+'\n')
    (HERE/'section.svg').write_text(drawing(result))
    return result


if __name__ == '__main__':
    print(json.dumps(build(),indent=2))
