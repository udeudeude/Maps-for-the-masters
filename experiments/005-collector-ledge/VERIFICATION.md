# Verified experiment 005: 2026-12-01

Local execution of the committed source content:
- `python -m unittest -v`: **9 tests passed**.
- `python build.py`: three SVG stages and a JSON report generated.
- CairoSVG successfully parsed and rasterized all three SVG stages *in memory*. No raster is used as the vector source.
- No SVG includes an image element.
- Negative test cases include removal and interruption of the high route, loss of high-water elevation margin, uphill flow, narrower clearances, and an absent shelf connection.
- Source, tests, committed SVG and geometry report were independently fetched from GitHub; each returned blob hash exactly matched the corresponding tested local file.

| File | Tested Git blob SHA |
|---|---|
| build.py | `89b6c40127493389bebfd218f9750c671b7324ad` |
| test_geometry.py | `15667b31a613b433b91c50cad1c45fa604ac2332` |
| stage-03.svg | `17754a91b2a08cf72a026875dff4c55ac778ce08` |
| geometry.json | `0d7257aa8045d267360a88715ef57454d8c2e995` |

Verified model values:
- Low collector reachable at normal water, unreachable during modeled flood.
- New high point reachable from entrance during modeled flood with a continuous 1.5 m-clear dry path; no flood overlay crosses the high route.
- 162.33 drawing square units of the old walk intersect the flood footprint.
- Water at source: 18.00 m normal, 19.15 m flood; low lip 18.45 m; upper shelf 20.20 m (all invented levels).
- Horizontal distance from high destination to closest water: **5.78 m**; high dry shelf to water at its nearest point: **2.998 m**.
- Zero flood-footprint overlap with high route.

Limits: no flood-flow calculation, water accessibility, rock structural analysis, wall-construction documentation, complete 3D floor section, or human observational traversal test. The erosion check is conservative on corners but does not validate bridge or staircase construction. This evidence supports a route test, not a satisfactory map.
