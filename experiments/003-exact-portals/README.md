# Experiment 003: exact polygon portals

**Status:** Geometry-checking advance accepted; **map rejected** as an architectural/cartographic success.

The previous JavaScript experiment used bounding rectangles and checked their intersections, but never represented the actual cave boundary. Experiment 003 imports the earlier local Shapely-based polygon model into the GitHub repository, repairs two geometric errors, adds negative regression tests, and commits three generated stage SVGs.

## Reproduce

Requires Python 3.11+ and Shapely 2.x. From this directory:

```sh
python -m unittest -v test_geometry.py
python build.py
```

No raster artwork is embedded: the stages contain paths, a circle, lines and text. Rendering was checked locally using CairoSVG.

## Repairs

1. Extended the old approach from x=194 to x=210. The original approach/cave overlap was only **12.66 square drawing units** and did not contain a 1.5-unit-radius disk; its apparent connection was unacceptably narrow. The repaired overlap is **268.66 square units**.
2. Shortened the bridge from x=445 to x=433. The original bridge and lower path had an **undocumented 98-square-unit overlap**. The revised geometry removes this unintended shortcut while preserving the documented bridge/gallery connection.
3. Excluded `drain` from the *list of walkable component regions* and checked that the intended graph contains exactly one cycle. **This does not yet subtract water from walkable floor**: the drawn water channel and physical traversability remain unresolved.
4. Added checks for interior portal disks, unlisted polygon overlaps, XML parsing, and deliberate reintroduction of the two old defects.

## Interpretation

These improvements eliminate two false positives in our geometric validation. They do **not** demonstrate real-world construction plausibility, appropriate wall thickness, navigable water crossings, legible historical growth, or artistic quality.

See [VERIFICATION.md](VERIFICATION.md) for reproducible evidence and [EVALUATION.md](EVALUATION.md) for both judges' critiques.
