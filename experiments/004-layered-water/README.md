# Experiment 004: layered hydrology and crossings

**Decision: ACCEPT the technical modeling advance; REJECT the map as architecture/cartography.**

This repairs the most serious physical defect from experiment 003. Water is an impassable surface layer; every normal floor polygon is cut by the water polygon. The raised bridge is a separate navigable surface spanning the stream, and the water remains continuous underneath it. The drawn stream and the channel polygon are generated from the *same* coordinates.

The bridge is repositioned to cross the channel between a dry cave abutment and a new east-bank approach. The 11 declared traversable portals are validated against exact obstacle-subtracted geometry, not room bounding rectangles. There is one documented circuit. No hatching or artwork is embedded.

## Reproduce

Requires Python 3.11+ and Shapely 2.x.

```sh
cd experiments/004-layered-water
python -m unittest -v test_geometry.py
python build.py
```

The generator produces `stage-01.svg`, `stage-02.svg`, `stage-03.svg`, and `geometry.json`. Only stage 3 and the report are committed; the two earlier stages are reproducible outputs. The exact committed stage-3 SVG and report were confirmed to match the locally tested generator by Git blob hash.

## Technical distinctions

- **Dry floor:** `ROOMS[name].difference(WATER)`, treated as walkable.
- **River:** a buffered station-based centerline connected to a spring pool, never traversable at grade.
- **Bridge:** an independent raised deck, at nominal elevation 19 m; not subtracted by water.
- **Stream surface elevation:** hypothetical elevations specified at ten stations, descending from 18.00 to 15.88 m over 87.87 m.
- **Portals:** tested on the actual navigable surfaces, with a radius-1.5-unit interior disk requirement.
- **Render:** water behind the deck is visually occluded, but remains present in the underlying geometry.

The 1.2 m clearance assertion is a coarse conservative station bound, not an engineering design. Dimensions and elevations are invented test parameters; this is *not* a field survey.

See [VERIFICATION.md](VERIFICATION.md) and [EVALUATION.md](EVALUATION.md).

## Limitations

Regions still lack constructed wall thickness, credible excavation methods, coherent floor gradients and real architectural growth constraints. Centerline-and-buffer waterways are geometrically consistent, but visually generic. The map remains only a sparse diagram. The absence of overlapping dry floor and water does not prove that a finished dungeon is safe or plausible.
