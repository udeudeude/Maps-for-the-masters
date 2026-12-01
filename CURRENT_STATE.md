# Current state

Updated: 2026-12-01
**Status: experiment 005 technical route test verified; architectural/cartographic map rejected. No map promoted.**

## Just completed
1. Read PROJECT.md, this handoff, evaluation/PROTOCOL.md, experiment 004 source/tests/report and evaluation.
2. Studied Dyson Logos's own description of *The Burbling Subterrane* and British Geological Survey's account of the River Axe resurgence and joint-controlled rift caverns. Findings recorded in [research/003-ledges-and-resurgence.md](research/003-ledges-and-resurgence.md).
3. Built [experiment 005](experiments/005-collector-ledge/): replaces the remote U-shaped bypass with a small natural cavern, an early low water lip, and a later high shelf approach constrained to the cave. The cavern void is not assumed wholly walkable.
4. Tested full-route 1.5 m minimum dry clearance using erosion of actual Shapely navigable polygons, not only local portal disks.
5. **Nine unit tests passed**, including deliberate broken routes, unsafe flood margins, uphill water and excessive required clearance.
6. Generated three SVG stages, parsed/rendered each in memory, and committed stage 3, the source generator, tests, JSON geometric evidence, separate judges' critique and verification.
7. Fetched the four principal committed files independently from GitHub; all Git blob hashes matched the locally verified files exactly.

## Measured design effect
- At normal water, the low collection lip is reachable. With a hypothetical 1.15 m flood rise, that destination is lost.
- During the same flood scenario, the high ledge route remains accessible from the common entrance with 1.5 m continuous dry clearance.
- High route flood overlap = 0; old route overlap with flood footprint = 162.33 square drawing units.
- Unlike experiment 004's northern bypass, the new route stays in the immediate spring cavern.

## Decisive failure
The supposedly flood-safe water collector is **5.78 m horizontally from water**, and the dry shelf gets no closer than approximately 3 m. It is a refuge, **not a functioning collection station**. The stratigraphic line and high route were authored separately; geometry does not yet cause the design. Flood width and elevations are hypothetical, not a hydrological simulation. Both Logos and Alexander lenses reject it as finished work. See [EVALUATION.md](experiments/005-collector-ledge/EVALUATION.md).

## Next work: experiment 006
1. Derive a physically workable water-access device from the spring: either a lower intake with a high-stage hoist/well reaching it, or a clearly gravity-fed conduit with defensible fall and overflow route.
2. Draw a meaningful vertical section and make the claimed collector actually reach the water without turning the dry route into a wet corridor.
3. Test horizontal reach, vertical height, dry clearance and structural feasibility; break it deliberately with regressions.
4. Continue separate Logos/Alexander criticism. No more decorative hatching or appended corridors until the place works architecturally.

## Operating rule
Code passing tests is an engineering result, not a map succeeding. Preserve all rejections. Continue with concrete commits and faithful evidence.
