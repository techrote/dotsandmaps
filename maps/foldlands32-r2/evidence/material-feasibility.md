# Foldlands live material feasibility at pinned 3af38ea9

## Native source findings

This is specifically the Linux-folded evaluator's CyberSand source pin `3af38ea9635445c4e415fef8acd688859fd26649`; newer biological catalogue/adventure features are not inferred. “Hard” below refers to the static native collision-authority bit, not whether a grain or fluid can otherwise interact with a player or tool.

| Play material | Native behavior | Hard | Art/runtime implication |
|---|---|---:|---|
| 11 Plant | Immobile, no displacement or gravity in its kernel. Every newly painted cell comes with 32 growth energy. Growth can target any Moore-neighbour Empty, Water or Fungus, splitting the remaining energy between parent and child and consuming a unit. No root, light, watering, or facing test; unsupported air behaves like soil-adjacent foliage. It stops when out of energy or all eligible neighbours are gone; remaining energy can become trapped inside a crowd. There is no ambient decay. It can ignite and burn away, be extinguished next to Water while burning, or be eaten by mites. | No | Sparse twig-tip/ground-cover seed patches. Hard tree trunks/surfaces must be a different material. Do not naturally “water” it inside a channel unless consuming that channel is desired. Filling solid green silhouettes with active Plant could widen them unevenly and wake many cores at once; preserve inert decorative silhouettes and measure a live patch. |
| 7 Wood, 83 Oak Log | Immobile, stable unburnt; combustible near Fire/Lava/Spark/Molten Glass according to the simulation reactions. | Yes | Real truncated trunks/roots need clearance; trunk branches crossing navigation volumes are obstacles. Keep dry trees clear of the caldera. |
| 97 Moss Wall | Immobile solid and combustible, no Plant growth kernel. | Yes | Good resting moss on a stone surface or its scenic counterpart; not a soft/traversable substitute for actual Plant. Mossy Cobblestone 42 is a stable hard noncombustible substitute by descriptor where a rock-supported green patina is wanted. |
| 2 Sand, 14 Dust | Both genuine powders with gravity; Sand is dense granular load support. Dust has substantially lower density and a distinct dust kernel; keep it away from Lava/Fire if persistent sediment is wanted, as ignition can change it to Fire. | No | Place in shallow natural pockets and let native movement shape a slope. Avoid an authored shelf of suspended grains. “No hard surface” isn't an assertion that granular material is inert to gameplay. |
| 3 Water, 24 Brine | Mobile; Water has quantity/solver behavior, Brine uses yielding-liquid kernel with different density/flow. | No | Ordinary running paths/basins need true native containment. Avoid treating Brine as just dyed Water or promising the same leveling or chemistry. Count liquid units if claiming conservation; changed occupied cells alone are not volume. |
| 8 Lava | Mobile, viscous/yielded lateral flow, ignition and ice melt; actual Lava+Water rule converts the pair to Stone+Steam. | No | Give it a separate stone basin and check downstream quench/contact after real ticks. Not all decorative orange pixels need to be live Lava. Stone 13 itself is mobile powder in this pin; use immobile geological IDs for the retaining geology. |

Source trails: `native/include/cybersand/material.hpp` (descriptors); `native/include/cybersand/material_capabilities.hpp`, `native/src/material_rules.cpp`, `native/src/world.cpp` (hard mask); `native/src/world.cpp` (`RuleKernel::Plant`, `RuleKernel::Combustible`, `RuleKernel::Lava`); `native/include/cybersand/interaction_rules.hpp` (lava-water contact); `godot/scripts/rapier_physics_bridge.gd` (matching fallback). Plant's local growth energy accounting caps descendants from a fresh 32-energy cell at 32 in the absence of other writers/reactions, but neither radius nor final shape is fixed.

## Reproduction

From the pinned engine checkout, build the standalone `material-probe.cpp` beside this note against the stock native simulation files (no engine change):

```bash
c++ -std=c++20 -O1 -pthread -I native/include /path/to/material-probe.cpp \
  native/src/{world,material_rules,scheduler_geometry,settled_world_discovery}.cpp \
  -o /tmp/fold-material-probe
/tmp/fold-material-probe
```

This checks actual native World ticks with the default WorldConfig and reads its Rapier-facing hard-surface bitplanes. It is deliberately not a complete map test, not a live Workbench actor-collision replay, and not a comparison of liquids under optional solver policies.

## Measured stock native run

`material-probe.log` exited 0. The live hard-surface mask was `0 1 1 1 0 0 0 0` in Plant / Wood / Oak Log / Moss Wall / Sand / Dust / Brine / Water order, with a false Lava predicate. A single floor-adjacent Plant reached 25 cells before tick 64; a distinct seed suspended in air reached 28. Both retained their original cell and were unchanged at the recorded tick-64, 128 and 256 checkpoints (8 and 5 total energy remaining inside their respective clumps). Under sustained native Lava contact the separate Plant registered burn state 48 by tick 4 and continued burning at tick 256: frequent ignitions can refresh the timer, so immediate disappearance while touching Lava is not assured. Wood, Oak Log and Moss Wall each remained one live cell in their protected controls. Sand, Dust, Brine and Water reached retaining floor y=100 from y=33; Lava reached y=100 from y=36. Water occupied more cells as it redistributed; the test makes no mass-change claim.
