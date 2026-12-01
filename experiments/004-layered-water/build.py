"""Experiment 004: layered water, bridge, and exact pedestrian connections.
Run `python build.py` from this directory. Requires Shapely 2.
Units: 1 drawing unit = 0.25 metres. NOT a finished map.
"""
from pathlib import Path
from xml.etree import ElementTree
import json
from shapely.geometry import Polygon, LineString, Point
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
U = 0.25
ROOMS = {
    'entrance': Polygon([(54,278),(107,278),(107,308),(54,308)]),
    'old_approach': Polygon([(102,280),(210,280),(210,304),(102,304)]),
    'spring_cave': Polygon([(185,249),(202,223),(234,204),(260,211),(283,193),(313,204),(336,220),(355,253),(346,283),(324,305),(294,312),(267,300),(242,321),(214,308),(193,287)]),
    'ritual_ledge': Polygon([(252,184),(272,162),(314,162),(341,184),(329,216),(311,210),(282,200)]),
    'old_stair': Polygon([(300,165),(321,151),(342,124),(359,131),(335,164),(316,181)]),
    'upper_walk': Polygon([(338,119),(439,119),(439,141),(338,141)]),
    'dry_gallery': Polygon([(424,125),(451,125),(451,275),(424,275)]),
    'lower_path': Polygon([(438,265),(460,265),(460,392),(438,392)]),
    'east_approach': Polygon([(375,294),(447,294),(447,312),(375,312)]),
    'downstream_exit': Polygon([(442,383),(535,383),(535,405),(442,405)]),
}
BRIDGE = Polygon([(315,294),(385,294),(385,312),(315,312)])
# All elevations are hypothesized survey data, not inferred from screen position.
STATIONS = [(311,259,18.00),(331,281,17.80),(352,298,17.60),
            (371,324,17.38),(393,354,17.15),(414,384,16.94),
            (436,416,16.70),(455,458,16.44),(484,503,16.16),(513,544,15.88)]
STREAM = LineString([(x,y) for x,y,_ in STATIONS])
# Water geometry and its graphic centerline share the same source coordinates.
WATER = STREAM.buffer(8, cap_style=2, join_style=1).union(Point(305,250).buffer(11))
DECK_ELEVATION = 19.0
LINKS = [('entrance','old_approach'),('old_approach','spring_cave'),
         ('spring_cave','ritual_ledge'),('ritual_ledge','old_stair'),
         ('old_stair','upper_walk'),('upper_walk','dry_gallery'),
         ('dry_gallery','lower_path'),('lower_path','downstream_exit'),
         ('lower_path','east_approach'),('east_approach','bridge'),
         ('bridge','spring_cave')]
STAGES = {
    1: ['spring_cave'],
    2: ['spring_cave','entrance','old_approach','ritual_ledge'],
    3: list(ROOMS) + ['bridge'],
}

def surfaces(stage=3, bridge=True, water=WATER):
    names = [n for n in STAGES[stage] if n != 'bridge']
    dry = {n: ROOMS[n].difference(water) for n in names}
    deck = BRIDGE if stage==3 and bridge else Polygon()
    return dry, deck

def check(stage=3, bridge=True, water=WATER, stream=STREAM, deck_z=DECK_ELEVATION):
    assert water.is_valid and water.area > 0
    assert stream.difference(water).length < 1e-7, 'Drawn stream leaves water polygon'
    assert water.contains(Point(305,250)), 'Spring pool is not water'
    for (x1,y1,z1),(x2,y2,z2) in zip(STATIONS,STATIONS[1:]):
        length = Point(x1,y1).distance(Point(x2,y2)) * U
        slope = (z1-z2) / length
        assert 0.002 <= slope <= 0.12, f'Non-downhill or implausible stream segment: {slope:.4f}'
    dry, deck = surfaces(stage,bridge,water)
    for name, surface in dry.items():
        assert surface.is_valid and not surface.is_empty, name
        assert surface.geom_type=='Polygon', f'Water splits {name} into isolated regions'
        assert surface.intersection(water).area < 1e-7, f'Wet floor: {name}'
    if stage != 3:
        return {'stage':stage,'dry_area':round(unary_union(list(dry.values())).area,2)}
    assert not deck.is_empty, 'Crossing requires an explicit bridge deck'
    assert deck.is_valid and deck.intersection(water).area > 250, 'Bridge fails to cross actual water'
    assert stream.intersection(deck).length > 15, 'River does not pass beneath bridge'
    assert ROOMS['east_approach'].intersection(water).area < 1e-7, 'East abutment is wet'
    assert deck_z - max(z for x,y,z in STATIONS if 281<=y<=324) >= 1.2 - 1e-8, 'Unsafe water clearance'
    navigate = dict(dry,bridge=deck)
    expected = {frozenset(pair) for pair in LINKS}
    # Every advertised portal accommodates a diameter-3 drawing-unit disk.
    for a,b in LINKS:
        portal = navigate[a].intersection(navigate[b])
        assert not portal.buffer(-1.5).is_empty, f'Blocked or narrow portal: {a} / {b}'
    for i,a in enumerate(navigate):
        for b in list(navigate)[i+1:]:
            if navigate[a].intersection(navigate[b]).area > 1:
                assert frozenset((a,b)) in expected, f'Unlisted dry shortcut: {a} / {b}'
    seen={'spring_cave'}; pending=['spring_cave']
    while pending:
        a=pending.pop()
        for x,y in LINKS:
            b = y if x==a else x if y==a else None
            if b and b not in seen: seen.add(b);pending.append(b)
    assert seen==set(navigate), 'Disconnected documented network'
    assert len(LINKS)-len(navigate)+1==1, 'Expected exactly one alternative route'
    # A different build without the deck must not claim a dry trans-river crossing.
    no_bridge = dict(dry)
    assert not no_bridge['spring_cave'].intersects(no_bridge['east_approach']), 'False dry crossing'
    return {'stage':stage,'dry_area':round(unary_union(list(dry.values())).area,2),
            'submerged_deck_area':round(deck.intersection(water).area,2),
            'wet_floor_area':0.0,'portal_count':len(LINKS),'independent_cycles':1,
            'river_length_m':round(STREAM.length*U,2),
            'water_area':round(water.area,2)}

