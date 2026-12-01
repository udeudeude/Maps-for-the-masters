# Experiment 006: a water-lifting house, not just a flood refuge

**Status: geometric and vertical water-lift hypothesis demonstrated locally; functioning installation and finished map REJECTED.**

Experiment 005 located the purported upper collector **5.78 m horizontally away** from water. Experiment 006 retains 005's geology and circulation and introduces a physically interpretable connection: a low-head inclined Archimedean screw whose lower end is in the spring pool, with an outlet at the flood-safe shelf.

Unlike an arbitrary room or an invented connector, both plan endpoints are computed from the **entrance-reachable, clearance-eroded high shelf and spring pool**. The axis must remain within the cavern void; the source end must sit below normal water; the outlet must clear the proposed flood level. A vertical section uses the same numerical scale horizontally and vertically.

## Reproduce

Requires Python 3.11 and Shapely 2.1.2, plus CairoSVG for optional rendering:

```sh
cd experiments/006-screw-waterhouse
python -m unittest -v test_geometry.py
python build.py
```

The source imports `../005-collector-ledge/build.py` without changing its original geometry. The output is three stage SVGs and `geometry.json`. Stage 3 and the JSON report are committed. The [GitHub verification workflow](../../.github/workflows/verify-waterhouse.yml) tests the canonical repository checkout and checks that regenerated stage 3 and JSON are byte-identical.

## Derived dimensions

| Quantity | Model |
|---|---:|
| Horizontal run | 4.311 m |
| Lift | 2.400 m |
| Screw length | 4.934 m |
| Inclination | 29.106 degrees |
| Normal source surface | 18.00 m |
| Intake | 17.85 m |
| Outlet | 20.25 m |
| Hypothetical flooded source | 19.15 m |
| Outlet freeboard above flood | 1.10 m |
| Guaranteed dry approach width | 1.50 m |

The proposed machine, shown by a heavy centerline on the plan, is **not** pedestrian floor. The plan and vertical section do not constitute a civil/structural engineering design.

## Remaining rejection criteria

A screw pump is sensitive to large changes in inlet level; a 1.15 m flood rise may change or prevent pumping. FAO also describes a **two-person drive** for traditional screws lifting more than 0.6 m. This sketch has not established two-person operation, machine diameter, bearing support, cleaning access, a receiving basin, overflow, rock stability or a historical construction sequence. It cannot be accepted as a fully functional water house without those.
