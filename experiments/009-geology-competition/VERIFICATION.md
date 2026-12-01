# 009: test and artifact verification (2026-12-01)

## Reproduction and regression

Local platform: Python 3.13, Shapely 2.1.2, CairoSVG 2.8.2 for visualization. Running `python -m unittest -q test_geometry.py` completed **13 tests: OK**. This includes five deliberate negative mutations: uphill water surface, water below bed, normal-stage backwater, detached far bridge, and disconnected collector. A deterministic SVG regeneration test passed.

Running `python build.py` emitted `geometry.json` and all three candidates, which parsed as SVG, contained no embedded raster images, rendered successfully and were individually inspected at 1300 pixels width. The first render identified a serious defect: round-ended cave contours closed the supposed outfall inside the rock, and the gorge silhouette trespassed into the key. The generator was corrected to open the watercourse at the drawing boundary and clip all map geometry to its diagram frame; the drawings were regenerated and inspected again.

The three plan geometries are demonstrably different (pairwise area-union distance 0.395, 0.422 and 0.510), though this metric is NOT a quality score.

## Verified read-back

The following **Git blob SHA-1s** for tested local files match the values returned by the GitHub connector for the committed repository files:

| File | Matching Git blob |
|---|---|
| sites.json | `2075c9ff234c7f63fe2077bc16fc82407c92a2f3` |
| build.py | `3a01e2546245d46cdeddef711cb755d6e9d3ba28` |
| test_geometry.py | `006010f3cb144448213bf67249dfd85c4849d856` |
| geometry.json | `45bf4911734f401708a01536912b38ed920ca61c` |
| a-bedding-terrace.svg | `f80712dc95963c18c9a079da7d8ebe3e608f11b4` |
| b-fracture-cistern.svg | `8893740a3bfdf0f9f7369037b244bd5c076d01e6` |
| c-incised-gorge.svg | `ced60b0c1388ba347462668e243fcfab8eef48bc` |

The GitHub Actions publish workflow committed the three generated SVG files in [commit c26ae3f](https://github.com/udeudeude/Maps-for-the-masters/commit/c26ae3f1a29409956fc087b4a461d10302e20ac5), and the files were fetched back and compared to the local output hashes. The workflow subsequently was amended to pin Shapely to **2.1.2**, the implementation used locally. A further run after that amendment has not been independently inspected.

## Do not overstate what passed

Polygon and selected water-level assertions are valid for the **invented** designs. No proof exists for full flood envelopes, construction, entry/collector stairs, real stream hydraulics, water quality, or geological authenticity. The drawn exits are plan clipping points, not independently modeled daylight portals. The 20-metre bridge in C is explicitly unengineered. The geometry is not accepted as cartography. Architectural hard gates remain **unresolved**.

## Reproduce on another computer

```sh
cd experiments/009-geology-competition
python -m pip install -r requirements.txt
python -m unittest -q test_geometry.py
python build.py
```

The generated files should match the committed ones with the pinned Shapely implementation, subject to platform-specific floating-point and library behaviour. Exact cross-platform byte identity has not been tested.
