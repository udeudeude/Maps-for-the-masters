# Current state

Updated: 2026-12-01

**Status: experiment 007 has been committed and read-back verified. The flood-stage alternative is a conditional technical improvement, but NO map or engineered water installation has been promoted.**

## New experiment: 007-suction-station

Read PROJECT.md, this handoff, evaluation/PROTOCOL.md, experiment 006 README, generator, regression tests, evaluation, report and research on screw lift.

Studied FAO sources on [suction head](https://www.fao.org/4/ah810e/AH810E04.htm), [hand pumps and prime](https://www.fao.org/4/s1250e/S1250E1e.htm) and [screw lifts](https://www.fao.org/4/ah810e/ah810e06.htm). A manually operated suction pump is a more promising **flood-stage** hypothesis: the suction head becomes *smaller* as source water rises.

[Experiment 007](experiments/007-suction-station/) reuses the **unaltered** experiment 005 geometry. The station head is independently derived from the entrance-reachable dry shelf and the actual source, yielding the same station and intake locations as 006. Worker, stand and receiving bowl are placed with respect to the source bearing and **all footprints fit inside the existing dry shelf without blocking the entrance-to-operator route**. Assumed clearances are not equipment standards.

### Results
- At 18.00 m normal source level, cylinder at 20.65 m needs **2.65 m suction lift**.
- At 19.15 m flood source level, suction lift drops to **1.50 m**.
- Proposed flood-safe discharge is at 20.75 m, giving **1.60 m freeboard**.
- Modeled 0.70 m stand, 1.20 m operator circle and 1.00 m receiving bowl fit the unchanged dry ledge.
- Critical falsifying condition: at 17.50 m low water, the 17.85 m intake is **0.35 m above water**, so pumping *fails despite acceptable suction lift*.
- Twelve local geometry/negative tests passed. Both stage SVGs rendered. Five canonical artifact SHA-1 blobs matched local tested files on GitHub read-back.
- Review: [evaluation](experiments/007-suction-station/EVALUATION.md), [verification](experiments/007-suction-station/VERIFICATION.md), [research](research/005-hand-pump-vs-screw.md).

## Judges

**Logos:** clear technical basis, but tiny overlapping circles, weak plan/section hierarchy, and no convincing stone or architecture. Map REJECTED.

**Alexander:** source-dependent operator/basin placement is less arbitrary, but installation does not reshape existing shelf. Removing it leaves dungeon almost unchanged. Map REJECTED.

## Unresolved verification

Local tests used a manually transcribed fixture of experiment 005 geometry, cross-checked against four coordinates from the canonical 006 report. GitHub stored exact tested experiment 007 sources and artifacts, but a full canonical repository checkout run remains unconfirmed. The earlier waterhouse Actions workflow's actual run status could not be established through the available GitHub connector; do not repeatedly trigger it. **Run canonical tests once, if workflow access becomes available**, comparing regenerated `stage-01.svg`, `stage-02.svg` and `geometry.json` with committed files.

## Next substantive design experiment: 008

1. Resolve whether the 17.85 m fixed intake can be kept submerged at low source stage without assuming additional rock depth. If not, narrow the intended operating season; don't invent a deeper pool.
2. Derive an actual graded basin overflow/discharge route from existing 005 elevation data, with a defined destination, head, and no obstruction to the high approach. Existing elevation data may be insufficient: *expose the need for a survey* rather than pretend.
3. Place an operable handpump handle stroke, service/foot-valve access, and physical supports in a precise local enlarged plan and section. A person circle is not a complete machine.
4. Give the station a meaningful threshold or circulation consequence shaped by these necessities, instead of adding decoration.
5. Reapply separate Logos/Alexander critiques; compare against real excellent dungeon maps; promote only a demonstrated two-judge gain.

The steady priority remains developing actual architectural quality, not accumulating technical proofs.
