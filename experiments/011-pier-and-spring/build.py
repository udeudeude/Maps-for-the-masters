"""Experiment 011: one 15m geological/architectural fragment, not a dungeon."""
import json, math
from pathlib import Path
from xml.etree import ElementTree as ET
from shapely.geometry import Polygon, LineString, Point, box
from shapely.ops import unary_union

HERE=Path(__file__).resolve().parent
FRAME=box(0,0,15,12)
NORTH=[(0,4.45),(1.2,4.20),(2.4,4.40),(3.3,4.00),(4.4,4.10),(5.3,3.65),(6.3,3.65),(6.6,4.20),(7.6,4.25),(8.7,3.65),(9.6,3.70),(10.7,3.90),(11.7,3.80),(13.2,4.25),(15,4.30)]
SOUTH=[(15,10.45),(13.0,10.52),(11.5,10.10),(10,10.50),(8.6,10.55),(7.4,10.05),(5.8,10.70),(4.5,10.10),(3.0,10.70),(1.5,10.20),(0,10.55)]
NATURAL=Polygon(NORTH+SOUTH)
# A retained bedrock buttress grows from the northern bank, not a disconnected pillar.
PIER=Polygon([(5.35,3.35),(6.75,3.40),(6.65,4.60),(6.80,5.10),(6.55,5.85),(5.95,6.35),(5.45,6.05),(5.18,5.45),(5.36,4.80)])
CUT=box(8.90,1.65,11.90,4.25)
BASIN=box(9.18,2.20,10.45,3.44)
SERVICE=box(10.65,2.16,11.84,4.20)
PORTAL=LineString([(10.68,4.25),(11.82,4.25)])
# Fracture reaches both the buried contact and the source aperture.
CONTACT=LineString([(7.9,1.45),(8.8,1.56),(9.28,1.68),(11.9,1.74),(12.8,2.10)])
SEEP=Point(9.28,1.68)
INLET=LineString([(9.28,1.68),(9.32,2.25)])
RILL_AXIS=LineString([(9.55,3.42),(9.54,4.10),(9.36,5.12),(9.60,6.64),(9.60,8.96)])
RILL=RILL_AXIS.buffer(.19,cap_style='flat',join_style='round')
BRIDGE=box(8.92,6.45,10.24,7.55)
DRY_LINE=LineString([(.55,7.00),(4.5,7.00),(8.96,7.00),(10.26,7.00),(14.45,7.00)])
BRANCH=LineString([(11.22,7.00),(11.22,4.00),(11.22,2.82)])
CHANNEL=box(0,8.65,15,12)
LOW_BENCH=box(0,7.70,15,12)
SHELF=box(0,0,15,7.70)

# An explicitly designed longitudinally sloping stage, not a hydraulics simulation.
def flood_z(x,scenario='moderate'):
    return (22.15 if scenario=='moderate' else 22.99)-.015*x

def shelf_z(x):return 22.85-.015*x
def bench_z(x):return 21.65-.015*x

def geometry(cut=CUT,pier=PIER,bridge=BRIDGE,basin=BASIN,service=SERVICE,portal=PORTAL):
    original=NATURAL.difference(pier)
    cave=original.union(cut)
    river=cave.intersection(CHANNEL)
    rill=RILL.intersection(cave)
    wet=unary_union([river,rill,basin])
    drylines=DRY_LINE.buffer(.48,cap_style='flat').union(BRANCH.buffer(.44,cap_style='flat'))
    # The bridge alone occupies a second, higher layer above running water.
    dry=unary_union([drylines.difference(river.union(rill)).difference(pier),bridge,service]).intersection(cave)
    flood_moderate=cave.intersection(LOW_BENCH).union(rill).union(basin)
    flood_severe=cave
    return locals()

