# Experiment 011: verification log

Executed locally on 2026-12-01 with Python 3.13, Shapely 2.1.2 and CairoSVG 2.8.2.

Commands:

```
python -m unittest -q test_geometry.py
python build.py
python -c 'import cairosvg; [cairosvg.svg2png(url=f"stage-{n:02}.svg",write_to=f"stage-{n:02}.png",output_width=1450) for n in (1,2,3)]'
```

**15 tests passed.** Actual negative mutations include a too-small excavation, a displaced crossing, a retained pier intruding into the route-clearance corridor, displaced collection basin and disconnected service platform. The original failed a first test because the translated platform still touched the doorway; the test translation was corrected to fully disconnect it. Three SVG stages generated and rendered. The last flood-stage rendering was inspected and revised: its initial section roof rose into the title and appeared as an isolated mountain line. The roof was lowered and the stone above it was hatched.

`geometry.json` reports: bank cut **6.42 m²**; basin footprint dependent on cut **1.57 m²**; service floor dependent on cut **2.01 m²**; original wall-attached pier **3.22 m²**; moderate flood footprint **43.64 m²**; moderate shelf freeboard **0.70 m**; severe shelf overtopping **0.14 m**.

The section is sampled from the same x-coordinate as its plan line, with explicit roof and floor functions, but is not a volumetric rock mesh. Flood areas are topographic bands under two imposed sloping levels and not solved flow fields. Tests cannot establish sound roof support, hydraulic capacity, real sediment behavior, historical plausibility or artistic merit. **GitHub read-back:** all ten experiment files were individually fetched after upload. Their Git blob SHAs matched the local `git hash-object` values, including generator `f5300173bca69ecc27b77d4881e850925138e7d3`, tests `9d1f949ec36868e16a2f4b5250c4931413ea2131`, final SVG `35a4443b80c5a40353f6abc3d9835bdc96387e2d`. A complete canonical checkout and hosted workflow execution remain unconfirmed.
