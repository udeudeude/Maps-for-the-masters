# Experiment 010: The Bank-Set Springhouse

**Decision: reject as a map; retain as an architectural / hydraulic failure study.** This study tests the provisional 009-B hypothesis rather than treating it as a winner.

## Architectural transformation

1. **Geology first.** A hand-authored irregular cavern boundary follows invented joint and bedding controls; the inferred contact and a short hidden fracture meet a damp mark on the pre-existing south wall. This is a designed hypothesis, not a geological survey.
2. **Cut the bank.** A rock-cut recess exposes the hidden source along the contact. A constructed threshold, five 0.25-m risers, a dry normal-stage draw platform, and a rectangular water basin make the source accessible without a pump. The entry axis is checked against the real masonry doorway, not merely the bounding room polygon.
3. **Gravity and failure.** Seep at 22.35 m supplies basin at 21.25 m, which spills at 21.12 m into a buried overflow terminating at 20.45 m against a receiving stream modeled at 20.15 m. At an assumed 22.10-m river flood tailwater, the overflow reverses and overtops the basin's 21.70-m rim. The lower work platform at 21.80 m is inundated by 0.30 m; the upper threshold at 23.05 m is 0.95 m above *that one assumed water level*. Neither the flood field nor the connecting overflow hydraulics have been simulated.
4. **Counterfactual.** Replacing the carved recess with original bedrock removes 7.54 square metres of basin footprint and 3.51 square metres of working platform. This establishes that the structure is physically dependent on its cut, **not** that the architecture is beautiful.

Three editable vector stages show geology, intervention, and flood-tailwater section. `site.json` stores designed inputs; `build.py` generates 3 SVGs and `geometry.json`; `test_geometry.py` attempts 18 independent tests including adverse mutations.

## Reproduction

```sh
python -m pip install shapely==2.1.2 cairosvg==2.8.2
python -m unittest -q test_geometry.py
python build.py
python -c 'import cairosvg; [cairosvg.svg2png(url=f"stage-{n:02}.svg",write_to=f"stage-{n:02}.png") for n in (1,2,3)]'
```

Shapely is required for source geometry; CairoSVG is used only for rendering validation. No raster is embedded in the SVGs. The source geometry is original, with deliberately simplified elevations and an *unverified* roof, outfall, foundation and flood spread.

**Important visualization limitation:** The section is a *schematic projection* of stairs and basin on a shared elevation datum, not a surveyed continuous rock section. Unlike true cave cartography, the global contour still has mechanically zigzagging stretches. Its clarity as an engineering study is not equivalent to a successful dungeon map.

## Reference precedents

- [Historic England, Monk's Conduit well house](https://historicengland.org.uk/listing/the-list/list-entry/1017297): built into a springline bank, with apertures behind a stone tank and a small protected waterhouse; listed dimensions about 3.5 m by 2.5 m. **Difference:** our experimental 7.6 m by 6.25 m cut is much larger, and our flood-backwater problem is not established for Monk's Conduit.
- [Dyson Logos, Tiered Pools Cave](https://dysonlogos.blog/2022/12/19/tiered-pools-cave/): changing water levels generate architectural and access relationships within a chamber, not just a stream symbol. No forms have been traced from his map.
- [Dyson Logos, Grey Waters Cave](https://dysonlogos.blog/2024/02/16/grey-waters-cave/): interlocking wet and dry occupations at multiple levels expose what this plan lacks.

See [EVALUATION.md](EVALUATION.md) for both judges' independent critical lenses and hard-gate failures.
