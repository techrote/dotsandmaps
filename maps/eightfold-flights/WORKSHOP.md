# Eightfold Flights: serial map-pack workshop

Owner request: three individually authored playable maps (one active workpiece at a time), all exactly 2048 × 2048, different mixtures from the actual last eight Architectural Generator styles. No in-map lettering. Target one convenient Strata 004 ZIP after all three pass. Do not start the next map until both playability and polish gates pass on the current one. Do not touch older work or its schedules.

Pinned, imported evaluator: 3af38ea9635445c4e415fef8acd688859fd26649.
Ordinary GEN menu order at that revision is recorded in receipts/picker-order.json.
Last eight: Megatruss Station, Cathedral Megaframe, Seeded Typology Megablock,
Metabolist Spine, Interlaced Viaduct, Rosework Gatehouse, Interlock Brutalism,
Suspended Arcology.

## Active workpiece 01: Spillway Relay

Native mix: Interlaced Viaduct 48 / Metabolist Spine 32 / Megatruss Station 20.
Seed 428171, origin 0,0; zone 128; corridor 12; doors and windows on; tunnels off.
Use the actual preview geometry as the structure, never as tiled decoration
surrounding an authored rectangle. Let the crossing lines dictate how the
player descends. Establish a dry start, a view into the basin, a low crossing,
and a return around the truss. An optional short route should rejoin the main
path and offer a different flying experience. Any spill or sediment must
belong to the site rather than being dumped into unused space.

Map 02 and 03 are unstarted. Candidate contrast: slow, enclosed Rosework +
Cathedral + Seeded Typology; broad air chambers from Interlock + Suspended,
with one contrasting style if the native preview earns it. Select numbers,
seed and choreography only when that map becomes active; don't generate them
now.

## Gate for each map

1. Record exact native recipe, screenshot and generator receipt; block out a
   complete course of distinct spatial beats with honest actor-scale clearance.
2. Refine silhouettes and hierarchy, foreground and materials. Nothing should
   need lettering or a color legend. Native shader shots at both zoom levels
   must be visually inspected, not only a palette render. Limit visual judder
   by starting in Play-only Comfort; any independent layers are opt-in.
3. Fly the exact named save using stock Arcadelander controls. Verify route
   and alternate, recoverable junctions and landing or valid exit. Read back
   material and actor behavior before/after simulation; no teleports and no
   visual-only claims of a working material feature.
4. Fix at least the actual issues brought out in play and art review, then
   rerun on the exact resulting save. Record known limits, save hash, workbench
   startup/reload, and a verified extraction/launch smoke. Linux validation is
   not Windows BAT validation. Save a native crop montage and an external route card.
5. Preserve the qualified editable save and no-overwrite Windows launcher.
   Save each release candidate durably before opening a new map. Archive 
   the final three in a single ZIP with a concise start guide, consistent look,
   and exact evaluator link. Don't inflate the count if one map needs more work.

## Workspace and continuity

- Current map: 01. Status: native 2048 preview verified (1,377,483 occupied cells; 256 receipts), initial route study written; no authored save or playtest yet. Next open map01/gen/overview.png and map01/blockout-mat8.png, inspect the stock module transitions and materially refine the basin, climb, entry and lookout. Then construct and test the first editable native save. No other map has started.
- Generating scripts and draft outputs sit under map01; later maps get distinct folders.
- Proven ordinary native save, tested flight controller, render witness and
  Windows launch template in the neighboring completed Stormwell Crossing
  workspace, plus its immutable source on GitHub. Reuse the harness, not
  the map geometry. A 2048 save precedent also exists in Siltgate.
- Use atomic ownership of the active-map slot to prevent overlaps at wakes.
  Keep a heartbeat only while working and clear it after checkpointing.
  Check and retire stale local processes; do not run competing generations.
- No resumption of historical Foldlands schedules. No Work/Codex mode.