def checks(g=None):
    g=g or geometry(); errors=[]
    def require(test,label):
        if not test:errors.append(label)
    cave=g['cave']; dry=g['dry'];wet=g['wet']
    for k in ('original','cave','dry','wet','flood_moderate'):
        require(g[k].is_valid and not g[k].is_empty,k+' invalid')
    require(cave.geom_type=='Polygon','not a single connected cavern')
    require(g['pier'].intersection(NATURAL).area>1.0,'pier not rooted in a real wall')
    require(cave.intersection(g['pier']).area<1e-6,'pier does not remain solid rock')
    require(g['cut'].difference(g['original']).area>4.5,'cut does not create a springhouse')
    require(g['cut'].area<9,'oversized springhouse')
    require(g['basin'].difference(g['original']).area>.7,'basin not dependent on bank excavation')
    require(g['service'].difference(g['original']).area>.5,'service platform not dependent on cut')
    require(SEEP.distance(CONTACT)<.04 and g['cut'].covers(SEEP),'spring lost its contact or excavation')
    require(g['basin'].distance(SEEP)<.65,'source no longer feeds basin')
    require(INLET.distance(SEEP)<.001 and INLET.intersects(g['basin']) and INLET.difference(cave).length<.001,'inlet not in contact with seep and basin')
    require(g['portal'].length>=1.10 and g['portal'].length<=1.5,'entrance aperture incorrectly sized')
    require(g['portal'].distance(g['service'])<.05,'door cannot reach service floor')
    require(g['bridge'].intersection(g['rill']).area>.32,'bridge no longer crosses the rill')
    require(g['bridge'].difference(cave).area<1e-6,'bridge escapes cave')
    require(g['bridge'].intersection(wet).area>.32,'bridge not a grade-separated crossing')
    require(g['bridge'].intersection(g['dry']).area>1,'bridge not part of circulation')
    require(dry.difference(cave).area<1e-6,'dry way passes into rock')
    require(dry.intersection(g['pier']).area<1e-6,'dry route collides with pier')
    require(DRY_LINE.buffer(.36).intersection(g['pier']).area<1e-6,'route clear width obstructed by pier')
    require(DRY_LINE.difference(dry).length<.03 and BRANCH.difference(dry).length<.03,'centerline broken')
    require(dry.intersection(g['river']).area<1e-6,'dry route enters river')
    require(dry.is_connected if hasattr(dry,'is_connected') else dry.geom_type=='Polygon','dry route fragmented')
    require(dry.covers(Point(.65,7)) and dry.covers(Point(14.30,7)),'two-approach path lost')
    require(dry.covers(Point(11.2,3)),'collector unreachable')
    require(g['flood_moderate'].difference(cave).area<1e-6,'flood extent outside cavern')
    require(g['flood_moderate'].intersection(LOW_BENCH).area>12,'moderate flood misses sediment bench')
    require(g['flood_moderate'].intersection(dry.difference(g['bridge'])).area<1e-6,'moderate flood covers dry walkway')
    require(flood_z(7.5,'moderate')<shelf_z(7.5),'moderate flood overtops upper bench')
    require(flood_z(7.5,'severe')>shelf_z(7.5),'extreme flood fails to challenge upper bench')
    return errors

def dpath(geom,scale=52,dx=50,dy=100):
    def ring(r):return 'M'+' L'.join(f'{dx+scale*x:.2f},{dy+scale*y:.2f}' for x,y in r.coords)+' Z'
    def one(p):return ring(p.exterior)+' '+' '.join(ring(h) for h in p.interiors)
    if geom.is_empty:return ''
    if geom.geom_type=='Polygon':return one(geom)
    if hasattr(geom,'geoms'):return ' '.join(one(p) for p in geom.geoms if p.geom_type=='Polygon')
    return ''

def line(pts,scale=52,dx=50,dy=100):
    return 'M'+' L'.join(f'{dx+scale*x:.2f},{dy+scale*y:.2f}' for x,y in pts)

# Exactly the same x=9.55 station, offsets and plan extents are used in the section.
SECTION_X=9.55

def roof_z(y):
    if y<4.25:return 24.70  # carved soffit, leaving host rock above
    if y<5.6:return 24.70+(y-4.25)*.60
    if y<8.9:return 25.510+.65*math.sin((y-5.6)/3.3*math.pi)
    return 25.510-(y-8.9)*.38

def floor_z(y):
    if 2.20<=y<=3.44:return 21.82  # actual box shown in plan
    if 6.45<=y<=7.55 and RILL.intersects(Point(SECTION_X,y)):return 21.55 # water under bridge
    if 4.25<=y<=8.96 and RILL.intersects(Point(SECTION_X,y)):return 22.25-(y-4.25)*.32
    if y<4.25:return 22.76
    if y<7.70:return shelf_z(SECTION_X)
    if y<8.65:return bench_z(SECTION_X)
    return 20.10-.015*SECTION_X

