"""009: Three geological/occupation alternatives, not a map generator for release.

Run with Python 3.11+ and shapely 2: python build.py
All units are illustrative metres, all elevations on an invented common datum.
"""
from __future__ import annotations
import json
from pathlib import Path
from xml.etree import ElementTree as ET
from shapely.geometry import LineString, Point, box
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
CANVAS = box(0, 0, 60, 38)

SITES = json.loads((HERE / 'sites.json').read_text())


def derived(s):
    river = LineString(s['waterline']).buffer(1.35, cap_style='round', join_style='round')
    pool = Point(s['spring']).buffer(3.05, quad_segs=24)
    water = river.union(pool)
    if 'gravity_branch' in s:
        branch = LineString(s['gravity_branch']).buffer(.52, cap_style='round')
        tank = Point(s['cistern']).buffer(s['cistern_radius'], quad_segs=24)
        overflow = LineString(s['overflow']).buffer(.48, cap_style='round')
        water = unary_union([water, branch, tank, overflow])
    water = water.intersection(CANVAS)
    natural = unary_union([LineString(s['waterline']).buffer(s['river_cavity_width']),
                           pool.buffer(1.0),
                           *[LineString(x).buffer(w) for x, w in s['natural_galleries']]]).intersection(CANVAS)
    # A candidate's human circulation must fit the prior natural void; the
    # constructed bridge crosses an existing chasm, not a new tunnel.
    paths = {name: LineString(coords).buffer(halfwidth, cap_style='flat')
             for name, (coords, halfwidth, elevation) in s['routes'].items()}
    floor = {name: shape.difference(water) for name, shape in paths.items()}
    solid = CANVAS.difference(natural)
    return {'river': river, 'water': water, 'void': natural, 'floor': floor,
            'paths': paths, 'solid': solid}


def check(s, g):
    errors = []
    def valid(test, message):
        if not test: errors.append(message)
    for name in ('water', 'void', 'solid'):
        valid(g[name].is_valid and not g[name].is_empty, name+' invalid')
    valid(g['void'].geom_type == 'Polygon', 'natural void not contiguous')
    valid(g['water'].difference(g['void']).area < .001, 'water lies in solid rock')
    valid(g['solid'].intersection(g['void']).area < .001, 'stone overlaps void')
    for name, geom in g['paths'].items():
        valid(geom.difference(g['void']).area < .001, name+' route excavated outside natural void')
        # A bridge can cross water; ordinary paths must have an accessible dry remnant.
        valid(not g['floor'][name].is_empty, name+' entirely underwater')
    levels = s['bed_levels']
    valid(all(a>b for a,b in zip(levels,levels[1:])), 'stream bed does not descend')
    surface=s['surface_levels']
    valid(len(surface)==len(levels), 'missing water surface node')
    valid(all(a>b for a,b in zip(surface,surface[1:])), 'surface runs uphill')
    valid(all(water>bed for water,bed in zip(surface,levels)), 'stream water below its bed')
    valid(s['source_level']==surface[0] and s['outfall_level']==surface[-1], 'endpoints inconsistent')
    valid(Point(s['spring']).within(g['water']), 'spring not in water')
    valid(g['water'].covers(Point(s['waterline'][-1])), 'outlet not in water')
    valid(g['water'].intersects(CANVAS.boundary), 'outfall stops short of map opening')
    valid(Point(s['collection']).distance(g['water']) <= 2.0, 'collector cannot reach water')
    valid(s['routes'][s['entry']][2] > s['flood_level'], 'entry flooded')
    valid(g['floor'][s['entry']].intersection(g['floor'][s['low_route']]).area > .3, 'collector spur misses dry entry route')
    valid(s['routes'][s['low_route']][2] < s['flood_level'], 'collector not flood-vulnerable')
    if 'gravity_branch' in s:
        valid(all(a>b for a,b in zip(s['branch_bed_levels'],s['branch_bed_levels'][1:])), 'branch bed uphill')
        valid(all(a>b for a,b in zip(s['overflow_levels'],s['overflow_levels'][1:])), 'overflow uphill')
        valid(s['source_level'] > s['cistern_level'] > s['overflow_levels'][0] > s['outfall_level'], 'gravity head order invalid')
        valid(Point(s['cistern']).within(g['water']), 'tank dry')
        valid(Point(s['overflow'][-1]).distance(LineString(s['waterline']))< .001, 'overflow disconnected from river')
        valid(s['overflow_levels'][-1]>s['surface_levels'][3], 'overflow backwater at normal stage')
    if 'bridge' in s:
        b=g['paths'][s['bridge']]
        valid(b.intersection(g['water']).area > 1., 'bridge does not span water')
        valid(s['routes'][s['bridge']][2] > s['flood_level'], 'bridge inundated')
        valid(b.intersection(g['floor'][s['entry']]).area > 1., 'bridge misses entry shelf')
        valid(b.intersection(g['floor'][s['exit']]).area > 1., 'bridge misses far shelf')
    return errors


def path(geom, scale=12.6, ox=30, oy=114):
    def coords(ring):
        pts = [f'{ox + x*scale:.1f},{oy+y*scale:.1f}' for x,y in ring.coords]
        return 'M' + ' L'.join(pts) + ' Z'
    if geom.is_empty: return ''
    if geom.geom_type=='Polygon':
        return coords(geom.exterior)+' '+' '.join(coords(r) for r in geom.interiors)
    if hasattr(geom, 'geoms'):
        return ' '.join(path(x,scale,ox,oy) for x in geom.geoms)
    raise ValueError('Unexpected geometry '+geom.geom_type)


