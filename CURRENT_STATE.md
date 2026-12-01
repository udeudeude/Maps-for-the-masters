# Current state

Updated: 2026-12-01
**Status: experiment 006 produced a coherent geometric water-lift relation, but the architectural/cartographic map remains rejected. No map promoted.**

## This development increment

1. Read PROJECT.md, evaluation/PROTOCOL.md, the existing handoff, experiment 005 README, generator, tests, verification and separate judges' review.
2. Researched traditional screw pumps in the [Food and Agriculture Organization water-lifting manual](https://www.fao.org/4/ah810e/ah810e06.htm). Recorded the implications for angles, operator staffing, water-level changes and support in [research/004-screw-lift-and-stage-variation.md](research/004-screw-lift-and-stage-variation.md).
3. Built [experiment 006](experiments/006-screw-waterhouse/), importing rather than editing experiment 005's cave and navigable surfaces. Its algorithm derives an accessible dry landing from the erosion-tested shelf and derives an inlet inside the existing spring pool. It models an inclined screw that lifts water without pretending the machine is walkable ground.
4. Added a vertical section using equal horizontal and elevation scales and stage-by-stage SVG generation. The third-stage SVG is committed.
5. **Thirteen regression tests passed locally**, including damaged route, vanished floor, dry intake, steep screw, flood-submerged outlet, and moving source pool.
6. Generated and parsed all three stages, rendered them locally with CairoSVG for visual inspection.
7. Verified GitHub read-back blob hashes exactly match the locally tested files: [verification and limits](experiments/006-screw-waterhouse/VERIFICATION.md). A new GitHub Actions workflow is committed to test canonical-source checkout and compare regenerated SVG and JSON bytes. **Its actual run result has not yet been confirmed.**

## Geometric findings

- Available entrance-connected worksite at 1.5 m minimum dry route width.
- Machine endpoints derive from the spring and ledge; no appended hallway or arbitrary water pickup point.
- 4.311 m horizontal run; 2.400 m lift; 4.934 m screw axis; 29.106-degree incline.
- Intake 17.85 m, normal water 18.00 m, high water 19.15 m, discharge 20.25 m.
- 1.10 m discharge freeboard above the modeled flood, but source-stage variation increases intake submergence to 1.30 m.

## The key rejection

The drawing and section fix 005's nonfunctional *distance-to-water* problem at a schematic geometric level. They **do not establish a working flood-stage pump**. FAO warns that screw pumps accommodate source-water changes poorly, and says a traditional screw lifting more than 0.6 m requires two operators. A 1.5 m-wide accessible approach is not proof of a feasible two-person machine installation. Bearings, casing, maintenance, support stone, discharge trough, storage/overflow, and stratigraphic design remain unspecified. The map's linework is still a cramped technical diagram, not convincing cartography.

Separate reviews: [Logos and Alexander critique of 006](experiments/006-screw-waterhouse/EVALUATION.md).

## Next work: experiment 007

**Test what would make the place physically and architecturally real.**

1. Verify the GitHub Actions run against the actual repository source, or report its specific status. Do not repeatedly trigger known-broken checks.
2. Model a two-person operating bay at the dry outlet, with actual clearance envelopes for workers, crank and repairs; let the excavation respond to that footprint rather than drawing another arbitrary room.
3. Evaluate fixed screw versus a hand-operated suction pump or adjustable intake under the stipulated 1.15 m water-stage variation. Establish whether the screw is the wrong mechanism for flood resilience.
4. Add receiving basin, overflow and physical rock bearing supports before doing ink embellishment.
5. Perform separate Logos/Alexander criticism; reject weak alternatives despite passing tests.

## Standards remain unchanged

Every accepted improvement must be structural or cartographic rather than merely more code, hatching or explanation. SVG is mandatory, and the judges' standards are independent. Experiments may be rejected while their technical subresults are retained.
