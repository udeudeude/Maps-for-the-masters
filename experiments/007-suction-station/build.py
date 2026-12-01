"""Experiment 007: a flood-stage suction station constrained by the existing shelf.

Loads the *unchanged* experiment 005 geometry, not a copy. Not a finished map.
One drawing unit = 0.25 m. All elevations are hypothetical.
Run from this directory or any directory: python build.py
"""
from __future__ import annotations
import importlib.util
import json
from math import hypot
from pathlib import Path
from xml.etree import ElementTree

from shapely.geometry import Point, LineString, Polygon
from shapely.ops import nearest_points

HERE = Path(__file__).resolve().parent
PREVIOUS = HERE.parent / '005-collector-ledge' / 'build.py'
spec = importlib.util.spec_from_file_location('collector_geometry_005', PREVIOUS)
assert spec and spec.loader
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)

# Explicit, provisional machine/people dimensions, NOT taken from a standard.
WORKSITE_EXTRA_MARGIN_UNITS = 0.75
STAND_RADIUS_UNITS = 1.4                 # 0.70 m stand diameter
OPERATOR_RADIUS_UNITS = 2.4              # 1.20 m personal working circle
BASIN_RADIUS_UNITS = 2.0                 # 1.00 m receiving bowl diameter
OPERATOR_SIDE_OFFSET_UNITS = 5.0         # 1.25 m from pump head
BASIN_AWAY_OFFSET_UNITS = 5.0            # 1.25 m from pump head, away from pool
BASIN_SIDE_OFFSET_UNITS = 3.0            # 0.75 m across the ledge
INTAKE_INSET_UNITS = 1.5
MIN_INLET_SUBMERGENCE_M = .10
PUMP_CYLINDER_Z_M = 20.65
BASIN_RIM_Z_M = 20.40
BASIN_BOTTOM_Z_M = 20.05
DISCHARGE_Z_M = 20.75
# Conservative FAO practical upper limit for a sea-level reciprocating suction pump
MAX_SUCTION_LIFT_M = 6.5
MIN_FLOOD_FREEBOARD_M = 0.5


def placement(floor=None, pool=None):
    """Pump/worker/basin locations follow the source and the existing dry shelf.

    The pump head sits on the entrance-connected eroded component nearest the
    spring. The operator and basin rotate with that pump-to-source bearing;
    none of the three can be placed in imaginary floor outside the ledge.
    """
    floor = base.high_flood() if floor is None else floor
    pool = base.POOL if pool is None else pool
    if pool.is_empty or floor.is_empty:
        raise ValueError('Missing real water or dry floor')
    eroded = floor.buffer(-(base.CLEARANCE_RADIUS + WORKSITE_EXTRA_MARGIN_UNITS))
    candidates = [p for p in base.polygons(eroded)
                  if p.covers(Point(*base.ENTRY_POINT))
                  and p.intersection(base.SAFE_SHELF).area > 0]
    if len(candidates) != 1:
        raise ValueError('No entrance-connected dry worksite')
    station, shoreline = nearest_points(candidates[0], pool)
    cx, cy = pool.centroid.x - shoreline.x, pool.centroid.y - shoreline.y
    norm = hypot(cx,cy)
    if norm < INTAKE_INSET_UNITS:
        raise ValueError('Water body too small for recessed intake')
    intake = Point(shoreline.x + INTAKE_INSET_UNITS*cx/norm,
                   shoreline.y + INTAKE_INSET_UNITS*cy/norm)
    if not pool.contains(intake) or not base.CAVE.covers(LineString([station,intake])):
        raise ValueError('Intake not submerged in a cave-contained route')
    ux,uy = (intake.x-station.x),(intake.y-station.y)
    length=hypot(ux,uy)
    if length==0:
        raise ValueError('No separation of water and dry worksite')
    ux,uy=ux/length,uy/length
    away=(-ux,-uy)
    side=(-uy,ux)
    operator=Point(station.x + side[0]*OPERATOR_SIDE_OFFSET_UNITS,
                   station.y + side[1]*OPERATOR_SIDE_OFFSET_UNITS)
    basin=Point(station.x + away[0]*BASIN_AWAY_OFFSET_UNITS + side[0]*BASIN_SIDE_OFFSET_UNITS,
                station.y + away[1]*BASIN_AWAY_OFFSET_UNITS + side[1]*BASIN_SIDE_OFFSET_UNITS)
    stand_disk=station.buffer(STAND_RADIUS_UNITS)
    person_disk=operator.buffer(OPERATOR_RADIUS_UNITS)
    basin_disk=basin.buffer(BASIN_RADIUS_UNITS)
    if not (base.SAFE_SHELF.covers(stand_disk)
            and base.SAFE_SHELF.covers(person_disk)
            and base.SAFE_SHELF.covers(basin_disk)):
        raise ValueError('Station, worker, or basin has no dry bedrock support')
    if stand_disk.intersects(person_disk) or stand_disk.intersects(basin_disk) or person_disk.intersects(basin_disk):
        raise ValueError('Overlapping machine, worker, or receiving basin')
    # Basin and equipment cannot silently block the only entrance route.
    remaining=floor.difference(stand_disk.union(basin_disk))
    if not base.traversable(remaining,base.ENTRY_POINT,(operator.x,operator.y)):
        raise ValueError('Operator unreachable after equipment is installed')
    if not base.CAVE.covers(LineString([station,intake])):
        raise ValueError('Suction line escapes cave')
    return {'station':station,'intake':intake,'operator':operator,'basin':basin,
            'stand_disk':stand_disk,'person_disk':person_disk,'basin_disk':basin_disk,
            'floor':floor,'remaining':remaining}


