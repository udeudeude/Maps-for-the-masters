# Experiment 007 verification, 2026-12-01

Local environment: Python, Shapely 2.1.2, CairoSVG 2.8.2. Executed `python -m unittest -v test_geometry.py`: **12 tests passed**. Tests exercise physical footprint support, independent worker access after obstacles, cave-contained suction pipe, connected source, low-stage inlet failure, source relocation, excessive suction head, flood freeboard and deterministic valid SVG generation.

Executed `python build.py`. Produced two editable SVG files and a JSON report. Both SVG stages parsed as XML and rendered with CairoSVG. Visual inspection of stage 2 found its architectural drawing poor and tiny, as stated in EVALUATION.md.

The local test fixture was a hand transcription of the predecessor's geometry, *not* an exact byte copy of the whole predecessor file. To guard against transcription drift, four independently read-back experiment 006 coordinates are asserted to 0.001 unit in tests: station (297.761,223.782), source (303.303,240.110). **Full canonical checkout tests have not been independently confirmed.**

GitHub read-back matched exact local Git blob SHA-1 values:

| Artifact | SHA-1 |
|---|---|
| `build.py` | `bb4b08d900d2d7e35a87b028a0a036d1aac91d66` |
| `test_geometry.py` | `7cf993b1011fc1cdeb8423781bb772075b5f5bbe` |
| `stage-01.svg` | `8f4c56160bedbdc35427c51bc142c557579d00bb` |
| `stage-02.svg` | `2808336c53b8ae77f23ad5ab1eb10ede29c2d452` |
| `geometry.json` | `e544c182490fe24b59bb1334f7510274889ac63e` |

Limits: no hydraulic flow-rate test, foot valve or priming test, rock stability analysis, overflow survey, source potability assessment, mechanic headroom check or historical validation. The hypothetical dimensions are not survey evidence.
