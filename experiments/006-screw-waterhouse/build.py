"""Experiment 006. A real water-lift relation, not a finished dungeon map.

Reuses experiment 005's unmodified geological and circulation geometry.
1 drawing unit = 0.25 m. All levels are hypothetical and share a single datum.
Execute from any directory: python experiments/006-screw-waterhouse/build.py
"""
from __future__ import annotations
import importlib.util
import json
from math import atan2, degrees, hypot
from pathlib import Path
from xml.etree import ElementTree
from shapely.geometry import Point, LineString
from shapely.ops import nearest_points

HERE = Path(__file__).resolve().parent
PREVIOUS = HERE.parent / '005-collector-ledge' / 'build.py'
spec = importlib.util.spec_from_file_location('collector_005_geometry', PREVIOUS)
assert spec is not None and spec.loader is not None
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)

# A modest wooden screw pump, partially submerged, with a dry windlass station.
# Use a 0.75-unit reserve beyond the 3-unit pedestrian clearance erosion so a
# machine bearing can occupy the edge of a 1.5-m-wide accessible landing.
WORKER_RESERVE_UNITS = 0.75
INLET_DEPTH_M = 0.15
OUTLET_ABOVE_FLOOR_M = 0.05
INTAKE_INSET_UNITS = 1.5
MIN_ANGLE_DEG, MAX_ANGLE_DEG = 26.0, 40.0
MAX_AXIS_LENGTH_M = 7.0
MIN_ABOVE_FLOOD_M = 0.5


def worksite(surface=None, water=None):
    """Derive both ends from existing reachable ledge and spring pool, no placed points."""
    floor = base.high_flood() if surface is None else surface
    pool = base.POOL if water is None else water
    clear = floor.buffer(-(base.CLEARANCE_RADIUS + WORKER_RESERVE_UNITS))
    reachable = [p for p in base.polygons(clear) if p.covers(Point(*base.ENTRY_POINT)) and p.intersection(base.SAFE_SHELF).area > 0]
    if len(reachable) != 1:
        raise ValueError('No entrance-connected and sufficiently clear worksite')
    landing, shore = nearest_points(reachable[0], pool)
    center = pool.centroid
    toward_center_x = center.x - shore.x
    toward_center_y = center.y - shore.y
    norm = hypot(toward_center_x, toward_center_y)
    if norm < INTAKE_INSET_UNITS:
        raise ValueError('Pool too small for a submerged intake')
    intake = Point(shore.x + INTAKE_INSET_UNITS * toward_center_x / norm,
                   shore.y + INTAKE_INSET_UNITS * toward_center_y / norm)
    if not pool.contains(intake):
        raise ValueError('Intake does not enter the spring pool')
    if not base.CAVE.covers(LineString([landing, intake])):
        raise ValueError('Pump span leaves the known cavern void')
    return landing, intake


def model(floor=None, pool=None, outlet_z=None, inlet_z=None, flood_z=None):
    landing, intake = worksite(floor, pool)
    inlet_z = base.STATIONS[0][2] - INLET_DEPTH_M if inlet_z is None else inlet_z
    outlet_z = base.SHELF_Z_M + OUTLET_ABOVE_FLOOR_M if outlet_z is None else outlet_z
    flood_z = base.FLOOD_STATIONS[0][2] if flood_z is None else flood_z
    horizontal = landing.distance(intake) * base.UNIT_METRES
    lift = outlet_z - inlet_z
    angle = degrees(atan2(lift, horizontal))
    length = hypot(horizontal, lift)
    if not (MIN_ANGLE_DEG <= angle <= MAX_ANGLE_DEG):
        raise ValueError(f'Screw angle outside research-supported band: {angle:.2f} degrees')
    if length > MAX_AXIS_LENGTH_M:
        raise ValueError('Screw too long for this small proposed installation')
    if not inlet_z < base.STATIONS[0][2]:
        raise ValueError('Intake not submerged at normal spring level')
    if outlet_z < flood_z + MIN_ABOVE_FLOOD_M:
        raise ValueError('Outlet submerged or lacks flood freeboard')
    if not base.traversable(base.high_flood() if floor is None else floor,
                            base.ENTRY_POINT, (landing.x, landing.y)):
        raise ValueError('Pump worksite inaccessible with required dry clearance')
    return {
        'landing_xy_units': [round(landing.x,3),round(landing.y,3)],
        'intake_xy_units': [round(intake.x,3),round(intake.y,3)],
        'horizontal_run_m': round(horizontal,3),
        'vertical_lift_m': round(lift,3),
        'axis_length_m': round(length,3),
        'inclination_deg': round(angle,3),
        'normal_source_z_m': base.STATIONS[0][2],
        'flood_source_z_m': flood_z,
        'intake_z_m': round(inlet_z,3),
        'outlet_z_m': round(outlet_z,3),
        'high_floor_z_m': base.SHELF_Z_M,
        'outlet_flood_freeboard_m': round(outlet_z-flood_z,3),
        'normal_intake_submergence_m': round(base.STATIONS[0][2]-inlet_z,3),
        'flood_intake_submergence_m': round(flood_z-inlet_z,3),
        'walkway_clear_width_m': 2*base.CLEARANCE_RADIUS*base.UNIT_METRES,
        'raised_worksite_dry_at_modeled_flood': True,
        'flood_pump_performance_verified': False,
        'rock_support_verified': False,
    }