def section_svg():
    # Piecewise floor/ceiling sampled along the precise plan section. Feature
    # transitions are included explicitly so the step does not vanish in sampling.
    ys=sorted(set([1.65,2.19,2.20,3.44,3.45,4.24,4.25,6.44,6.45,7.55,7.56,7.69,7.70,8.64,8.65,8.95,8.96,10.48]+[1.65+i*.04 for i in range(221)]))
    ys=[y for y in ys if 1.65<=y<=10.49]
    sx=lambda y:862+(y-1.4)*37
    sz=lambda z:685-(z-19.5)*71
    roof='M'+' L'.join(f'{sx(y):.1f},{sz(roof_z(y)):.1f}' for y in ys)
    floor='M'+' L'.join(f'{sx(y):.1f},{sz(floor_z(y)):.1f}' for y in ys)
    roof_stone='M'+f'{sx(ys[0]):.1f},175 L{sx(ys[-1]):.1f},175 L'+' L'.join(f'{sx(y):.1f},{sz(roof_z(y)):.1f}' for y in reversed(ys))+' Z'
    water=[]
    for n,level in [('MODERATE',flood_z(SECTION_X)),('SEVERE',flood_z(SECTION_X,'severe'))]:
        water.append(f'<path d="M{sx(7.7):.1f},{sz(level):.1f} H{sx(10.49):.1f}" stroke="#222" stroke-width="1.4" stroke-dasharray="{6 if n=="MODERATE" else 2} 3" fill="none"/>')
    bridge=f'<path d="M{sx(6.45):.1f},{sz(22.92):.1f} H{sx(7.55):.1f}" stroke="black" stroke-width="5"/>'
    waterhouse=f'<path d="M{sx(2.20):.1f},{sz(22.34):.1f} H{sx(3.44):.1f}" stroke="#111" stroke-width="2"/>'
    labels=['BASIN','DRY SHELF','FLOOD BENCH','STREAM']
    return roof,floor,water,bridge,waterhouse,roof_stone