def path(geom):
    if geom.is_empty:return ''
    if geom.geom_type == 'Polygon':
        def ring(points):return 'M '+' L '.join(f'{x:.2f},{y:.2f}' for x,y in points)+' Z'
        return ring(geom.exterior.coords)+' '+ ' '.join(ring(h.coords) for h in geom.interiors)
    if geom.geom_type in ('LineString','LinearRing'):
        return 'M '+' L '.join(f'{x:.2f},{y:.2f}' for x,y in geom.coords)
    return ' '.join(path(part) for part in geom.geoms)

def svg(stage):
    dry, deck = surfaces(stage)
    walk=unary_union(list(dry.values()))
    # Only water exposed at the surface is shown; water beneath the bridge remains in WATER.
    exposed = WATER.difference(deck)
    def elt(g, attrs):return f'<path d="{path(g)}" {attrs}/>'
    out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 590" width="900" height="885">',
         '<rect width="600" height="590" fill="white"/>',
         '<text x="45" y="42" font-family="serif" font-size="18">THE SPRING AND THE FAULT</text>',
         f'<text x="45" y="61" font-family="serif" font-size="11">STAGE {stage} / WATER AND CROSSING STUDY</text>',
         '<path d="M180 80 Q200 150 181 212 T194 350 Q188 440 216 532" fill="none" stroke="black" stroke-width="0.8" stroke-dasharray="10 5 2 5"/>',
         elt(walk,'fill="white" stroke="black" stroke-width="2.2" stroke-linejoin="round"'),
         elt(exposed,'fill="white" stroke="black" stroke-width="1.4" stroke-linejoin="round"')]
    # Centerline is derived from exactly the same stream geometry as the water polygon.
    visible_stream=STREAM.difference(deck)
    out.append(elt(visible_stream,'fill="none" stroke="black" stroke-width="0.8" stroke-dasharray="2 5"'))
    if stage==3:
        out.append(elt(deck,'fill="white" stroke="black" stroke-width="2"'))
        for x in range(319,382,7):
            seam=LineString([(x,294),(x,312)]).intersection(deck)
            out.append(elt(seam,'fill="none" stroke="black" stroke-width="0.65"'))
        out.append('<text x="465" y="222" font-family="serif" font-size="11">UPPER WALK</text>')
        out.append('<text x="455" y="430" font-family="serif" font-size="11">LOWER EXIT</text>')
    out.append('<text x="45" y="573" font-family="serif" font-size="10">Schematic: dry floor / water / raised deck. 1 unit = 0.25 m.</text>')
    out.append('</svg>')
    result='\n'.join(out)+'\n';ElementTree.fromstring(result)
    return result

def build():
    checks=[]
    for n in STAGES:
        checks.append(check(n))
        (HERE / f'stage-{n:02d}.svg').write_text(svg(n),encoding='utf-8')
    details={'experiment':'004-layered-water','status':'technical prototype only',
             'water_surface':'impenetrable at grade','bridge':'separate deck over water',
             'deck_elevation_m':DECK_ELEVATION,'flow_stations_xyz':STATIONS,'checks':checks}
    (HERE / 'geometry.json').write_text(json.dumps(details,indent=2)+'\n',encoding='utf-8')
    return details

if __name__=='__main__':
    print(json.dumps(build()['checks'],indent=2))
