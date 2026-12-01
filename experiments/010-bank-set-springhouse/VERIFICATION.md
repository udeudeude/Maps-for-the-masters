# Experiment 010: local verification

Executed using Python 3.13, Shapely 2.1.2, CairoSVG 2.8.2 on 2026-12-01.

- `python -m unittest -q test_geometry.py`: **18 tests, OK.** Included six+ deliberate failure cases: false geological contact, false damp-wall clue, masonry-door collision, separated stair, false stair rise, false normal outlet head, normal-submerged platform, inadequate flood freeboard, missed stream outfall and arbitrary excavation.
- `python build.py`: generated `geometry.json` and three deterministic, parseable vector SVG drawings.
- All three stages rendered with CairoSVG at 1450 pixels width. The rendered full stage was visually inspected. A first iteration revealed that a thin excavation outline sealed the actual drawn doorway and that the approach centerline crossed masonry: both were fixed, and a doorway-clearance assertion was added. An enlarged plan inset now makes steps, basin and doorway legible. A later visual audit caught the stage-1 section mistakenly revealing future construction; corrected the stage separation and added a regression test, and restored the pre-cut contact trace.
- The model catches potential **0.30 m inundation** of the working floor when river tailwater is 22.10 m, even though the entry remains above that assumed level. This is not a proof of flood-safe access.
- Counterfactual rock restoration removes a substantial part of both basin and service platform by actual polygon difference.

**Non-claims:** No geotechnical roof proof, flood-field simulation, hydraulic-loss calculation, structural masonry design, basin maintenance, water quality or copy of a published map. In particular, the section diagram is constructed on the same elevation datum but is not a true surveyed section through rock.

The generated files are accepted as an *experimental archive*, not as quality exemplars. Read-back commit verification should be recorded only after actual GitHub retrieval matches the local sources.
