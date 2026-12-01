# Experiment 007: test the *wrong machine* hypothesis

**Decision: ACCEPT a limited flood-stage geometric feasibility advantage for a suction pump; REJECT the machine as an engineered installation and REJECT the map.** This is not a claim of historical attribution or of clean drinking water.

The prior low-head screw had a 2.40 m axis lift and 1.15 m source-stage rise. The literature explicitly warns that a fixed screw tolerates water-level changes poorly. A surface-mounted hand-operated reciprocating suction pump offers a different constraint: its *suction lift* is the vertical height above the water's **free surface**, not the length of the inlet pipe and not the depth of a submerged foot valve.

Using the **unchanged** experiment 005 source pool, cave, and flood-safe shelf, this study derives a pump head from the same source-nearest entrance-connected location as experiment 006. It then positions three distinct non-overlapping footprints with respect to the source bearing: a 0.70 m stand, a 1.20 m operator circle and a 1.00 m bowl. All lie on existing modeled dry bedrock. Subtracting the stand and bowl from walkable geometry still leaves the operator accessible by the previous conservative 1.50 m full-route clearance rule.

## Comparative stage results

| Constraint | Fixed screw (006) | Suction station (007) |
|---|---|---|
| Source stage, normal / flood | 18.00 / 19.15 m | 18.00 / 19.15 m |
| Source-stage rise | 1.15 m | 1.15 m |
| Apparatus relation | 2.40 m screw axis lift | 2.65 m normal suction lift / 1.50 m flood suction lift |
| Inlet submergence at normal / flood | 0.15 / 1.30 m | 0.15 / 1.30 m |
| Stage-related limitation | Fixed screw efficiency at changing immersion not established | Less suction head at flood, but priming, seals, check valve, flow not modeled |
| Operating footprint | Two-person requirement cited for traditional screw at this head; not verified | One hypothetical 1.20 m operator envelope fits; operating stroke not verified |
| At a hypothetical low source stage of 17.50 m | Not evaluated | **FAIL:** 17.85 m fixed inlet is 0.35 m above water |

**Do not conclude** that a suction pump is historically appropriate, sanitary, reliable or able to sustain a required discharge rate. It has only passed more relevant flood-stage geometric constraints than the unproven fixed screw.

## Reproduce

Requires Python 3.11+ and Shapely 2.1.2; optional CairoSVG 2.8.2 for rendering.

```sh
cd experiments/007-suction-station
python -m unittest -v test_geometry.py
python build.py
```

Source imports the checked-in `../005-collector-ledge/build.py`. Produces `stage-01.svg` (before installation), `stage-02.svg` (with station and true-scale section) and `geometry.json`.

## Known failures and next physical questions

1. The operator, pump stand and receiving basin are footprints with **assumed**, not sourced, equipment dimensions. Foot circles are not complete evidence of stroke clearance, foot valve cleaning or headroom.
2. The receiving bowl is carved into the shelf, but has no verified graded overflow path. A holding basin with no excess-water outlet is not a completed water installation.
3. The assumed low-stage source falls below the fixed inlet. A genuinely multi-season pump may need deeper source survey or an adjustable submerged intake.
4. Flooded source water may be unsuitable for consumption. The pump does not remove that hazard.
5. Architectural and graphic quality remain poor. Tiny station symbols buried in overlapping diagrams are not credible finished cartography.

## Primary sources

- [FAO, Water lifting devices: suction lift atmospheric limit, section 2.1.5](https://www.fao.org/4/ah810e/AH810E04.htm). Practical reciprocating suction lift normally no more than roughly 6.5 m under favorable conditions; lower at altitude, with warm water or long pipe losses.
- [FAO, Farm structures: hand pumps](https://www.fao.org/4/s1250e/S1250E1e.htm). Describes pitcher pumps, priming and valve failures.
- [FAO, Water lifting devices: open screw pumps](https://www.fao.org/4/ah810e/ah810e06.htm). Traditional screw operation and sensitivity to source fluctuations.
