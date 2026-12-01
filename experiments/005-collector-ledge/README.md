# Experiment 005: a flood-driven collector ledge, not another bypass

**Status: navigation/hydrology hypothesis technically demonstrated; map rejected.**

A small cave replaces 004's U-shaped upper passage. A low approach reaches a water lip at normal river stage but loses the lip in a modeled flood. A different line along the northern rock shelf remains dry. The same natural cave and water geometry underlie all three generated SVG stages.

The representation deliberately distinguishes the cavern's enclosing void from *actually passable floor*. The fact that a region is inside the cave does not make it walkable.

## Reproduce
Requires Python 3.11+ and Shapely 2.x.

```sh
cd experiments/005-collector-ledge
python -m unittest -v test_geometry.py
python build.py
```

Generates stage-01.svg, stage-02.svg, stage-03.svg, geometry.json. Stage 3 and the JSON report are committed. The other stages are generated, not kept as repository files.

A path is accepted only if both its entrance and destination survive radius-3 erosion of the *entire* navigable surface and remain in the same connected component. At the declared scale, this is a 1.5 m minimum dry-path width, more meaningful than testing a portal overlap alone.

High-water geometry is a 12-unit buffer around the normal water. Hypothetical normal and flood elevations are assigned, with a 1.05 m vertical margin from high flood at the source to the ledge. This is an **unvalidated scenario**, not a hydraulic model.

## Architectural defect
The high-water refuge has no demonstrated usable connection to the spring water. The declared collection point is 5.78 m horizontally from the water boundary, while the ledge is at least approximately 3 m away in plan. It may be a refuge, not a collection facility. It cannot be promoted as a solved water house. See EVALUATION.md.

The source uses small-area contour simplification **only** when writing SVG; tests continue to use unsimplified Shapely surfaces.
