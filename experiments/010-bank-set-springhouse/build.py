"""Experiment 010: deliberately drawn joint-controlled cavern with a carved springhouse.

Plan geometry is deterministic and editable SVG. Elevations are designed hypotheses,
not a geotechnical survey or hydraulic simulation. Python 3.11+, Shapely 2.1.2.
"""
from __future__ import annotations
import json
from pathlib import Path
from xml.etree import ElementTree as ET
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
S = json.loads((HERE/'site.json').read_text())
FRAME = box(0,0,*S['extent_m'])

def geometry(s=S):
    natural=Polygon(s['natural_void'])
    excavation=Polygon(s['excavation'])
    cave=natural.union(excavation)
    river=LineString(s['river_axis']).buffer(s['river_halfwidth_m'],cap_style='flat',join_style='mitre')
    stream=river.intersection(cave)
    basin=box(*s['basin'])
    wet=unary_union([stream,basin])
    entry=LineString(s['entry_axis']).buffer(s['entry_halfwidth_m'],cap_style='flat',join_style='mitre').intersection(FRAME)
    stairs=box(s['stairs']['min_x'],s['stairs']['start_y'],s['stairs']['max_x'],s['stairs']['end_y'])
    service=box(*s['service_platform'])
    route=unary_union([entry,stairs,service]).difference(wet)
    return dict(natural=natural,excavation=excavation,cave=cave,rock=FRAME.difference(cave),
                river=stream,basin=basin,wet=wet,entry=entry,stairs=stairs,service=service,route=route)

def check(s=S, g=None):
    g=g or geometry(s)
    e=[]
    def ok(v,message):
        if not v:e.append(message)
    for k in ['natural','excavation','cave','rock','wet','route']:
        ok(g[k].is_valid and not g[k].is_empty, k+' invalid or empty')
    ok(g['cave'].geom_type=='Polygon','cavern is not one connected void')
    ok(g['excavation'].difference(g['natural']).area>5,'excavation has no meaningful effect on bedrock')
    ok(g['rock'].intersection(g['cave']).area<1e-6,'rock occupies void')
    ok(g['wet'].difference(g['cave']).area<1e-6,'wet shape escapes void')
    ok(g['route'].difference(g['cave']).area<1e-6,'dry floor escapes excavated void')
    ok(g['route'].intersection(g['wet']).area<1e-6,'dry floor overlaps water')
    ok(g['entry'].intersection(g['stairs']).area>.20,'entry misses top of stair')
    doorway=LineString([(s['excavation'][0][0],s['excavation'][0][1]),
                       (s['excavation'][1][0],s['excavation'][1][1])])
    crossings=LineString(s['entry_axis']).intersection(doorway)
    left,right=s['north_doorway_x']
    ok(right-left>=1.5,'doorway under minimum clear width')
    ok(crossings.geom_type=='Point' and left+.75<=crossings.x<=right-.75,
       'entry centerline collides with masonry at threshold')
    ok(g['stairs'].intersection(g['service']).area>.03,'stair misses service platform')
    ok(g['service'].distance(g['basin'])<=.8,'service platform too far from cistern')
    ok(g['service'].intersection(g['basin']).area<1e-6,'operator deck is in cistern')
    ok(Point(s['collection_point']).within(g['service']),'collector not standing on service platform')
    ok(g['entry'].intersects(FRAME.boundary),'entry does not reach west border')
    ok(g['basin'].covers(Point(s['inlet'][-1])),'gravity inlet misses cistern')
    ok(g['basin'].covers(Point(s['overflow'][0])),'overflow misses cistern')
    ok(g['river'].covers(Point(s['overflow'][-1])),'overflow outlet misses stream')
    ok(g['excavation'].covers(Point(s['seep'])),'seep not exposed in back wall excavation')
    ok(LineString(s['lithological_contact']).distance(Point(s['seep']))<.1,'spring not on geological contact')
    fracture=LineString(s['seep_fracture'])
    ok(fracture.boundary.distance(Point(s['seep']))<.01,'spring fracture does not reach hidden source')
    ok(fracture.boundary.distance(g['natural'].boundary)<.01,'spring fracture has no exposed damp-wall clue')
    ok(g['river'].intersection(FRAME.boundary).length>0,'stream has no off-plan outfall')
    z=s['levels_m'];sec=s['section'];st=s['stairs']
    ok(abs((z['threshold']-z['service_platform'])-st['risers']*sec['riser_m'])<1e-7,'stairs do not reach platform elevation')
    ok(abs((st['end_y']-st['start_y'])-st['risers']*sec['tread_m'])<1e-7,'stairs do not fit actual run')
    ok(st['max_x']-st['min_x']>=1.5,'stair too narrow')
    ok(z['spring']>z['normal_basin']>=z['overflow_sill']>z['outlet']>z['river_normal_outlet'],'normal gravity gradient or outlet head invalid')
    ok(z['river_flood_outlet']>z['normal_basin'],'flood model fails to test actual backwater')
    ok(z['service_platform']>z['normal_basin'],'normal service platform submerged')
    ok(z['river_flood_outlet']>z['service_platform'],'flood does not inundate lower service platform as stated')
    ok(z['threshold']>z['river_flood_outlet']+.5,'upper entry lacks flood-model freeboard')
    ok(z['normal_basin']<z['basin_rim']<z['river_flood_outlet'],'basin rim must be overtopped only in modeled flood')
    ok(z['spring']>z['river_flood_outlet'],'flood backwater reaches seep at assumed flood stage')
    # The rock-cut center should disappear if the original south bank is restored.
    lost=g['excavation'].difference(g['natural'])
    ok(lost.intersection(g['basin']).area>.3,'counterfactual: basin not dependent on cutting the bank')
    ok(lost.intersection(g['service']).area>.25,'counterfactual: working floor not dependent on cutting the bank')
    return e

