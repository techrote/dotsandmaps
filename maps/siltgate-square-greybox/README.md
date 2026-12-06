# Siltgate / flooded mine and temple

**2,048 × 2,048, one native Workbench save.** This is an intentionally
plain greybox, for judging length, vertical rhythm and route choices
before adding art. The surface is only a short arrival.

## Play

1. Extract the ZIP one folder inside the [matching Strata 004 build](https://github.com/techrote/cybersand/actions/runs/47543238216/artifacts/15942259278).
2. Double-click **Open 01 - Siltgate Square Greybox.bat**, then press **P**.
   The launcher uses a new save slot. Play-only Comfort remains on.
3. Fly Arcadelander down to the upper fork. Left/down is the winze and
   flooded gallery; the upper crosscut leads to a longer dry ventilation
   route. Both rejoin under the temple sill.

The sealed shortcut is the pale horizontal repair at **x 954, y 704**,
below the upper crosscut. To test it, pause with **P**, choose **Eraser**
in Workbench, set brush radius **24**, drag across the repair from
**x 922 to 986 around y 704**, then unpause and take the narrower opening.
This version proves the shortcut with the ordinary terrain editor, not
an automatic trigger or a one-shot weapon. You can reload the save to
restore the repair.

Water is placed in a single trapped basin below its lowest sill. Neither
route requires submerging the flyer.

[Route diagram](siltgate-route-guide.jpg) is a schematic, not a capture.
The native route and excavation receipts are separate.

Pinned evaluator source: `3af38ea9635445c4e415fef8acd688859fd26649`.
Native scripted controls and packaged launcher checks execute on Linux.
The Windows BAT itself is not tested here.

The [authoring source](source/) regenerates the same placeholder geometry
and routes. Set `ENGINE_PROJECT` to the Godot workbench checkout at the
pinned revision for the Linux witness. The source package does not
include the evaluator executable.
