# The Foldlands

**32,768 × 1,024 authored native cells.** A freehand side-view journey from
willow hills into a parched desert, over high folded mountains, through
Mount Doom and the Glass Caldera, down to the Deep Dive Pool, under a
collision-bearing Crystal Cave roof, and out onto the beach and sea.
No buildings, docks, stairs, machinery, prefab windows, image slabs, or
imported generative scenery.

## Load in CyberSand

1. Download and extract the [matching Strata 004 evaluator](https://github.com/techrote/cybersand/actions/runs/47543238216/artifacts/15942259278).
2. Extract [the Foldlands ZIP](foldlands32-strata004-windows.zip) into a
   folder inside the evaluator directory.
3. Double-click **Install All and Open 01.bat**. It verifies the evaluator and
   will not overwrite a differently edited save. Press **P** to play.
4. Open the next numbered sector with its BAT, or enter the exact label
   from `SECTOR-LIST.txt` into the same Workbench and click **Load start**.

The source is one continuous set of global material coordinates. The
stock evaluator refuses single STRATA canvases over 2,048 cells wide, so
the shipped map is **16 adjacent 2,048 × 1,024 native saves**, not streaming.
Loads reset pilot and simulation state; they do not transport an ongoing
particle/actor session. The edges share the same global guide curves.
Camera-relative parallax is zero on all four planes. The default player
is **Arcadelander**. The authored through-route skims the dive pool’s air
pocket; it does not require underwater flight.

Evaluator source **`3af38ea9635445c4e415fef8acd688859fd26649`** (Godot 4.7.2
official on Linux, Rapier2D 0.35.2). Windows launcher execution and human
playfeel not certified. See [exact save checksums](save-checksums.json),
[qualification](qualification.json) and [runtime evidence](evidence/).

## What transferred from X11

X11’s strongest feature is directional detail: fine bands follow the broad
fold, vein widths change along the flow, and one or two bright materials pull
the eye across a mostly dark volume. The weakest bit to transplant would be
the composition’s dependence on artificial stair and room forms. Here the
folds guide the path without those props.

- Hand-drawn continental control points fix the playable horizon and the cave
  underside **before** decorative work. The depth of a basin or a saddle
  matters to the route; it is not a painted texture.
- At material scale: coarse volumes and matching sloped contacts, interrupted
  bedding fibers, then a few frost, oxide, organic and quartz highlights. No
  independent per-pixel static noise.
- The six authoring lanes vary long-distance rhythms. The hill/rock transition
  loses vegetation first. Rain-eroded desert terraces run into cold faulted
  ridges; the ridges descend into darker lava folds. The cave roof has a
  slanted slate-to-chalk contact rather than a vertical palette switch.
- Flight and shading are separate: rear material can suggest a root or
  deep cavity without changing the Play cells. Pale chalk/fracture marks
  are used to reveal forms, not signal a platform.

[Material atlas](foldlands32-material-atlas.png) ·
[Readable overview](foldlands32-overview.jpg) ·
[Observed route traces](foldlands32-routes.jpg). The atlas is an offline
material-code view, not a screenshot. Native shader captures are separately
labeled.

## Rebuild

The editable named saves are in the ZIP. For source edits, run
`python authoring/build.py` (Python, NumPy, Pillow), then set
`ENGINE_PROJECT` to the pinned CyberSand Godot project with the matching
native addon. Run `bash authoring/run.sh <label> create` to make a fresh
save, `reopen` to fly checked gates, or `capture` with a graphical display.
The layout and the per-plane material hashes are captured in `manifest.json`.
The launcher is ordinary Workbench glue, not a replacement engine.

For archiving the uninterrupted canvas, [download the four global
material-ID planes](foldlands32-global-source.zip). Those are lossless
32,768 × 1,024 data masks, independently decoded and checked against
every authored slice and every seam. Use the native save package, not
the masks, to play this version of Workbench.