def path(geom,scale=12.4,x0=35,y0=125):
    def one(poly):
        def ring(r):return 'M'+' L'.join(f'{x0+x*scale:.2f},{y0+y*scale:.2f}' for x,y in r.coords)+' Z'
        return ring(poly.exterior)+' '+' '.join(ring(r) for r in poly.interiors)
    if geom.is_empty:return ''
    if geom.geom_type=='Polygon':return one(geom)
    if hasattr(geom,'geoms'):return ' '.join(one(p) for p in geom.geoms if p.geom_type=='Polygon')
    raise TypeError(geom.geom_type)

def polyline(points,scale=12.4,x0=35,y0=125):
    return 'M'+' L'.join(f'{x0+x*scale:.2f},{y0+y*scale:.2f}' for x,y in points)

def drawing(s=S,stage=3):
    g=geometry(s); e=check(s,g)
    if e:raise AssertionError('; '.join(e))
    x0=35;y0=125;u=12.4
    p=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1350 820" width="1350" height="820">',
       '<title>010 / The Bank-Set Springhouse / stage '+str(stage)+'</title>',
       '<rect width="1350" height="820" fill="white"/>',
       '<defs><pattern id="stone" width="9" height="9" patternUnits="userSpaceOnUse"><path d="M-2,10 L10,-2" stroke="#777" stroke-width=".55"/></pattern><clipPath id="plan"><rect x="35" y="125" width="744" height="520.8"/></clipPath></defs>',
       '<style>.title{font: bold 26px Georgia,serif}.small{font: 15px Georgia,serif}.tiny{font: 12px Georgia,serif}.edge{stroke:#161616;stroke-width:2;fill:none}.thin{stroke:#333;stroke-width:1;fill:none}</style>',
       '<text x="35" y="45" class="title">THE BANK-SET SPRINGHOUSE</text>',
       f'<text x="35" y="73" class="small">Stage {stage} / '+('untouched rock and damp-wall trace' if stage==1 else 'carved threshold and water-level section')+'</text>',
       '<g clip-path="url(#plan)">',
       f'<path d="{path(g["rock"] if stage>=2 else FRAME.difference(g["natural"]))}" fill="url(#stone)" fill-rule="evenodd"/>',
       f'<path d="{path(g["natural"] if stage==1 else g["cave"])}" class="edge"/>',
       f'<path d="{path(g["river"])}" stroke="#111" stroke-dasharray="4 3" stroke-width="1.7" fill="white"/>']
    # Rock contact is not a floor boundary; only the bedrock portion is drawn.
    contact=LineString(s['lithological_contact']).intersection(FRAME.difference(g['natural']) if stage==1 else g['rock'])
    if not contact.is_empty:
        def linegeom(a):
            if a.geom_type=='LineString':return polyline(list(a.coords))
            if hasattr(a,'geoms'):return ' '.join(linegeom(b) for b in a.geoms)
            return ''
        p.append(f'<path d="{linegeom(contact)}" stroke="#555" stroke-width="1.1" stroke-dasharray="10 4 2 4" fill="none"/>')
    for trace in s['joint_traces']:
        joint=LineString(trace).intersection(FRAME.difference(g['natural']) if stage==1 else g['rock'])
        if not joint.is_empty:p.append(f'<path d="{linegeom(joint)}" stroke="#777" stroke-width="1" fill="none"/>')
    if stage==1:
        p.append(f'<path d="{polyline(s["seep_fracture"])}" stroke="#111" stroke-width="1.6" stroke-dasharray="2 3" fill="none"/>')
    if stage>=2:
        p.extend([
          f'<path d="{path(g["basin"])}" fill="white" stroke="black" stroke-width="2.5"/>',
          f'<path d="{polyline(s["inlet"])}" stroke="#111" stroke-width="2" fill="none"/>',
          f'<path d="{polyline(s["overflow"])}" stroke="#111" stroke-width="1.5" stroke-dasharray="7 3" fill="none"/>',
          f'<path d="{path(g["entry"])}" stroke="#777" stroke-width="1" stroke-dasharray="2 5" fill="none"/>',
          f'<path d="{path(g["service"])}" stroke="#111" stroke-width="1.5" fill="white"/>',
          f'<path d="{path(g["stairs"])}" stroke="#111" stroke-width="1.4" fill="white"/>'])
        stair=s['stairs']
        for i in range(stair['risers']+1):
            y=stair['start_y']+i*s['section']['tread_m']
            p.append(f'<path d="{polyline([(stair["min_x"],y),(stair["max_x"],y)])}" class="thin"/>')
        # Built masonry three walls, with a real northern doorway gap.
        walls=[[(19.0,30.25),(s['north_doorway_x'][0],30.25)],
               [(s['north_doorway_x'][1],30.25),(26.6,30.25)],
               [(19,30.25),(19,36.5),(26.6,36.5),(26.6,30.25)]]
        for w in walls:p.append(f'<path d="{polyline(w)}" stroke="black" stroke-width="4.5" fill="none"/>')
        for name,loc in [('SEEP',s['seep']),('DRAW',s['collection_point'])]:
            x,y=loc;p.append(f'<circle cx="{x0+x*u:.1f}" cy="{y0+y*u:.1f}" r="3" fill="black"/>')
    p.append('</g>')
    p.append('<path d="M804 111 V740" stroke="#888"/>')
    if stage==1:
        p.append('<text x="834" y="455" class="small">BEFORE EXCAVATION</text>')
        p.append('<text x="834" y="488" class="tiny">Damp fracture reaches the cavern wall.</text>')
        p.append('<text x="834" y="510" class="tiny">No collection room, stairs or exposed source.</text>')
    else:
        p.append('<text x="834" y="455" class="small">SECTION / stair and basin (schematic projection)</text>')
        # Cross section: stair and cistern on shared hypothetical datum; full spatial
        # flood envelope not modeled. Normal/flood surfaces explicitly distinguished.
        def sx(v):return 845+v*43
        def sy(z):return 705-(z-19.5)*64
        floor=[(0,23.05)]
        for i in range(5):
            a=(i+1)*.5
            floor.extend([(a,23.05-i*.25),(a,23.05-(i+1)*.25)])
        floor.extend([(3.0,21.8),(3.0,20.75),(6.6,20.75),(6.6,21.70),(7.4,21.70)])
        p.append(f'<path d="'+ 'M'+' L'.join(f'{sx(d):.2f},{sy(z):.2f}' for d,z in floor)+'" fill="none" stroke="#111" stroke-width="3"/>')
        p.append(f'<path d="M{sx(3.0):.1f},{sy(21.25):.1f} H{sx(6.6):.1f}" stroke="#111" stroke-width="2"/>')
        if stage==3:
            p.append(f'<path d="M{sx(2.65):.1f},{sy(22.10):.1f} H{sx(6.6):.1f}" stroke="#111" stroke-width="1.8" stroke-dasharray="6 4"/>')
            p.append(f'<path d="M{sx(3.0):.1f},{sy(21.8):.1f} L{sx(3.0):.1f},{sy(22.1):.1f}" stroke="#111" stroke-width="4"/>')
        # Normal/flood water and elevations explained without asserting a true flood field.
        for i,(tag,z) in enumerate([('THRESHOLD',23.05),('FLOOD TAILWATER',22.10),('NORMAL BASIN',21.25),('OUTFALL',20.45)]):
            p.append(f'<text x="849" y="{668+i*26}" class="tiny">{tag}: {z:.2f}</text>')
    if stage==1:
        p.append('<text x="35" y="678" class="small">Stage 1: an inferred contact and short fracture at the south wall; no architectural cut yet.</text>')
        p.append('<text x="35" y="716" class="tiny">Hatched = stone. The geometry is a designed geological hypothesis, not a measured survey.</text>')
    else:
        p.append('<text x="35" y="678" class="small">Plan / 60 × 42 m invented study. Hatched = stone. Dashed connector = buried overflow.</text>')
        p.append('<text x="35" y="703" class="small">A bank-cut room protects a seep; backwater inundates the lower working tread.</text>')
        p.append('<text x="35" y="736" class="tiny">NORMAL: basin 21.25, receiving river 20.15. FLOOD: receiving tailwater 22.10, service floor 21.80 (inundated).</text>')
        p.append('<text x="35" y="762" class="tiny">A single flood tailwater elevation is NOT a hydraulic model or proof of regional dry-foot access.</text>')
    # A separate detail view preserves readability at a normal map scale.
    if stage>=2:
        p.append('<text x="834" y="165" class="small">DETAIL / springhouse and five-riser descent</text>')
        p.append('<defs><clipPath id="detail"><rect x="834" y="179" width="410" height="251"/></clipPath></defs>')
        p.append('<rect x="834" y="179" width="410" height="251" fill="white" stroke="#aaa"/>')
        dscale=30;dx=851-18*dscale;dy=184-29*dscale
        p.append('<g clip-path="url(#detail)">')
        p.append(f'<path d="{path(g["rock"],dscale,dx,dy)}" fill="url(#stone)" fill-rule="evenodd"/>')
        p.append(f'<path d="{path(g["cave"],dscale,dx,dy)}" class="edge"/>')
        p.append(f'<path d="{path(g["basin"],dscale,dx,dy)}" fill="white" stroke="#111" stroke-width="2.4"/>')
        p.append(f'<path d="{path(g["service"],dscale,dx,dy)}" fill="white" stroke="#111" stroke-width="1.4"/>')
        p.append(f'<path d="{path(g["stairs"],dscale,dx,dy)}" fill="white" stroke="#111" stroke-width="1.4"/>')
        for i in range(s['stairs']['risers']+1):
            y=s['stairs']['start_y']+i*s['section']['tread_m']
            p.append(f'<path d="{polyline([(s["stairs"]["min_x"],y),(s["stairs"]["max_x"],y)],dscale,dx,dy)}" class="thin"/>')
        for w in walls:
            p.append(f'<path d="{polyline(w,dscale,dx,dy)}" stroke="#111" stroke-width="5" fill="none"/>')
        p.append(f'<path d="{polyline(s["inlet"],dscale,dx,dy)}" stroke="#111" stroke-width="2" fill="none"/>')
        p.append(f'<path d="{polyline(s["overflow"],dscale,dx,dy)}" stroke="#111" stroke-width="1.7" stroke-dasharray="7 4" fill="none"/>')
        for label,loc in [('SEEP',s['seep']),('DRAW',s['collection_point'])]:
            x,y=loc;x=dx+x*dscale;y=dy+y*dscale
            p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="black"/>')
            tx = x-36 if label=='DRAW' else x+9; ty=y+21 if label=='DRAW' else y-8
            p.append(f'<text x="{tx:.1f}" y="{ty:.1f}" class="tiny">{label}</text>')
        p.append('</g>')
    p.append('</svg>')
    result='\n'.join(p)+'\n'
    ET.fromstring(result)
    assert '<image' not in result
    return result

