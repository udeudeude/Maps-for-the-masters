# Verification evidence: 2026-11-30

## Executed locally

- `node --check build.mjs` for experiment 002: passed.
- `node build.mjs` for experiment 002: `PASS: 10 geometric overlaps, 10 reachable regions, cycle present; stages written.`
- Experiment 002 generated three well-formed SVG files of 391, 669, and 1231 bytes.
- `python -m unittest -v test_geometry.py` for experiment 003: **5 tests passed**.
- `python build.py` for experiment 003: **1 graph cycle**, three stage SVGs generated, XML parsed.
- CairoSVG rendered the experiment 003 SVGs at 900 × 885 pixels; stage 3 was visually inspected. No user-facing PNG asset is required.

## Regression evidence

- Old `old_approach` polygon: **12.66 sq. units** shared with the cave; the new minimum local portal disk check rejects it.
- Repaired approach: **268.66 sq. units** shared with the cave; local disk test passes.
- Old bridge: **98 sq. units** shared with the lower path, though the graph never declared that connection; the new undocumented-adjacency check rejects it.
- Revised bridge: no positive-area unlisted walkable overlap; declared graph remains connected and has one independent cycle.
- These are local inscribed-disk tests, **not** guarantees of minimum corridor width along an entire route.

## Reproducibility (source / output blob hashes)

The GitHub files were fetched back and their Git blob hashes matched local `git hash-object` results:

| File | Git blob SHA-1 |
| --- | --- |
| build.py | `b74eea5d1f153ac5445204805a45d7be1055eae1` |
| test_geometry.py | `795f90187d1f2ef3e86d59c2117fce4ac0dbde43` |
| stage-01.svg | `338aa3006173a4f9b186ca3c0ca39e352388385c` |
| stage-02.svg | `ab913c79d265f0d919b5b9d8dba91804e87e8ffc` |
| stage-03.svg | `3f344a651d151c54c258faef46337b53375690d2` |

SVG SHA-256 checksums, local output:

- stage-01.svg: `3ae8fddfacd4178fc39628b57ab822d4ae300ad4e297b1b148d5b025c2fae2f6`
- stage-02.svg: `a1efafff196cf794764cfcf04a2ba806171fed9676a31196f7427b772a0c3ffc`
- stage-03.svg: `bcdd3a9025e0a066590c275637f503d427a14a4c24c98d8af4da0052a2dd51ec`

## Remaining non-negotiable defects

- **353.77 square drawing units** of the drain polygon still overlap the union of the nominal walkable floor in stage 3. Merely omitting `drain` from a list does not create a water obstacle.
- The dotted water centerline is independently hand-coded rather than generated from the drainage polygon. Of 303 sampled Bézier points, **83 lie outside** the drain polygon (some near the spring source).
- The bridge intersects the water polygon, but the model has no vertical layer or clearance model for crossing above it.
- The arbitrary vertical screen-direction test is **not** an elevation or hydrology proof.
- Wall thickness, door openings, floor-cover semantics, and final linework remain unverified.

## Next falsifiable improvement

Make the water a nonwalkable layer with explicitly modeled crossings; derive the drawn channel/centerline from the same geometric model. Add negative tests that reject disconnected dry routes, missing bridge decks, and visually inconsistent streams.
