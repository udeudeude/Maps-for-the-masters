"""Experiment 005: spring ledge and flood-driven adaptation. Python 3.11+, Shapely 2.x.

A *local* architectural test, not a finished map or a cave survey.
One drawing unit = 0.25 m. Elevations are explicitly hypothetical.
Run python build.py in this directory, or python -m unittest -v.
"""
from pathlib import Path
from xml.etree import ElementTree
import json
from shapely.geometry import Point, Polygon, LineString
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
UNIT_METRES = 0.25
CLEARANCE_RADIUS = 3.0  # 1.5 m minimum walkway diameter in this abstract plan

# A compact, asymmetric cave with a western approach, resistant northern seam,
# and a southeastern water outlet. The irregular contour is authored, not surveyed.
CAVE = Polygon([(171,288),(173,270),(186,255),(183,244),(203,225),
    (214,224),(221,204),(247,194),(262,180),(291,187),(307,201),
    (326,196),(340,212),(342,231),(356,245),(348,262),(362,279),
    (350,297),(331,308),(313,309),(290,320),(271,307),(254,313),
    (239,331),(212,317),(192,313),(181,298)])
FAULT = LineString([(259,171),(274,207),(296,231),(307,251),(331,291)])
STRATUM = LineString([(206,223),(240,206),(269,207),(295,224),(314,239)])
POOL = Point(307,251).buffer(13,resolution=24)
# Level stations are hypothetical, not inferred from screen orientation.
STATIONS = [(307,251,18.00),(323,272,17.81),(339,293,17.62),
            (357,318,17.42),(377,340,17.22),(398,367,17.00),
            (421,400,16.74)]
STREAM = LineString([(x,y) for x,y,_ in STATIONS])
WATER = POOL.union(STREAM.buffer(6,cap_style=2,join_style=1))
# Flood envelope is a planimetric test scenario, not calibrated hydrology.
FLOOD = WATER.buffer(12,join_style=1)
# Nominal altitudes in metres: same stage rise at each stream station preserves grade.
FLOOD_RISE_M = 1.15
LOW_LIP_Z_M = 18.45
SHELF_Z_M = 20.20
FLOOD_STATIONS = [(x,y,z+FLOOD_RISE_M) for x,y,z in STATIONS]
ENTRANCE = LineString([(107,287),(165,287),(188,286)]).buffer(8,cap_style=2)
# Stage 2: an early, low walkway reaches the water-collection lip.
OLD_WALK = LineString([(184,287),(213,282),(242,272),(273,257),
                       (291,244)]).buffer(8,cap_style=2,join_style=1)
LOW_LIP = CAVE.intersection(Point(287,250).buffer(15)).difference(WATER)
# Stage 3: a resistant bedrock seam supplies a high, flood-safe walking line;
# the place of collection is its local widening, NOT an appended chamber.
HIGH_TRACE = LineString([(182,284),(190,255),(210,233),(242,216),
                         (267,217),(284,227)])
HIGH_WALK = HIGH_TRACE.buffer(8,cap_style=2,join_style=1).intersection(CAVE.union(ENTRANCE))
SHELF = CAVE.intersection(STRATUM.buffer(10)).intersection(Point(282,228).buffer(34))
SAFE_SHELF = SHELF.difference(FLOOD)

ENTRY_POINT=(120,287)
OLD_COLLECTOR=(285,250)
HIGH_COLLECTOR=(280,227)

def polygons(geometry):
    if geometry.is_empty: return []
    if geometry.geom_type == 'Polygon': return [geometry]
    return [p for g in geometry.geoms for p in polygons(g)]

def traversable(surface, start, destination, radius=CLEARANCE_RADIUS):
    """Both landmarks must lie in the same *eroded* connected component.

    Buffer(-radius) enforces the full-route minimum diameter, not merely
    a local portal overlap; the test is conservative near sharp turns.
    """
    return any(p.covers(Point(*start)) and p.covers(Point(*destination))
               for p in polygons(surface.buffer(-radius)))

def old_normal():
    return unary_union([ENTRANCE,OLD_WALK,LOW_LIP]).difference(WATER)

def old_flood():
    return old_normal().difference(FLOOD)

def high_flood(walk=HIGH_WALK, shelf=SAFE_SHELF):
    return unary_union([ENTRANCE,walk,shelf]).difference(FLOOD)

