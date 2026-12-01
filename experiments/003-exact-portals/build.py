from pathlib import Path
from shapely.geometry import Polygon, LineString, Point
from shapely.ops import unary_union
import math, xml.etree.ElementTree as ET

OUT=Path(__file__).parent
# All coordinates are in drawing units; 1 unit = 0.25 meters.
# Edges are explicit traversable connections; geometric overlap must confirm them.
rooms={
 'entrance':Polygon([(54,278),(107,278),(107,308),(54,308)]),
 'old_approach':Polygon([(102,280),(210,280),(210,304),(102,304)]),
 'spring_cave':Polygon([(185,249),(202,223),(234,204),(260,211),(283,193),(313,204),(336,220),(355,253),(346,283),(324,305),(294,312),(267,300),(242,321),(214,308),(193,287)]),
 'ritual_ledge':Polygon([(252,184),(272,162),(314,162),(341,184),(329,216),(311,210),(282,200)]),
 'old_stair':Polygon([(300,165),(321,151),(342,124),(359,131),(335,164),(316,181)]),
 'upper_walk':Polygon([(338,119),(439,119),(439,141),(338,141)]),
 'dry_gallery':Polygon([(424,125),(451,125),(451,275),(424,275)]),
 'bridge':Polygon([(335,261),(433,261),(433,279),(335,279)]),
 'drain':Polygon([(315,285),(342,290),(368,313),(384,341),(400,359),(411,390),(432,419),(448,460),(466,494),(493,522),(511,549),(526,550),(508,515),(483,481),(465,450),(449,410),(427,376),(413,348),(392,323),(373,295),(342,270)]),
 'lower_path':Polygon([(438,265),(460,265),(460,392),(438,392)]),
 'downstream_exit':Polygon([(442,383),(535,383),(535,405),(442,405)]),
}
# stage 1 geological cave and drain; stage 2 first construction; stage 3 later bypass
stages={1:['spring_cave'],2:['spring_cave','entrance','old_approach','ritual_ledge'],3:[name for name in rooms if name!='drain']}
links2=[('entrance','old_approach'),('old_approach','spring_cave'),('spring_cave','ritual_ledge')]
links3=links2+[('ritual_ledge','old_stair'),('old_stair','upper_walk'),('upper_walk','dry_gallery'),('dry_gallery','bridge'),('bridge','spring_cave'),('dry_gallery','lower_path'),('lower_path','downstream_exit')]
# floor-space geometric connectivity is the primary gate; water is not a walkable edge.

def path_of(poly):
 def ring(coords):return 'M '+' L '.join(f'{x:.1f},{y:.1f}' for x,y in coords)+' Z'
 if poly.geom_type=='Polygon':return ring(poly.exterior.coords)+''.join(' '+ring(r.coords) for r in poly.interiors)
 return ' '.join(path_of(g) for g in poly.geoms)

def test():
 assert all(p.is_valid and p.area>0 for p in rooms.values())
 assert rooms['spring_cave'].intersects(rooms['drain'])
 for a,b in links3:
  overlap=rooms[a].intersection(rooms[b])
  assert overlap.area>1, f'No portal overlap: {a} {b} ({overlap.area})'
 # Require a minimum 0.75 m wide interior portal (1 drawing unit = 0.25 m).
 # Intersection area alone admits hairline overlaps through solid stone.
 for a,b in links3:
  portal=rooms[a].intersection(rooms[b])
  assert not portal.buffer(-1.5).is_empty, f'Portal narrower than 3 units: {a} - {b}'
 # Detect unintended adjacency, which an abstract graph would omit.
 walkable=[n for n in rooms if n!='drain']
 intended={frozenset(x) for x in links3}
 for i,a in enumerate(walkable):
  for b in walkable[i+1:]:
   if rooms[a].intersection(rooms[b]).area>1:
    assert frozenset((a,b)) in intended, f'Undocumented adjacency: {a} - {b}'
 # An alternative route around the sanctuary requires a graph cycle.
 nodes={x for edge in links3 for x in edge}; parent={x:x for x in nodes}
 def root(x):
  while parent[x]!=x:x=parent[x]
  return x
 cycles=0
 for a,b in links3:
  ra,rb=root(a),root(b)
  if ra==rb:cycles+=1
  else:parent[ra]=rb
 assert cycles>=1, 'No alternative circulation loop'
 # Drainage is downhill, monotonically in the positive y direction.
 drain_y=[285,290,313,341,359,390,419,460,494,522,549]
 assert all(b>=a for a,b in zip(drain_y,drain_y[1:]))
 return cycles

def svg(stage):
 active=stages[stage]; floor=unary_union([rooms[n] for n in active])
 # Buffered contours simulate excavation edge; no cross-hatching yet.
 v=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 590" width="900" height="885">',
 '<rect width="600" height="590" fill="white"/>',
 '<text x="45" y="42" font-size="19" font-family="serif">THE SPRING AND THE FAULT</text>',
 f'<text x="45" y="61" font-size="11" font-family="serif">STAGE {stage} / ARCHITECTURAL CONTOURS</text>',
 '<path d="M 180,80 Q 200,150 181,212 T 194,350 Q 188,440 216,532" fill="none" stroke="black" stroke-width="1" stroke-dasharray="12 5 3 5"/>',
 f'<path d="{path_of(floor)}" fill="white" stroke="black" stroke-width="2.3" stroke-linejoin="round"/>']
 # Geological fault is shown outside the excavation, never as a wall.
 spring=Point(305,250).buffer(11,resolution=30)
 v.append(f'<path d="{path_of(spring)}" fill="white" stroke="black" stroke-width="1"/>')
 v.append('<path d="M 304,250 Q 337,291 370,316 Q 403,355 424,391 Q 464,465 511,541" fill="none" stroke="black" stroke-width="1.2" stroke-dasharray="3 4"/>')
 if stage>=2:
  v.append('<path d="M 115,280 L 115,304 M 130,280 L 130,304 M 145,280 L 145,304" stroke="black" stroke-width="0.7"/>')
 if stage==3:
  for x in range(350,424,9):v.append(f'<path d="M {x},261 L {x},279" stroke="black" stroke-width="0.65"/>')
  v.append('<text x="465" y="200" font-size="11" font-family="serif">DRY BYPASS</text>')
  v.append('<text x="455" y="430" font-size="11" font-family="serif">LOWER EXIT</text>')
 v.append('<text x="45" y="575" font-size="10" font-family="serif">Contour study; no hatching. Coordinates: 0.25 m per unit.</text>')
 v.append('</svg>');return '\n'.join(v)

if __name__=='__main__':
 print('Validated cycles:',test())
 for n in stages:
  s=svg(n); ET.fromstring(s)
  p=OUT/f'stage-{n:02d}.svg';p.write_text(s)
  print(p.name,len(s))
