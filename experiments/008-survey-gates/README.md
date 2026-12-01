# Experiment 008: a survey gate is not a solution

**Decision: ACCEPT an error-detecting model and its legible explanatory section; REJECT it as an architectural map or a complete water installation.**

Experiment 007's intake at elevation 17.85 m was exposed at a hypothetical low spring stage of 17.50 m. Simply lowering the inlet to the low-water surface would still fail: it requires submergence. Under an **illustrative**, nonstandard 0.10 m intake submergence, the inlet must be at or below 17.40 m. Under a second assumed 0.10 m bottom clearance, the source bed must lie at or below 17.30 m. There is no bed elevation in the existing model.

This means we have **two independent missing decisions**: define a credible pool floor and inlet clearance; define the downstream receiving route and invert for basin overflow. The script deliberately represents absent evidence as null, not true.

## Reproduce

Python 3.11+, standard library only, from a repository checkout:

```sh
cd experiments/008-survey-gates
python -m unittest -v test_geometry.py
python build.py
```

Reads committed `../007-suction-station/geometry.json`; writes `geometry.json` and genuine vector `section.svg`. The section uses equal horizontal/vertical metric scale for the documented 4.311 m *plan* run and hypothetical elevations. It is **not a surveyed section or real pipe trajectory**. It intentionally draws no fictitious source bed.

## Results

- Original first usable water stage: **17.95 m**, assuming 0.10 m submergence.
- Modeled low water: **17.50 m**. Original inlet: **0.35 m above water**.
- Required inlet lowering from original position: **0.45 m**.
- Maximum allowable hypothetical bed elevation: **17.30 m** under assumed bottom clearance.
- At low stage, static suction lift would be **3.15 m**, still within the earlier assumed suction limit. The problem is immersion, not atmospheric suction head.
- A *proposed* overflow invert at **20.30 m** sits below the modeled 20.40 m basin rim and above its 20.05 m bottom. There is **no surveyed drainage route**. An example 1% minimum grade does not establish an outlet, rock excavation viability, flood backwater safety or noninterference with the high approach.

## Scope and restraint

Tests with invented bed and drain survey inputs demonstrate the checker, not site feasibility. No engineering standard, pump stroke, inlet sediment protection, hygiene, outfall location or support has been confirmed. The true site is fictional: calling for a physical survey here actually means that **we have not designed the geology**, which is a more consequential architectural failure than another missing pump detail.

The source geometry and graphical quality of 005 remain substantially unchanged. Do **not** promote this diagram into a map.
