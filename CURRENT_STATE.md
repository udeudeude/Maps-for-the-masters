# Current state

Updated: 2026-12-01

**Status: experiment 010 committed and locally verified; REJECTED as a map. No architectural map has been accepted.**

## New evidence: 010-bank-set-springhouse

- [Source, designed geology, tests and three editable SVG stages](experiments/010-bank-set-springhouse/)
- [Separate Logos/Alexander critique](experiments/010-bank-set-springhouse/EVALUATION.md) ; [reproduction and caveats](experiments/010-bank-set-springhouse/VERIFICATION.md) ; [measurements](experiments/010-bank-set-springhouse/geometry.json).
- Restructured 009-B's hypothesis into a locally drawn joint-influenced cavern with an original irregular natural rock outline. A damp fracture leads to an inferred seep at a bedding contact; human occupation cuts a bank-set collection chamber rather than placing a disc on the floor.
- Explicit 1.85-m-threshold portal, tested route centerline through the actual opening, 1.57-m-wide stair, five 0.25-m risers, accessible normal-stage service platform, basin and buried gravity outfall.
- **Counterfactual:** removing the bank cut restores 33.50 m² of rock and eliminates 7.54 m² of basin footprint and 3.51 m² of service floor. This is a measurable local dependency, not proof of a good architectural whole.
- **Water:** designed outfall at 20.45 m exceeds assumed normal receiving river level 20.15 m by 0.30 m. An assumed flood tailwater at 22.10 m reverses the outlet and overtops the basin rim at 21.70 m, inundating the 21.80-m working floor by 0.30 m. Upper threshold 23.05 m stands 0.95 m above *that single modeled tailwater level*, not a modeled regional flood surface.

## Verified work

- **18 local tests passed**, including deliberate negative mutations of false geological contact, no damp-wall clue, masonry collision at the doorway, failed stair connection/rise, normal submerged floor, backwater and outfall failures, ineffective excavation, and stage-1 chronological integrity.
- Generator emitted 3 vector-only SVGs and geometry.json. All were parsed, rendered with CairoSVG at 1450 pixels width, visually inspected and corrected. Stage 1 no longer shows future waterhouse construction; enlarged inset makes the later doorway, basin and stair legible.
- The canonical files and generated SVG outputs are committed to GitHub. All 11 source, report and evaluation files were transferred as **exact local Git blob matches**; regenerated drawings and reports are deterministic locally.
- [Repeatable verification workflow](.github/workflows/verify-springhouse.yml) committed; **its actual hosted run status has not been independently confirmed**. A full canonical repository checkout was not executed in the local container.

## Judges

**Logos lens: REJECT.** The springhouse detail communicates actual use and flood behavior, but the overall cavern is a sawtoothed diagonal stream with one architectural notch. It lacks readable interlocking chambers, distinguishing geology, elevation relationships, route decisions and real cartographic craft.

**Alexander lens: REJECT.** The working room is finally dependent on its rock cut and seep. Nevertheless its rectangular footprint is too large relative to the historic 3.5 m by 2.5 m Monk's Conduit precedent, and the constructed center hardly strengthens the rest of the cave. No strong whole emerged.

See [Decision 0004](decisions/0004-a-cut-is-not-a-place.md). Preserve 009 and 010 as explicitly rejected research, not exemplars.

## Next task: experiment 011

1. **Stop extending the cave.** Work on a single approximately 15-metre fragment around the damp-wall clue and spring. Refine it as a real three-dimensional geological and built center rather than a more detailed sawtooth tube.
2. Model a locally specific bedding contact, an overhead load-bearing rock pier/ledge, sediment shelf and seep, with a physically connected cross-section, not the 010 schematic projection.
3. Derive the minimum collection enclosure around the spring. Test counterfactuals moving the worker platform, pier, springbox and outlet; if none damages the place, reject.
4. Do one proper flood-envelope study across the occupied cave fragment, not a lone downstream tailwater number, then test the route for continuous clearance in plan **and** section.
5. Compare the form and human use directly with Monk's Conduit and Dyson Logos's *Tiered Pools Cave* and *Grey Waters Cave*. Reject anything unconvincing under either judge, even with clean tests.

**Milestone M2 remains unmet.** A technically rigorous local hydrology study is not yet an exceptional dungeon map.
