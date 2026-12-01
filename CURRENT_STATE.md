# Current state

Updated: 2026-12-01

**Status: experiment 011 committed; REJECTED as a finished map. No architectural map has been accepted.**

## Experiment 011: The Pier and Spring

- [Source, 15 tests, three vector stages and measurements](experiments/011-pier-and-spring/).
- [Separate critical judgments](experiments/011-pier-and-spring/EVALUATION.md); [verification and limitations](experiments/011-pier-and-spring/VERIFICATION.md).
- Replaced 010's 60 × 42 m corridor and 7.6 × 6.25 m oversized bank recess with one **15 × 12 m fragment** and a **3.0 × 2.6 m local springhouse**. The rock cut adds 6.42 m² of cave floor; 1.57 m² of collecting basin and 2.01 m² of service floor depend specifically on that excavation.
- Natural wall-attached rock buttress preserved at 3.22 m². Exposed outlet rill crosses the shelf and requires a grade-separated small slab. Two edge approaches and the dry collector are connected in the planar model.
- An invented north-south section at x=9.55 m shares explicit plan feature intervals and floor elevations rather than serving only as decorative projection. **It does not section the pier or prove roof stability.**
- Spatial water stress test uses x-dependent stage planes rather than 010's lone downstream tailwater: a **moderate envelope inundates 43.64 m²** including the lower bench while the upper shelf remains 0.70 m above stage; a severe assumed stage submerges the upper shelf by 0.14 m. These are topographic bands, **not solved water dynamics**.

## Verified

- Local Python 3.13 / Shapely 2.1.2: **15 tests passed** with adversarially moved bridge, pier, basin, collector and malformed excavation.
- Three generated SVGs parse and render with CairoSVG 2.8.2. Visually inspected: an initially isolated and oversized section ceiling was revised with a lower dome and stone hatch.
- Source, tests, three SVGs, report and evaluations were committed. Read-back Git blob SHA matches local source for all ten archived 011 artifacts.
- The hosted GitHub workflow status and a complete canonical checkout run remain independently **unconfirmed**.

## Critical finding

**Dyson Logos lens: REJECT.** The pier, rill and compact springhouse are recognizable but the river/bench interface is a ruler-straight line, the outer cave contour is mostly zigzag points, and the bridge is a diagrammatic rectangle. The drawing has not acquired exceptional contour discipline or an exploratory structure.

**Christopher Alexander lens: REJECT.** Local functional dependence is measurable, but the pier can move with little effect on the springhouse; the vault and bank's roof structure are assumed rather than generated. The sequence remains an engineered service diagram, not a mutually reinforcing composition of positive centers.

## Next work: experiment 012

1. Work at the **same fragment scale**, not a longer cave. Replace the ruler-straight wet boundary and generic sawtooth outline with a **specific stratigraphic terrace and erosional pocket**, supported by a falsifiable piecewise rock/sediment section.
2. Add an **independent section through the attached pier** and its supported overhang; derive the roof and cross-sections from a shared terrain/rock geometry model, checking thickness and bearing assumptions.
3. Model the steep outflow rill's erosion, scour and maintenance implications at the bridge. Test whether a gravity overflow through the springhouse threshold is superior to a separate slot.
4. Force a better **counterfactual of centers**: moving the pier should change the spatial organization and vault/approach, not just subtract walking clearance.
5. Compare directly with Dyson Logos's *Tiered Pools Cave* and *Grey Waters Cave* and Historic England's Monk's Conduit. Apply both judges before promotion.

The project remains between M1 and M2: technically reproducible SVGs exist, but no compelling small dungeon cluster has yet been produced.
