# Stormwell Crossing

One editable **1024 × 1024** map for CyberSand, authored from the exact
screenshotted GEN-007 starting setup. No lettering is drawn in the world.

## Play

Extract the whole ZIP into a folder inside the matching Strata 004 evaluator.
Double-click **Open Stormwell Crossing.bat**, then press **P** to unpause.
Arcadelander / Vector Rush is selected at the western berth.
Use **W** or Up for thrust, **A/D** or Left/Right to tilt. The launcher
starts in Play-only Comfort. Reopen to reset; the BAT will not overwrite an
existing save with different bytes.

The higher opening crosses below the suspended modules, straight to the
far berth. For the scenic route, dip into the open break below and left
of the suspended ring, skirt the cistern, then climb the broken moss racks
on the right. Both finish at the same cyan-edged berth. There is no
objective overlay, no mandatory switch, and no need to submerge.

Matching evaluator:
https://github.com/techrote/cybersand/actions/runs/47543238216/artifacts/15942259278

## Source and qualification

Source revision: 3af38ea9635445c4e415fef8acd688859fd26649.
GEN-007: seed 161803, origin 0,0; 1024 × 1024; zone 64; corridor 12;
tunnels off, doors and windows on. Suspended Arcology 50%, Interlock
Brutalism 30%, Overgrown / Ruined Construction 20%. The screenshot's
177,726 occupied cells and 64 source receipts match the recreated native
preview. The full settings are included.

The static background, effects, and scripted/decorative planes are
editable and retained, but hidden by default to avoid low-speed rear
sampling judder. Core composition, lighting accents, and navigation
are authored in Play. Comfort does not change simulation.

The route witness uses stock Arcadelander control inputs in Linux
Workbench; no teleport or direct force is applied. Rendering captures
are actual Workbench pixels. The Windows BAT has not been executed here.

## Reproduce the source

Use an imported checkout of the pinned evaluator and export its Godot project
path as `ENGINE_PROJECT`. Run `gen.gd` with `CYBERSAND_ARCHITECTURE_OUTPUT`
pointing to the local `gen` folder to write that exact baseline. Then run
`python layout.py`, `bash run.sh create`, `bash run.sh descent`, and
`bash run.sh high`. The optional graphical capture is `bash run.sh capture`
on a display with Godot's GL Compatibility renderer. Run `python views.py`
after capturing and `python pack.py` to build the portable ZIP.
