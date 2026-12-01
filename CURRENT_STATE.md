# Current state

Updated: 2026-12-01

**Status: experiment 009 committed, SVGs generated and verified; all three proposals REJECTED as maps. No architectural map has been accepted.**

## New evidence: 009-geology-competition

- [Candidate source, tests and three SVGs](experiments/009-geology-competition/) ; [geometric report](experiments/009-geology-competition/geometry.json) ; [separate Logos/Alexander evaluation](experiments/009-geology-competition/EVALUATION.md) ; [verification](experiments/009-geology-competition/VERIFICATION.md) ; [source study](research/009-precedents.md).
- A: a bedding-aligned dry terrace with seasonal access to an exposed spring.
- B: an elevated fracture seep feeding a lower collecting pocket by gravity.
- C: an incised stream between two high ledges joined by a proposed 20-metre bridge.
- The schemes have meaningfully different plan footprints (pairwise union-area difference 0.395, 0.422, 0.510). This does **not** confer artistic quality.
- Water surfaces and beds descend monotonically under designed source levels; B has **0.15 m normal-stage head** between overflow and receiving stream. That small head does not prove flood resistance or workable conveyance.
- Rock hatching is generated from solid area only; footpaths, water, and bridge are explicit polygons. Outflow is opened at diagram boundary instead of ending inside an enclosed tube.

## Verified work

- **13 local regression tests passed**, including negative mutations of uphill water, water below the bed, backwater, a detached bridge, and disconnected collector access.
- Three editable SVGs were generated, rendered at 1300 pixels wide and inspected; an outlet/side-key defect was corrected and rerendered.
- Canonical `sites.json`, `build.py`, `test_geometry.py`, `geometry.json` and **all three SVG files match tested local Git blob SHA-1s** on GitHub read-back.
- The GitHub Actions publishing workflow committed exact generated SVGs in [commit c26ae3f](https://github.com/udeudeude/Maps-for-the-masters/commit/c26ae3f1a29409956fc087b4a461d10302e20ac5); subsequent workflow configuration was updated to pin Shapely 2.1.2. A later post-pin run's logs have not been separately inspected.
- A complete canonical repository checkout, including preceding experiments, has **not** been executed locally.

## The critical finding

**All three candidates are visibly inadequate** despite passing these limited tests. Their cave forms are essentially buffered centerlines with rounded caps, not detailed geological/architectural growth. Nothing is ready for promotion. The numerical results should be treated as vetoes on bad geometry, not evidence of excellence.

**Logos lens:** rock-versus-floor convention and white-space legibility improved, but meaningful contour, landmarks, human construction, elevations and exploratory choices remain impoverished. All rejected.

**Alexander lens:** B has the best *hypothesis* for reinforcing places (spring -> protected pool -> inhabited threshold), but it is still a disc inserted into a tubular passage; A has weak parallel centers, and C's bridge lacks a convincing support/landing structure. All rejected.

See [Decision 0003](decisions/0003-geology-is-not-a-buffer.md).

## Next task: experiment 010

1. Do **not** add pumps or more buffered rooms. Develop a geological contact and locally variable rock cavity first, with a genuine vertical section.
2. Provisionally test B: build a **compact bank-set springhouse** (historical precedent: Monk's Conduit) around the collection point. The placement of the inlet, overflow, protected basin, service steps and drainage must shape the enclosure and surrounding cave.
3. Prove direct dry-foot clearance, stair/ramp vertical transitions and normal/flood backwater behaviour with actual level sections; no claims from plan overlaps alone.
4. Remove the cistern in a counterfactual. If the rest of the place remains equally coherent, **reject B**.
5. Render and compare against Dyson Logos's *Tiered Pools Cave* and *Grey Waters Cave*. Keep separate harsh critical reviews; never mistake passing tests for success.

The per-candidate SVGs are preserved as rejected research evidence, not exemplars.