def svg(stage=3):
    g=geometry();err=checks(g)
    if err:raise AssertionError(err)
    natural=g['original'] if stage==1 else g['cave']
    solid=FRAME.difference(natural)
    parts=['<svg xmlns="http://www.w3.org/2000/svg" width="1330" height="835" viewBox="0 0 1330 835">',
    f'<title>011 / The pier and spring / stage {stage}</title>',
    '<defs><pattern id="ink" width="10" height="10" patternUnits="userSpaceOnUse"><path d="M-3,13 L13,-3" stroke="#303030" stroke-width=".65"/></pattern><clipPath id="frame"><rect x="50" y="100" width="780" height="624"/></clipPath></defs>',
    '<rect width="1330" height="835" fill="white"/><text x="50" y="44" font-family="Georgia,serif" font-size="25" font-weight="bold">THE PIER AND SPRING</text>',
    f'<text x="50" y="70" font-family="Georgia,serif" font-size="15">15-metre study / {"unworked rock" if stage==1 else "bank-cut collection and crossings" if stage==2 else "occupied flood envelope"}</text>',
    '<g clip-path="url(#frame)">',f'<path d="{dpath(solid)}" fill="url(#ink)" fill-rule="evenodd"/>',
    f'<path d="{dpath(natural)}" fill="white" stroke="black" stroke-width="2"/>',
    f'<path d="{dpath(g["river"])}" fill="white" stroke="black" stroke-width="1.5"/>']
    if stage==1:
        # Geological contact is drawn only in rock; the seep remains concealed.
        trace=CONTACT.intersection(solid)
        if trace.geom_type=='LineString':parts.append(f'<path d="{line(trace.coords)}" stroke="black" stroke-width="1.5" stroke-dasharray="7 4" fill="none"/>')
    else:
        if stage==3:
            parts.append(f'<path d="{dpath(g["flood_moderate"].difference(g["basin"]))}" fill="#e7e7e7" stroke="#777" stroke-width=".9"/>')
        parts.extend([f'<path d="{dpath(g["rill"])}" fill="white" stroke="#111" stroke-width="1.3"/>',
           f'<path d="{dpath(g["basin"])}" fill="white" stroke="black" stroke-width="3"/>',
           f'<path d="{line(INLET.coords)}" fill="none" stroke="black" stroke-width="1.7"/>',
           f'<path d="{dpath(g["service"])}" fill="white" stroke="black" stroke-width="1"/>',
           f'<path d="{dpath(g["bridge"])}" fill="white" stroke="black" stroke-width="2.5"/>',
           f'<path d="{dpath(DRY_LINE.buffer(.48,cap_style="flat"))}" fill="none" stroke="#777" stroke-width=".9" stroke-dasharray="3 5"/>',
           f'<path d="{line(BRANCH.coords)}" fill="none" stroke="#777" stroke-width="1" stroke-dasharray="2 5"/>',
           # Room lintel/walls, drainage slot, and doorway gap, deliberately off the floor plan's wet channel.
           f'<path d="{line([(8.9,4.25),(9.28,4.25)])}" stroke="black" stroke-width="5"/>',
           f'<path d="{line([(9.78,4.25),(10.68,4.25)])}" stroke="black" stroke-width="5"/>',
           f'<path d="{line([(11.82,4.25),(11.9,4.25)])}" stroke="black" stroke-width="5"/>',
           f'<path d="{line([(8.9,4.25),(8.9,1.65),(11.9,1.65),(11.9,4.25)])}" stroke="black" stroke-width="4" fill="none"/>',
           f'<path d="{line([(SECTION_X,1.35),(SECTION_X,10.8)])}" stroke="#888" stroke-width="1" stroke-dasharray="9 5"/>',
           f'<text x="{50+SECTION_X*52-22:.1f}" y="94" font-size="12" font-family="serif">A</text>',
           f'<text x="{50+SECTION_X*52-22:.1f}" y="745" font-size="12" font-family="serif">A′</text>'])
    parts.extend(['</g>','<path d="M847 89 V752" stroke="#777"/>'])
    if stage>=2:
        roof,floor,waters,bridge,house,roof_stone=section_svg()
        parts.extend(['<text x="865" y="118" font-family="Georgia,serif" font-size="16">SECTION A–A′ / x = 9.55 m</text>',
          '<text x="865" y="140" font-family="serif" font-size="12">plan/section share one geometry station</text>',
          f'<path d="{roof_stone}" fill="url(#ink)" stroke="none"/>',
          f'<path d="{roof}" stroke="black" stroke-width="2.4" fill="none"/>',
          f'<path d="{floor}" stroke="black" stroke-width="2.4" fill="none"/>',bridge,house])
        if stage==3:parts.extend(waters)
        parts.extend(['<text x="870" y="716" font-family="serif" font-size="12">Vertical exaggerated ~1.9×; invented bedrock elevations.</text>',
                      '<text x="870" y="737" font-family="serif" font-size="12">Flood stages are assumed, not measured hydraulics.</text>'])
    else:
        parts.extend(['<text x="866" y="333" font-family="Georgia,serif" font-size="17">UNWORKED BANK</text>',
                      '<text x="866" y="362" font-family="serif" font-size="13">Retained pier; exposed bedding at damp wall.</text>',
                      '<text x="866" y="386" font-family="serif" font-size="13">No house, basin, bridge or overflow channel yet.</text>'])
    parts.extend(['<text x="50" y="769" font-family="Georgia,serif" font-size="14">Stone hatched; dry floor white; grey = moderate flood. Bridge is elevated above the rill.</text>',
                 '<text x="50" y="790" font-family="serif" font-size="12">Original study geometry; local hydrology and section are explicitly modeled assumptions, not a survey.</text>', '</svg>'])
    result='\n'.join(parts)+'\n'
    ET.fromstring(result)
    if '<image' in result:raise ValueError('raster in SVG')
    return result

def report():
    g=geometry()
    return {'accepted_map':False,'errors':checks(g),'area_of_bank_cut_m2':round(g['cut'].difference(g['original']).area,2),
     'basin_counterfactual_loss_m2':round(g['basin'].difference(g['original']).area,2),
     'service_counterfactual_loss_m2':round(g['service'].difference(g['original']).area,2),
     'pier_stone_area_m2':round(g['pier'].intersection(NATURAL).area,2),
     'moderate_inundation_m2':round(g['flood_moderate'].area,2),
     'moderate_freeboard_on_shelf_m':round(shelf_z(7.5)-flood_z(7.5),2),
     'severe_upper_shelf_inundation_depth_m':round(flood_z(7.5,'severe')-shelf_z(7.5),2),
     'normal_route_connected':g['dry'].geom_type=='Polygon',
     'limitations':['Geology and roof heights invented','Water stages are imposed as longitudinal profiles, not solved hydrodynamically','Flood extent is two discrete elevation bands, not interpolated full terrain','Section ceiling is a designed cross-section without geotechnical load test','No claim to a finished dungeon map']}

def generate():
    r=report()
    if r['errors']:raise AssertionError(r['errors'])
    for n in (1,2,3):(HERE/f'stage-{n:02}.svg').write_text(svg(n))
    (HERE/'geometry.json').write_text(json.dumps(r,indent=2,sort_keys=True)+'\n')
    return r
if __name__=='__main__':print(json.dumps(generate(),indent=2))