def evaluate(normal_z=None, flood_z=None, low_z=None, inlet_z=None,
             cylinder_z=PUMP_CYLINDER_Z_M, discharge_z=DISCHARGE_Z_M,
             floor=None, pool=None):
    items=placement(floor,pool)
    normal = base.STATIONS[0][2] if normal_z is None else normal_z
    flood = base.FLOOD_STATIONS[0][2] if flood_z is None else flood_z
    low = normal-.5 if low_z is None else low_z
    inlet=normal-.15 if inlet_z is None else inlet_z
    if not low <= normal <= flood:
        raise ValueError('Source stages are not ordered')
    if normal-inlet < MIN_INLET_SUBMERGENCE_M:
        raise ValueError('Intake loses required normal-stage submergence')
    if cylinder_z < base.SHELF_Z_M:
        raise ValueError('Cylinder is below its dry rock foundation')
    if discharge_z <= BASIN_RIM_Z_M:
        raise ValueError('Discharge cannot empty into receiving bowl')
    if discharge_z < flood + MIN_FLOOD_FREEBOARD_M:
        raise ValueError('Pump discharge lacks flood freeboard')
    # Suction is governed by vertical difference between PUMP and FREE SURFACE,
    # not by pipe length or by the submerged intake's depth.
    lifts={'normal':cylinder_z-normal,'flood':cylinder_z-flood,
           'low':cylinder_z-low}
    for name,lift in lifts.items():
        if lift < 0:
            raise ValueError(f'Pump cylinder submerged at {name} stage')
        if lift > MAX_SUCTION_LIFT_M:
            raise ValueError(f'Excessive suction lift at {name} stage')
    station=items['station'];intake=items['intake']
    pipe_length=station.distance(intake)*base.UNIT_METRES
    return {'station_xy_units':[round(station.x,3),round(station.y,3)],
            'intake_xy_units':[round(intake.x,3),round(intake.y,3)],
            'operator_xy_units':[round(items['operator'].x,3),round(items['operator'].y,3)],
            'basin_xy_units':[round(items['basin'].x,3),round(items['basin'].y,3)],
            'suction_pipe_plan_length_m':round(pipe_length,3),
            'stand_diameter_m':2*STAND_RADIUS_UNITS*base.UNIT_METRES,
            'operator_circle_diameter_m':2*OPERATOR_RADIUS_UNITS*base.UNIT_METRES,
            'receiving_bowl_diameter_m':2*BASIN_RADIUS_UNITS*base.UNIT_METRES,
            'normal_source_z_m':normal,'flood_source_z_m':flood,'low_source_z_m':low,
            'inlet_z_m':inlet,'cylinder_z_m':cylinder_z,
            'discharge_z_m':discharge_z,'basin_rim_z_m':BASIN_RIM_Z_M,
            'basin_bottom_z_m':BASIN_BOTTOM_Z_M,
            'normal_suction_lift_m':round(lifts['normal'],3),
            'flood_suction_lift_m':round(lifts['flood'],3),
            'low_suction_lift_m':round(lifts['low'],3),
            'normal_intake_submergence_m':round(normal-inlet,3),
            'flood_intake_submergence_m':round(flood-inlet,3),
            'low_intake_submergence_m':round(low-inlet,3),
            'low_stage_usable':low-inlet>=MIN_INLET_SUBMERGENCE_M,
            'flood_freeboard_m':round(discharge_z-flood,3),
            'entrance_to_operator_1_5m_clear':True,
            'all_equipment_supported_by_existing_shelf':True,
            'installation_engineered':False,
            'priming_and_valves_verified':False,
            'water_potability_verified':False,
            'overflow_graded_and_connected':False}