def svg(key, s, g):
    p=[]
    p.append('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1040 710" width="1040" height="710">')
    p.append('<title>009 / '+s['title']+'</title>')
    p.append('<defs><pattern id="stone" patternUnits="userSpaceOnUse" width="9" height="9"><path d="M-2,9 L9,-2 M4,13 L13,4" stroke="#777" stroke-width=".65" fill="none"/></pattern><clipPath id="mapclip"><rect x="30" y="114" width="756" height="478.8"/></clipPath></defs>')
    p.append('<rect width="1040" height="710" fill="white"/>')
    p.append('<style>.major{font:bold 24px Georgia,serif}.sub{font:14px Georgia,serif}.tiny{font:12px Georgia,serif}.rule{stroke:#999;stroke-width:1}.edge{stroke:#101010;stroke-width:2;fill:none}</style>')
    p.append('<text x="30" y="40" class="major">'+s['title']+'</text>')
    p.append('<text x="30" y="65" class="sub">'+s['thesis']+'</text>')
    p.append('<g clip-path="url(#mapclip)">')
    p.append('<path d="'+path(g['solid'])+'" fill="url(#stone)" fill-rule="evenodd" stroke="none"/>')
    p.append('<path d="'+path(g['void'])+'" class="edge"/>')
    p.append('<path d="'+path(g['water'])+'" fill="white" stroke="#111" stroke-width="1.6" stroke-dasharray="4 2"/>')
    for name, geom in g['floor'].items():
        if name == 'bridge':
            # Elevated deck is drawn above water, rather than erasing it from hydrology.
            p.append('<path d="'+path(g['paths'][name])+'" fill="white" stroke="#111" stroke-width="2"/>')
        else:
            p.append('<path d="'+path(geom)+'" fill="none" stroke="#333" stroke-width="1" stroke-dasharray="2 5"/>')
    def pt(t):return (30+t[0]*12.6,114+t[1]*12.6)
    x,y=pt(s['spring']);p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="white" stroke="black" stroke-width="2"/>')
    x,y=pt(s['collection']);p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="black"/>')
    x,y=pt(s['waterline'][-1]);p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" fill="black"/>')
    p.append('</g>')
    p.append('<path d="M802 110 V610" class="rule"/>')
    caption=[('SOURCE','Open circle: natural emergence'),('COLLECTOR','Black dot: working access'),('OUTFALL','End of descending stream'),('LOW STAGE',f"Source {s['source_level']:.2f} m"),('FLOOD',f"Source {s['flood_level']:.2f} m"),('OCCUPATION',s['story'])]
    ypos=137
    for label,detail in caption:
        p.append(f'<text x="820" y="{ypos}" class="tiny" font-weight="bold">{label}</text>')
        ypos+=18
        # Long descriptions intentionally wrap, not overrun the sidebar.
        words=detail.split(); lines=['']
        for word in words:
            if len(lines[-1])+len(word)+1>26:lines.append('')
            lines[-1]=(lines[-1]+' '+word).strip()
        for line in lines:
            p.append(f'<text x="820" y="{ypos}" class="tiny">{line}</text>');ypos+=17
        ypos+=18
    p.append('<path d="M30 628 H156 M30 622 V634 M156 622 V634" class="edge"/>')
    p.append('<text x="30" y="651" class="tiny">10 m / diagram scale; all elevations hypothetical; outlet continues off-map</text>')
    p.append('<text x="30" y="687" class="tiny">Hatched: solid rock. White: natural void. Dotted: intended dry footing. Dashed edge: water. Not a finished map.</text>')
    p.append('</svg>')
    result='\n'.join(p)+'\n'
    ET.fromstring(result)
    assert '<image' not in result
    return result


def generate():
    reports={}
    for key, s in SITES.items():
        g=derived(s)
        errors=check(s,g)
        if errors: raise AssertionError(key+': '+', '.join(errors))
        drawing=svg(key,s,g)
        (HERE/(key+'.svg')).write_text(drawing)
        reports[key]={ 'natural_void_area_m2':round(g['void'].area,2),
            'water_area_m2':round(g['water'].area,2),
            'solid_area_m2':round(g['solid'].area,2),
            'intended_routes':list(s['routes']),
            'head_source_to_outfall_m':round(s['source_level']-s['outfall_level'],2),
            'source_to_collection_m':round(Point(s['spring']).distance(Point(s['collection'])),2),
            'bridge_length_m':round(LineString(s['routes']['bridge'][0]).length,2) if 'bridge' in s else None,
            'hard_gate_errors':errors,
            'entry_floor_above_source_flood_stage_only':s['routes'][s['entry']][2] > s['flood_level'],
            'collector_floor_below_source_flood_stage':s['routes'][s['low_route']][2] < s['flood_level'],
            'unverified': ['portal steps and ramps', 'full flood extent and tailwater', 'rock stability', 'usable clearances', 'water quality'],
            'promote':False}
    keys=list(SITES)
    reports['comparison']={keys[i]+'_vs_'+keys[j]:round(1-derived(SITES[keys[i]])['void'].intersection(derived(SITES[keys[j]])['void']).area / derived(SITES[keys[i]])['void'].union(derived(SITES[keys[j]])['void']).area,3) for i in range(3) for j in range(i+1,3)}
    (HERE/'geometry.json').write_text(json.dumps(reports,indent=2,sort_keys=True)+'\n')
    print(json.dumps(reports,indent=2))
    return reports

if __name__=='__main__': generate()