def check():
    shapes=[CAVE,POOL,WATER,FLOOD,ENTRANCE,OLD_WALK,LOW_LIP,HIGH_WALK,SAFE_SHELF]
    assert all(g.is_valid and not g.is_empty for g in shapes)
    assert POOL.centroid.distance(FAULT) < 5, 'Pool detached from geological fault'
    assert STREAM.difference(WATER).length < 1e-7, 'Stream centerline leaves water'
    grades=[]
    for (x,y,z),(xx,yy,zz) in zip(STATIONS,STATIONS[1:]):
        grade=(z-zz)/(Point(x,y).distance(Point(xx,yy))*UNIT_METRES)
        assert 0.001 < grade < 0.12, 'Unphysical water grade'
        grades.append(grade)
    assert STATIONS[0][2] < LOW_LIP_Z_M < FLOOD_STATIONS[0][2], 'Low lip not flood-sensitive'
    assert SHELF_Z_M > FLOOD_STATIONS[0][2] + 0.5, 'High collector below flood safety margin'
    assert all(a[2] > b[2] for a,b in zip(FLOOD_STATIONS,FLOOD_STATIONS[1:])), 'Flood slope reverses'
    assert HIGH_WALK.difference(CAVE.union(ENTRANCE)).area < 1e-7
    assert HIGH_WALK.intersection(FLOOD).area < 1e-7, 'High route touches flood'
    assert SAFE_SHELF.intersection(FLOOD).area < 1e-7
    assert old_normal().intersection(WATER).area < 1e-7
    assert old_flood().intersection(FLOOD).area < 1e-7
    assert high_flood().intersection(FLOOD).area < 1e-7
    assert traversable(old_normal(),ENTRY_POINT,OLD_COLLECTOR), 'Old approach not usable at normal water'
    assert not traversable(old_flood(),ENTRY_POINT,OLD_COLLECTOR), 'Flood failed to close low collector'
    assert traversable(high_flood(),ENTRY_POINT,HIGH_COLLECTOR), 'No flood-safe collector route'
    assert not traversable(high_flood(walk=Polygon()),ENTRY_POINT,HIGH_COLLECTOR), 'Shelf floats without access'
    return {'old_normal_reachable':True,'old_flood_reachable':False,
       'new_high_route_flood_reachable':True,'minimum_dry_width_m':2*CLEARANCE_RADIUS*UNIT_METRES,
       'old_water_overlap':round(OLD_WALK.intersection(WATER).area,2),
       'old_flood_overlap':round(OLD_WALK.intersection(FLOOD).area,2),
       'high_flood_overlap':round(HIGH_WALK.intersection(FLOOD).area,2),
       'high_safe_shelf_area':round(SAFE_SHELF.area,2),
       'largest_terrain_grade':round(max(grades),4),
       'cave_area':round(CAVE.area,2),'river_length_m':round(STREAM.length*UNIT_METRES,2),
       'low_lip_elevation_m':LOW_LIP_Z_M,'high_shelf_elevation_m':SHELF_Z_M,
       'normal_source_level_m':STATIONS[0][2], 'flood_source_level_m':FLOOD_STATIONS[0][2]}

def svg_path(geometry):
    # Simplify ONLY the drawn contours; topology tests always use exact surfaces.
    geometry = geometry.simplify(0.45, preserve_topology=True)
    if geometry.is_empty: return ''
    if geometry.geom_type=='Polygon':
        def ring(coordinates):return 'M '+' L '.join(f'{x:.2f},{y:.2f}' for x,y in coordinates)+' Z'
        return ' '.join([ring(geometry.exterior.coords)]+[ring(h.coords) for h in geometry.interiors])
    if geometry.geom_type in ['LineString','LinearRing']:
        return 'M '+' L '.join(f'{x:.2f},{y:.2f}' for x,y in geometry.coords)
    return ' '.join(svg_path(g) for g in geometry.geoms)

def svg(stage):
    assert stage in (1,2,3)
    out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="65 120 450 350" width="900" height="700">',
       '<rect x="65" y="120" width="450" height="350" fill="white"/>',
       '<text x="79" y="145" font-family="serif" font-size="13">THE SPRING AND THE FAULT / 005</text>',
       f'<text x="79" y="159" font-family="serif" font-size="8">STAGE {stage} / LOCAL COLLECTION STUDY</text>']
    def draw(g,stroke='black',width=1.2,dash=None):
        attrs=f'fill="none" stroke="{stroke}" stroke-width="{width}"'
        if dash: attrs+=f' stroke-dasharray="{dash}"'
        out.append(f'<path d="{svg_path(g)}" {attrs}/>')
    draw(CAVE, width=2.1)
    draw(FAULT, width=.8,dash='7 4 1 4')
    draw(STRATUM, width=.7,dash='3 3')
    draw(WATER,width=1.5)
    draw(STREAM,width=.7,dash='1 3')
    if stage==2:
        draw(old_normal(),width=1.8)
        out.append('<circle cx="285" cy="250" r="2" fill="black"/>')
    if stage==3:
        # The former low approach is shown dotted where dry, not falsely open through flood.
        draw(old_flood(),width=.8,dash='2 3')
        draw(FLOOD,width=1.0,dash='4 5')
        draw(high_flood(),width=2.1)
        draw(SAFE_SHELF,width=.8)
        out.append('<circle cx="280" cy="227" r="2" fill="black"/>')
        out.append('<text x="211" y="185" font-family="serif" font-size="8">RESISTANT LEDGE</text>')
        out.append('<text x="366" y="320" font-family="serif" font-size="8">FLOOD ENVELOPE</text>')
    out.append('<text x="80" y="448" font-family="serif" font-size="8">Contours only; hypothetical elevation; no stone texture</text>')
    out.append('</svg>')
    rendered='\n'.join(out)+'\n';ElementTree.fromstring(rendered)
    return rendered

def build():
    report={'experiment':'005-collector-ledge','status':'technical and spatial hypothesis, not approved art',
            'datum':'hypothetical','units':'drawing unit = 0.25 metres','checks':check()}
    for stage in (1,2,3):
        (HERE/f'stage-{stage:02d}.svg').write_text(svg(stage),encoding='utf-8')
    (HERE/'geometry.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    return report

if __name__=='__main__':
    print(json.dumps(build(),indent=2))