def label(x,y,t,size=8):
    return f'<text x="{x:.2f}" y="{y:.2f}" font-family="serif" font-size="{size}">{t}</text>'


def curve(g,width=1.0,layer=None,dash=None):
    attrs=f'fill="none" stroke="black" stroke-width="{width}"'
    if layer:attrs+=f' data-layer="{layer}"'
    if dash:attrs+=f' stroke-dasharray="{dash}"'
    return f'<path d="{base.svg_path(g)}" {attrs}/>'


def svg(data,with_equipment=True):
    p=placement()
    parts=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="65 120 860 355" width="1290" height="533">',
           '<rect x="65" y="120" width="860" height="355" fill="white"/>',
           label(79,144,'THE SPRING AND THE FAULT / 007',12),
           label(79,159,'A PUMP STATION THAT MUST FIT ITS LEDGE',8),
           curve(base.CAVE,2,'natural-cave'),curve(base.FAULT,.8,'fault','7 4 1 4'),
           curve(base.STRATUM,.7,'stratum','3 3'),
           curve(base.WATER,1.5,'spring-water'),curve(base.FLOOD,.7,'high-water-envelope','3 4'),
           curve(base.high_flood(),1.6,'dry-floor')]
    if with_equipment:
        parts += [curve(p['basin_disk'],1.3,'excavated-receiving-bowl'),
                  curve(p['stand_disk'],1.5,'pump-stand'),
                  curve(p['person_disk'],.8,'operator-clearance','3 3'),
                  curve(LineString([p['station'],p['intake']]),1.4,'suction-pipe'),
                  curve(LineString([p['station'],p['basin']]),.8,'short-discharge-spout')]
        # Section uses identical x and vertical metre scales, located apart from the plan.
        x0,y0,scale=586,414,38
        xx=x0+data['suction_pipe_plan_length_m']*scale
        def y(z):return y0-(z-17.0)*scale
        parts += [label(560,162,'SECTION B-B / METRIC ASPECT',10),
                  f'<g data-layer="vertical-section" fill="none" stroke="black">',
                  f'<path d="M{x0-25:.1f},{y(base.SHELF_Z_M):.1f} H{x0+37:.1f}" stroke-width="2"/>',
                  f'<path d="M{x0:.1f},{y(data["cylinder_z_m"]):.1f} L{xx:.1f},{y(data["inlet_z_m"]):.1f}" stroke-width="1.7"/>',
                  f'<path d="M{xx-15:.1f},{y(data["normal_source_z_m"]):.1f} h46" stroke-width="1"/>',
                  f'<path d="M{xx-15:.1f},{y(data["flood_source_z_m"]):.1f} h46" stroke-width=".8" stroke-dasharray="4 3"/>',
                  '</g>',label(x0-15,y(data['cylinder_z_m'])-14,'PUMP',8),
                  label(xx+35,y(data['normal_source_z_m'])+3,'NORMAL',7),
                  label(xx+35,y(data['flood_source_z_m'])+3,'FLOOD',7),
                  label(565,446,'Cylinder and line diagram; valve, seal, overflow unverified.',7),
                  label(195,175,'DRY SHELF',8)]
    else:
        parts.append(label(560,176,'UNFURNISHED HIGH SHELF',9))
    parts += [label(79,463,'Study only: all elevations and equipment sizes assumed; no stone texture',7),'</svg>']
    result='\n'.join(parts)+'\n'
    ElementTree.fromstring(result)
    return result


def build():
    data=evaluate()
    report={'experiment':'007-suction-station','decision':'flood-stage geometric hypothesis provisionally preferred; map REJECTED',
            'assumptions':'Hypothetical levels; 1 drawing unit = 0.25 m; equipment envelopes are proposals, not standards',
            'predecessor':'005-collector-ledge/build.py',
            'literature':['https://www.fao.org/4/ah810e/AH810E04.htm',
                          'https://www.fao.org/4/s1250e/S1250E1e.htm',
                          'https://www.fao.org/4/ah810e/ah810e06.htm'],
            'model':data}
    (HERE/'stage-01.svg').write_text(svg(data,False),encoding='utf-8')
    (HERE/'stage-02.svg').write_text(svg(data,True),encoding='utf-8')
    (HERE/'geometry.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    return report

if __name__=='__main__':
    print(json.dumps(build(),indent=2))
