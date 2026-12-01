# Current state

Updated: 2026-11-30
Status: **No architectural map promoted.** Experiment 001 rejected.

## New work
- Experiment 002 source committed at experiments/002-topology-prototype/build.mjs.
- The script defines named navigable regions, explicit connections, overlap assertions, reachability and a graph-cycle assertion, then emits three stage SVGs.
- A separate local Shapely prototype has been executed successfully: 10 explicit region links pass positive-area intersection checks, one graph cycle is detected, and three SVGs were generated and rendered. Its files are available in the conversation but **not committed to this repository**.
- The local rendered third stage remains architecturally weak: a rectangular bypass, ambiguous hydrology, and an unconvincing bridge. It is not accepted.

## Caveats
- Experiment 002's JavaScript source is committed but has not yet been executed from the GitHub copy. Its rectangles are bounding proxies, not polygonal floor geometry. Its overlap test is necessary but insufficient for actual traversability.
- The local Shapely source and rendered SVGs must be imported and independently verified before they become canonical.
- Neither method proves wall thickness, hydrology, or excellent architecture.

## Next work
1. Execute the committed Node prototype and preserve actual outputs.
2. Import the locally verified Shapely prototype as the geometry engine.
3. Upgrade topology from bounding boxes to exact polygon intersections and portal clearances.
4. Replace imposed bypass geometry through constraints from real underground architecture.
5. Compare against reference maps and reject unless both judges identify meaningful gains.

## Automation
Hourly automation not yet active; scheduled GitHub write access remains untested.
