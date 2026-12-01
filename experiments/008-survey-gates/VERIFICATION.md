# Experiment 008 verification

Executed locally on 2026-12-01 with Python 3.11+ standard library and CairoSVG 2.8.2 for inspection. `python -m unittest -q test_geometry.py`: **13 tests passed**. `python build.py` wrote a JSON report and an SVG section; XML parsing passed. Rendered at 1680 px, found label collisions, corrected them twice, re-rendered at 1300 px, and visually inspected the result.

The local run used a manually assembled fixture of the nine experiment 007 model values read from GitHub; the full repository was not cloned because outbound DNS was unavailable. The script in GitHub reads the actual sibling `007-suction-station/geometry.json`. The nine fields were checked against that file, but a full canonical-checkout execution is not claimed.

**Exact Git blob identity was checked after GitHub writes:**

| File | Local Git blob SHA-1 (also confirmed by connector read-back) |
|---|---|
| `build.py` | `d1cf7f27b49e938ac35060a0a971f71e75192545` |
| `test_geometry.py` | `d84c626f9371efc26025f82f492a930240e8723a` |
| `geometry.json` | `ea74e51fb718300996767dad0e8bfe867e730fb4` |
| `section.svg` | `5a7008751267797902ddf2bddee0a925ffdfbca0` |

The drawing is genuinely vector and includes no raster images. Bathymetry, flood envelope, drain route, pump mechanics, water quality, rock bearing and real-world geometry remain unverified.
