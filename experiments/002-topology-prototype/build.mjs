// Experiment 002: reproducible, self-testing SVG architectural schematic.
// Run: node build.mjs  (Node 20+; no dependencies)
import {writeFileSync} from 'node:fs';
import assert from 'node:assert/strict';
const shapes={
 entrance:[54,278,107,308], approach:[102,280,194,304],
 cave:[185,193,355,321], ledge:[252,162,341,216],
 stair:[300,124,359,181], upper:[338,119,439,141],
 gallery:[424,125,451,275], bridge:[335,261,445,279],
 lower:[438,265,460,392], exit:[442,383,535,405]
};
const edges=[['entrance','approach'],['approach','cave'],['cave','ledge'],['ledge','stair'],['stair','upper'],['upper','gallery'],['gallery','bridge'],['bridge','cave'],['gallery','lower'],['lower','exit']];
function overlap(a,b){const x=shapes[a],y=shapes[b];return Math.max(0,Math.min(x[2],y[2])-Math.max(x[0],y[0]))*Math.max(0,Math.min(x[3],y[3])-Math.max(x[1],y[1]));}
for(const [a,b] of edges)assert(overlap(a,b)>0,'Disconnected: '+a+' / '+b);
const adj=Object.fromEntries(Object.keys(shapes).map(x=>[x,[]]));for(const [a,b] of edges){adj[a].push(b);adj[b].push(a);}
const seen=new Set();function walk(x){if(seen.has(x))return;seen.add(x);for(const y of adj[x])walk(y);}walk('entrance');assert.equal(seen.size,Object.keys(shapes).length);
assert(edges.length>=Object.keys(shapes).length,'No loop');
const stages=[['cave'],['cave','entrance','approach','ledge'],Object.keys(shapes)];
function svg(names,n){let s='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 590"><rect width="600" height="590" fill="white"/><text x="40" y="40" font-family="serif" font-size="20">Spring and Fault: Stage '+n+'</text>';
for(const name of names){const [x1,y1,x2,y2]=shapes[name];s+='<rect x="'+x1+'" y="'+y1+'" width="'+(x2-x1)+'" height="'+(y2-y1)+'" fill="white" stroke="black" stroke-width="1.5"/>';}
s+='<path d="M305 250 Q370 310 400 360 T510 550" fill="none" stroke="black" stroke-dasharray="3 4"/>';return s+'</svg>';}
stages.forEach((names,i)=>writeFileSync('stage-'+String(i+1).padStart(2,'0')+'.svg',svg(names,i+1)));
console.log('PASS: '+edges.length+' geometric overlaps, '+seen.size+' reachable regions, cycle present; stages written.');
// Limitation: rectangular bounding regions are topology proxies, NOT a finished architectural plan.
// This test cannot prove walkable clearance, geological plausibility, or coherent wall contours.
