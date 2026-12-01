# Current state

Updated: 2026-12-01

**Status: experiment 008 committed, rendered, tested and GitHub read-back verified. NO architectural map has been accepted.**

## Latest: 008-survey-gates

- [Source and tests](experiments/008-survey-gates/) ; [section](experiments/008-survey-gates/section.svg) ; [report](experiments/008-survey-gates/geometry.json) ; [separate judges' evaluation](experiments/008-survey-gates/EVALUATION.md).
- Wrote a new generator that reads the committed 007 measurements without inventing bathymetry or drainage geometry.
- Modeled 17.50 m low water and the previously fixed 17.85 m inlet: its mouth is 0.35 m **above** low water, and a 0.10 m submergence requirement means the inlet must move 0.45 m downward to 17.40 m.
- With an explicitly hypothetical further 0.10 m bottom clearance, bed elevation must not exceed 17.30 m; **bed depth is absent from the model**. Perennial feasibility is *unknown*, not accepted.
- Modeled a *candidate* basin overflow invert at 20.30 m, but there is no identified surveyed outlet, invert profile, flood tailwater survey or route interference check. Gravity discharge is unproven.
- 13 tests passed locally. SVG parsed and rendered, inspected, and improved to remove overlapping annotation. Local source, tests, section and report match GitHub Git blob SHAs exactly on read-back.
- Independently checked **eight numeric and status invariants** between canonical experiment 007 JSON and committed experiment 008 JSON using the GitHub connector; all passed.

## Independent critiques

**Logos:** The enlarged explanatory section is legible but not dungeon cartography. No convincing map, exploration, stone/void hierarchy or architectural circulation. **Map rejected.**

**Alexander:** The pump and diagram do not strengthen the surrounding cave. More importantly, this is a fictional site: the missing 'survey' is really a **missing architectural/geological decision**. We have let hypothetical machinery displace the act of designing a place. **Architecture rejected.**

## Corrected project priority

See [Decision 0002](decisions/0002-stop-machine-drift.md). **Do not continue with pump mechanics as the default next move.** Make competing sections and plans driven by bedrock, spring emergence, sediment, overflow and actual human occupation; develop center structure and route choices together. Compare a seasonal direct-access collector, a gravity low cistern and a flood-safe lifted-water solution before choosing machinery. The alternative that yields the strongest spatial whole wins, not the one with the longest engineering report.

## Verification limitation

This run's local tests used a manually prepared fixture of the nine relevant experiment 007 JSON fields, not a complete repository checkout. Canonical GitHub files were read and key quantities cross-checked, but the full Python suite has **not** been executed from a canonical checkout here because container outbound DNS was unavailable. The SVG is a schematic true-aspect comparison of plan run versus vertical levels, **not** an actual surveyed pipe section or finished map.

## Next experiment: 009

1. Create three intentionally different small geological/occupation geometries using the same geometric conventions and constraints; avoid adding new machine parts.
2. Make a coherent spring source, pool bottom, outfall and passage threshold emerge from each geometry. Prove levels and connectivity rather than inventing retrospective lore.
3. Render at print size; critique independently under Logos and Alexander; use real reference maps where available.
4. Retain rejected candidates and update this file with the verdict.
