# Verification: 2026-12-01

Executed **13 regression tests**, all passing, with Shapely 2.1.2 and Python locally. Negative tests include severed access, missing dry floor, unsubmerged source intake, excessive incline, flooded delivery and relocation of the pool.

Generated three editable SVG stage drawings and a numeric JSON report. CairoSVG 2.8.2 parsed and rasterized all three locally for visual inspection. No SVG contains a raster <image> element.

Read-back from GitHub returned these **exact local blob hashes** for source, tests, final drawing and report:

| File | SHA-1 Git blob |
|---|---|
| build.py | `ea681e0d38e9ae2ea7bd9d3993da267b6c66bcf4` |
| test_geometry.py | `80b98a78064350f75ee50dbfae576e14f979e6b7` |
| stage-03.svg | `d2e7dd490cce418bd3323726c8fa97641110ceb0` |
| geometry.json | `7c40f5cdb7c57456a4117a489e5c41cf771f02e5` |

**Important verification scope:** Local tests used a manually transcribed copy of the predecessor's geometric definitions (matching the predecessor values read from GitHub), rather than the full predecessor file fetched as bytes. The committed workflow is intended to repeat the execution against the canonical GitHub checkout. Do not claim canonical end-to-end continuous integration has passed until that workflow succeeds.

The source-derived worksite is 4.311 m horizontally from the intake, with a 2.400 m vertical lift, a 4.934 m screw axis and 29.106° pitch. The section is shown with equal metric scales in both directions.

Unverified: high-flood pumping output, adequate space for two operators, rock/structure support, pump diameter and bearings, terminal water collection and overflow. Neither a physical installation nor a finished map is accepted.
