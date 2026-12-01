# Experiment 011: The Pier and Spring

**Decision: REJECT as a finished map; retain the local geometric hypothesis.**

### Falsifiable design claim
A springhouse carved into an actual bank, a retained stone buttress, a sediment shelf and a small bridge should depend on each other's positions, rather than being movable scenery. The trial deliberately confines itself to **15 × 12 m**, refusing to extend experiment 010's corridor.

### Architecture, not machinery
The unworked jointed cavern contains a natural projecting buttress and a lower sediment bench. A **3.00 × 2.60 m cut** reveals a seep on an invented bedding contact; the enclosed basin sits below the source. A separate dry draw position communicates through a **1.14 m opening** to the upper shelf. A narrow outlet rill descends across that shelf into the existing stream and is crossed by a small elevated stone slab. That rill is an active architectural constraint, not a dashed decorative pipe.

The study draws distinct stages for untouched geology, added architecture and a moderate flood. A north-to-south section through **x = 9.55 m** uses the same feature positions as the plan and explicit floor/roof elevations. It is a designed three-dimensional hypothesis, **not** a measured cross-section or structural analysis. The section does not yet pass through the buttress, so its roof-bearing function remains unverified.

### Flood design, not flood simulation
Water elevation varies along the 15 m fragment with a declared longitudinal slope of **0.015 m per m**. The moderate water level is **22.15 - 0.015x metres**; the severe stress test is **22.99 - 0.015x metres**. The upper shelf level is **22.85 - 0.015x metres**. Therefore the moderate envelope leaves **0.70 m** vertical clearance on the shelf, while the severe envelope overtops that shelf by **0.14 m**. The lower sediment bench and channel are mapped as wet in the moderate case. This is deliberately a two-band, quasi-static topographic stress test; real flood propagation, rill hydraulics, roof stability, maintenance and seasonal groundwater are not established.

### Reproduce

```sh
python -m pip install -r requirements.txt
python -m unittest -q test_geometry.py
python build.py
python -c 'import cairosvg; [cairosvg.svg2png(url=f"stage-{n:02}.svg",write_to=f"stage-{n:02}.png") for n in (1,2,3)]'
```

`build.py` generates `geometry.json` and three genuinely vector SVGs. There are no embedded images. `test_geometry.py` contains adversarial geometry mutations.

### Precedent
Historic England's listing for [Monk's Conduit](https://historicengland.org.uk/listing/the-list/list-entry/1017297) describes a 3.5 × 2.5 m springline building, supported vault, back-wall apertures, tank and drainage through its doorway. The present springhouse is comparably small, but its doorway and separate water slit are **independent invented solutions**, not a copy of that monument.

Dyson Logos's [Tiered Pools Cave](https://dysonlogos.blog/2022/12/19/tiered-pools-cave/) and [Grey Waters Cave](https://dysonlogos.blog/2024/02/16/grey-waters-cave/) remain examples for spatial complexity we have not achieved. No lines, plans or arrangements were traced from them.