def path(g, **attrs):
    other = ' '.join(f'{k.replace("_", "-")}="{v}"' for k,v in attrs.items())
    return f'<path d="{base.svg_path(g)}" {other}/>'


def label(x,y,t,size=8):
    return f'<text x="{x:.2f}" y="{y:.2f}" font-family="serif" font-size="{size}">{t}</text>'


def section_frag(data, x0=583, ybase=419, scale=36):
    """All section geometry uses the same horizontal and elevation scale."""
    x1=x0+data['horizontal_run_m']*scale
    def y(z):return ybase-(z-17.0)*scale
    top=data['outlet_z_m'];bottom=data['intake_z_m']
    floor=data['high_floor_z_m'];normal=data['normal_source_z_m'];flood=data['flood_source_z_m']
    f=['<g data-layer="vertical-section" fill="none" stroke="black">']
    f += [f'<path d="M {x0-48:.1f},{y(floor):.1f} H {x0+9:.1f}" stroke-width="2"/>',
          f'<path d="M {x0:.1f},{y(top):.1f} L {x1:.1f},{y(bottom):.1f}" stroke-width="5"/>',
          f'<path d="M {x0:.1f},{y(top):.1f} L {x1:.1f},{y(bottom):.1f}" stroke="white" stroke-width="1.1" stroke-dasharray="2 4"/>',
          f'<path d="M {x1-16:.1f},{y(normal):.1f} H {x1+48:.1f}" stroke-width="1.2"/>',
          f'<path d="M {x1-16:.1f},{y(flood):.1f} H {x1+48:.1f}" stroke-width="1" stroke-dasharray="4 4"/>',
          f'<path d="M {x1-7:.1f},{y(bottom)+3:.1f} v 11 h 14" stroke-width="1.2"/>',
          '</g>',label(x0-48,y(floor)-26,'DRY ROCK LEDGE',8),
          label(x0-44,y(floor)+28,f'{floor:.2f} m floor',7),
          label(x1+49,y(normal)+2,f'{normal:.2f} m normal',7),
          label(x1+49,y(flood)+2,f'{flood:.2f} m flood',7),
          label(x0+18,y(top)-22,f'{data["inclination_deg"]:.1f} deg / screw',8),
          label(x0+18,y(top)-8,f'{data["axis_length_m"]:.2f} m axis',7),
          label(x0+10,ybase+10,'Section is schematic: bearing supports and flow not established.',7)]
    return '\n'.join(f)


def svg(stage, data):
    assert stage in (1,2,3)
    s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="65 120 860 350" width="1290" height="525">',
       '<rect x="65" y="120" width="860" height="350" fill="white"/>',
       label(79,145,'THE SPRING AND THE FAULT / 006',13),
       label(79,159,f'STAGE {stage} / WATER-LIFTING HOUSE',8)]
    def add(g,width=1.1,dash=None,layer=None):
        a={'fill':'none','stroke':'black','stroke_width':width}
        if dash:a['stroke_dasharray']=dash
        if layer:a['data_layer']=layer
        s.append(path(g,**a))
    add(base.CAVE,2.1);add(base.FAULT,.8,'7 4 1 4');add(base.STRATUM,.7,'3 3')
    add(base.WATER,1.6);add(base.STREAM,.65,'1 3')
    if stage>=2:
        add(base.old_normal(),1.5)
        s.append(label(217,344,'EARLY LOW COLLECTOR',7))
    if stage==3:
        add(base.old_flood(),.85,'2 3');add(base.FLOOD,1,'4 5')
        add(base.high_flood(),1.9,layer='walkable-high-floor')
        landing=Point(data['landing_xy_units']);intake=Point(data['intake_xy_units'])
        add(LineString([landing,intake]),3,layer='machine-axis-plan')
        add(LineString([landing,intake]),.7,'2 3','screw-flight-convention')
        s.append(f'<circle cx="{landing.x:.2f}" cy="{landing.y:.2f}" r="2.3" fill="white" stroke="black"/>')
        s.append(f'<circle cx="{intake.x:.2f}" cy="{intake.y:.2f}" r="2.3" fill="black"/>')
        s.append(label(188,176,'DRY WORKSITE',8));s.append(label(327,231,'SCREW INTAKE',7))
        s.append(label(562,158,'SECTION A-A / TRUE METRIC ASPECT',10))
        s.append(section_frag(data))
    else:
        s.append(label(562,158,'NO WATER-LIFT APPARATUS YET',9))
    s.append(label(80,454,'Outline study; pump is not traversable floor; levels and rock structure hypothetical',7))
    s.append('</svg>')
    result='\n'.join(s)+'\n';ElementTree.fromstring(result)
    return result


def build():
    data=model()
    report={'experiment':'006-screw-waterhouse','decision':'technical water-lift hypothesis only, no map promoted',
            'datum':'hypothetical','units':'1 drawing unit = 0.25 m',
            'predecessor':'005-collector-ledge/build.py',
            'source':'https://www.fao.org/4/ah810e/ah810e06.htm',
            'model':data}
    for stage in (1,2,3):
        (HERE/f'stage-{stage:02d}.svg').write_text(svg(stage,data),encoding='utf-8')
    (HERE/'geometry.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    return report

if __name__=='__main__':print(json.dumps(build(),indent=2))
