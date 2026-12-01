# Verification: 2026-12-01

## Executed locally

- `python -m unittest -v test_geometry.py`: **10 tests passed**.
- `python build.py`: generated three editable SVG stages and one JSON geometry report.
- CairoSVG rendered all three SVGs to 900 x 885 images; stage 3 was inspected visually. Those raster render checks are not substituted for vector originals.
- XML parser accepted all three stages; generated SVGs contain no `<image>` elements.
- GitHub read-back blobs match tested local files: `build.py` `66a0d83f93a06648a81e97d22333585b57c6319e`; `test_geometry.py` `194f0154e3e19518bdac45e23663437e068e55e3`; `stage-03.svg` `c3f6890908d21244e0113147be7215a8ce8d7b04`; `geometry.json` `8bf5dff784bc57a425ab03a22465fbec7dee11ab`.

## Exact geometry output

- Nominal room floor before water subtraction overlaps the new channel by **1,047.62 square drawing units**. (This is a different water footprint than experiment 003's 353.77 units, so those numbers are not directly comparable.)
- Obstacle-subtracted dry floor overlaps water by **0** within numerical tolerance.
- Actual water surface under the bridge deck occupies **379.77 square drawing units**, which is **not** counted as wet *floor*.
- Bridge-to-dry-west-bank bearing overlap: **168.85 square units**; bridge-to-dry-east-bank bearing overlap: **180.00 square units**.
- Stream passes beneath bridge for **5.92 m** of plan length.
- Stream descends across ten explicit survey-like elevation stations over **87.87 m**, with computed downhill grades between **2.09% and 2.96%**. Elevations are hypothesized.
- **11** intended passage connections and **1** independent circulation loop.

## Negative regressions deliberately tested

1. Missing bridge deck causes a hard failure.
2. A shifted, inconsistent stream centerline is rejected.
3. Inadequate bridge elevation clearance is rejected.
4. Uphill stream elevation is rejected.
5. Previously too-short old entrance is rejected.
6. A too-long bridge creating an undocumented shortcut is rejected.

## Important limits of validation

The dry surfaces are individually single polygons, but the test does not simulate a traveler of arbitrary body size along a complete route or load-bearing bridge mechanics. Portal disks are a local width check. Neither engineering feasibility nor the aesthetic quality of the map is established by these tests.
