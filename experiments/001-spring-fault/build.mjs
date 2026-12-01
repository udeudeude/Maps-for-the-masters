// Experiment 001: architectural stages, not a finished map.
// Run with Node: node build.mjs. No dependencies.
import {writeFileSync} from 'node:fs';
const header='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 620" width="900" height="620"><rect width="900" height="620" fill="white"/>';
const path=(d,w=2)=>'<path d="'+d+'" fill="none" stroke="#111" stroke-width="'+w+'" stroke-linejoin="round" stroke-linecap="round"/>';
const text=(x,y,s,z=14)=>'<text x="'+x+'" y="'+y+'" font-family="serif" font-size="'+z+'" fill="#111">'+s+'</text>';
const water=(d)=>'<path d="'+d+'" fill="none" stroke="#111" stroke-width="1.1" stroke-dasharray="2 5"/>';
const fault=()=>path('M 170 40 Q 200 112 184 180 T 204 306 Q 190 364 225 440 T 233 580',1.2)+path('M 184 45 Q 217 118 201 177 T 220 306 Q 206 362 241 437 T 249 570',.7);
const cave=()=>path('M 197 192 Q 234 157 283 168 Q 316 147 350 173 Q 396 169 414 211 Q 456 233 431 274 Q 443 308 409 335 Q 379 366 338 347 Q 297 365 266 334 Q 226 337 208 304 Q 175 271 197 240 Q 181 212 197 192');
const spring=()=>path('M 286 231 Q 316 210 339 236 Q 350 260 326 275 Q 300 283 281 263 Q 272 244 286 231')+water('M 309 253 Q 335 279 364 305 Q 397 341 424 379 Q 456 420 490 468 Q 512 499 541 560');
const bank=()=>path('M 357 306 Q 397 349 419 385 Q 447 425 476 473 Q 506 519 530 565',1)+path('M 371 299 Q 409 343 433 379 Q 464 418 491 464 Q 519 509 550 558',1);
const first=()=>path('M 207 252 L 155 252 L 155 221 L 106 221 L 106 286 L 155 286 L 155 277 L 206 277')+path('M 106 221 L 94 221 M 106 286 L 94 286')+path('M 155 252 L 155 277')+path('M 224 276 L 246 276 M 224 290 L 246 290')+path('M 246 276 L 246 290')+path('M 236 276 L 236 290',.8)+text(68,317,'EARLY ACCESS',12);
const enclosure=()=>path('M 242 183 L 242 117 L 369 117 L 369 180')+path('M 255 117 L 255 100 L 356 100 L 356 117',1)+path('M 284 117 L 284 100 M 329 117 L 329 100',1)+text(263,91,'WATER HOUSE',12);
const late=()=>path('M 371 178 L 371 118 L 469 118 L 469 164 L 534 164 L 534 245 L 450 245')+path('M 469 164 L 469 148 M 534 164 L 550 164 M 534 245 L 550 245')+path('M 534 191 L 583 191 L 583 362 L 444 362')+path('M 583 362 L 583 414 L 496 414')+path('M 496 414 L 496 445 L 482 445 L 482 414')+path('M 498 393 L 582 393',.8)+path('M 515 394 L 515 413 M 530 394 L 530 413 M 545 394 L 545 413 M 560 394 L 560 413',.8)+text(590,283,'LATER DRY ROUTE',12);
const bridge=()=>path('M 416 371 L 455 348 M 425 387 L 464 364')+path('M 422 369 L 432 384 M 433 363 L 442 377 M 444 357 L 453 371',.8);
const collapsed=()=>path('M 150 252 L 166 248 L 174 256 L 181 251 M 150 277 L 161 281 L 172 275 L 182 282',1.4)+path('M 160 259 l 5 5 l -4 4 M 176 267 l 6 -3 l 4 6',.8);
const stages=[
{file:'stage-01-natural.svg',name:'01 / FAULT AND SPRING',extra:''},
{file:'stage-02-water-house.svg',name:'02 / ENCLOSURE AND APPROACH',extra:first()+enclosure()},
{file:'stage-03-flood-adaptation.svg',name:'03 / FLOOD AND ALTERNATIVE ROUTE',extra:first()+enclosure()+late()+bridge()+collapsed()}
];
for(const s of stages){let svg=header+text(48,44,'THE SPRING AND THE FAULT',22)+text(48,67,s.name,13)+fault()+cave()+spring()+bank()+s.extra+text(60,583,'Architectural study / contour only / no stone hatching',12)+'</svg>';writeFileSync(s.file,svg);}
