# Current state

Updated: 2026-11-30 (first scheduled development cycle)
Status: **Reproducible polygon experiment and regression tests committed. No map promoted.**

## Verified this cycle

1. Executed the earlier committed JavaScript generator from experiment 002 locally. It passed its ten intended bounding-box overlaps, ten graph nodes and one cycle; its SVG outputs parsed. This validates the script's limited claims, not architectural realism.
2. Imported the previously local Shapely prototype into [experiment 003](experiments/003-exact-portals/), with polygon geometry and three vector stage outputs.
3. Discovered and repaired two genuine errors: a too-narrow old entrance and an undocumented bridge-to-lower-path shortcut.
4. Added five regression tests, including negative tests for both original defects. **5/5 passed.**
5. Generated, parsed and rendered all three stage SVGs; fetched GitHub files back and confirmed their blob hashes exactly match tested local source and outputs. Details in [VERIFICATION](experiments/003-exact-portals/VERIFICATION.md).

## Quality judgment

The geometry-verification method improved. The dungeon **did not** pass Logos and Alexander's standards. The dry bypass still looks imposed, the architectural chronology is unearned, and the drawing remains a sparse schematic. [Separate critiques](experiments/003-exact-portals/EVALUATION.md).

## Most serious remaining modeling defect

Water is not physically subtracted from the walkable region. Stage 3 contains **353.77 square drawing units** shared by water and nominal floor. The dotted water line is authored separately from the water polygon; 83 of 303 sampled Bézier points lie outside that polygon. A bridge crosses water geometrically, but the model has no elevation/deck distinction. Screen-direction is not an elevation proof.

## Next task (experiment 004)

Design a physically consistent **layered hydrology + crossings model** before drawing more architecture:

1. Distinguish water surface, impassable stone, walkable floor and bridge deck, including vertical clearance and crossings.
2. Derive the water's drawn trace from its actual geometry. Test visual/physical agreement.
3. Calculate connectivity from the *obstacle-subtracted walkable space*, not just room-overlap assertions; reject routes that cross water without explicit bridges.
4. Render and examine at overview and detail scales. Critique both judges independently. Preserve failures.

## Automation

The first scheduled GitHub write succeeded: source, tests, SVGs, evidence and critique were committed and read back. Continue substantive increments, keeping the project state current. Do not automatically promote future versions or equate passing tests with a good map.