def report(s=S):
    g=geometry(s);z=s['levels_m'];e=check(s,g)
    return {'errors':e,'accepted_map':False,
        'natural_cave_m2':round(g['natural'].area,2),
        'rock_cut_m2':round(g['excavation'].difference(g['natural']).area,2),
        'counterfactual_basin_lost_m2':round(g['basin'].difference(g['natural']).area,2),
        'counterfactual_service_lost_m2':round(g['service'].difference(g['natural']).area,2),
        'water_area_m2':round(g['wet'].area,2),
        'normal_outlet_head_m':round(z['outlet']-z['river_normal_outlet'],2),
        'flood_backwater_above_normal_basin_m':round(z['river_flood_outlet']-z['normal_basin'],2),
        'flood_service_inundation_m':round(z['river_flood_outlet']-z['service_platform'],2),
        'upper_entry_freeboard_m':round(z['threshold']-z['river_flood_outlet'],2),
        'unverified':['Cave ceiling and structural stability','Full stream flood envelope','Pipe hydraulic losses and sediment','Walkway bearing and sedimentation','Historical source fidelity']}

def generate():
    r=report()
    if r['errors']:raise AssertionError(r['errors'])
    for i in (1,2,3): (HERE/f'stage-{i:02}.svg').write_text(drawing(stage=i))
    (HERE/'geometry.json').write_text(json.dumps(r,indent=2,sort_keys=True)+'\n')
    return r

if __name__=='__main__':print(json.dumps(generate(),indent=2))
