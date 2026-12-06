# Ringlight Expedition

One continuous native **2048 × 512** alien-coast map for CyberSand Strata 004:
Nacre Launch → Sailhead → Glassrain → Lantern Grove → Fossil Gate → Blackglass
Reach → Aurora Saddle → Ringlight Haven. No screen teleports, duplicated hub
bays, or side-by-side imported scenes.

## Open and fly

1. Extract the [matching Strata 004 evaluator](https://github.com/techrote/cybersand/actions/runs/47543238216/artifacts/15942259278).
2. Extract [the map ZIP](ringlight-expedition-windows.zip) into a folder inside
   that evaluator root, with all its contents together.
3. Double-click **Open Ringlight Expedition.bat**. The launcher refuses to
   overwrite any existing save with different bytes. It normally starts paused.
4. Press **P** for Play. The default pilot is **Arcadelander / Vector Rush**.
   Explore left to right, using the grove pad as a halfway landing and stop.
   Fly under the fossil roof or climb over it. The yellow fault bands are
   scenery, not blockers. Look for the cyan dock line below the twin beacons.

Exact evaluator source: `3af38ea9635445c4e415fef8acd688859fd26649`,
Godot 4.7.2, Rapier2D 0.35.2. This map needs its version-3 STRATA reader.
The launcher and save were exercised with the matching Linux engine; actual
Windows batch execution and human piloting are not claimed.

## Why the coast is continuous

The eight donor artworks were cut into overlapping contours by hand. The
[comparison board](ringlight-collage-comparison.jpg) shows the manual collage,
the whole-image art pass, and two local edits on specific seams. Neither
generated image is included as scenery in the editable map. All four
native planes are material cells. Colliding terrain, solids and initially
falling masses are in **Play**; the distant horizon, color effects and
scenic linework are in static **Background**, **Effects** and **Scripted**.
Every camera-relative STRATA parallax multiplier is zero.

The panorama supplied the shared coast and broad light progression. The
local crop edits provided a fractured limestone roof into Glassrain and
bands of volcanic rock sweeping out of the fossil vault. I did not use
the generated vertical cave to define the route or copy its stairs. The
native map instead uses one open cross-country route with a supported stop,
a real overhead obstacle and a way around it, liquid and powder areas
below the flight line, and a rise before the final approach.

[Reference paths and source checksums](concept/reference-manifest.json) ·
[Crop coordinates and feathered overlap masks](concept/collage-placements.json) ·
[Native authoring source](build.py) · [Route witness](witness.gd) ·
[Qualification](evidence/qualification.md).

## Reproduce

- `python build.py` regenerates the four-plane input; add `--blockout`
  for the pre-art flight step. Run with Python, Pillow and NumPy.
- Set `ENGINE_PROJECT` to the pinned evaluator source's `godot` project
  path and use its matching native addon. Then run
  `REEF_OPTICS=1 bash run.sh create reproduce`, followed by
  `bash run.sh reopen reproduce` and `bash run.sh overflight reproduce`.
  Use a graphical display for `bash run.sh capture reproduce`.
- `python pack.py setup-ringlight-expedition.json` rebuilds the ZIP.
- In `concept/`, `python collage.py` downloads and checks the eight
  originals. `python compose.py` reconstructs the manual montage and
  two crop inputs. The ImageGen outputs are preserved as artifacts.
