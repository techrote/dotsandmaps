# The Foldlands R2: Living Terrain + Comfort

Second edition of the hand-authored **32,768 × 1,024** Foldlands transect.
There are no manufactured structures. The whole landscape remains one
editable set of material-ID planes, but Strata 004 still opens it as sixteen
adjacent **2,048 × 1,024** saves. Sector loads do not stream particles or actors.

## Start

Extract [the playable ZIP](foldlands-r2-comfort-windows.zip) into a
folder inside the [matching Strata 004 evaluator](https://github.com/techrote/cybersand/actions/runs/47543238216/artifacts/15942259278).
Double-click **Install All and Open 01.bat**, then press **P**. The names in
R2 start with `fl2-`, so your original `fl32-` files remain untouched.
The installer refuses to replace a differently edited R2 save.

## What changed

- **Native Play-only at launch.** At zero parallax the rear origin still
  snapped by whole world cells, while Play snapped in framebuffer pixels.
  A native controlled sweep measured up to **2 px** of relative slip.
  Comfort hides the separately sampled rear presentation. It does not patch
  the stock camera or promise elimination of whole-frame judder or uneven
  Windows frame pacing. Old rear data remains available through
  **STRATA Theatre → Layers → Layered presentation**; turning it on may
  bring the unwanted slip back.
- **28 native foreground trees and shrubs.** The trunk/branch materials
  are real hard surfaces, while Plant 11 foliage grows without a hard
  collision surface. Rooted placement describes the artwork; the material
  kernel also grows Plant when suspended in air. The fixture saw Plant
  ignite against Lava, so authored hot areas are kept separate.
- **Much more active geology.** Across the first 15 sectors (excluding
  the already water-heavy Open Sea), powder rose **13,300 → 244,489**
  starting cells, and liquids **163,542 → 261,595**. These are stored
  material-ID occupancy counts, not mass or litres. Sand scree has broken
  heads and runout toes; Dust is in cool ash; the dive pool is filled to
  actual banks, and Brine Mouth has separate seep ribbons. Caves and
  nearshore rocks carry important detail in the actual Play plane.
- **No second baked renderer.** The attached views are in-engine samples,
  not concept art; [the offline material atlas](foldlands-r2-overview.jpg)
  is marked separately.

## Evidence and editing

[16-pass / eight-round review and rework record](evidence/pass-ledger.md) ·
[Camera diagnosis and limits](evidence/camera-note.md) ·
[Material feasibility](evidence/material-feasibility.md) ·
[Independent terrain review](evidence/review-terrain.md) ·
[Native check summary](evidence/qualification.json) ·
[Exact receipts](evidence/native-receipts.zip) ·
[Uninterrupted global source](foldlands-r2-global-source.zip).

Pinned CyberSand **`3af38ea9635445c4e415fef8acd688859fd26649`**.
Native witnesses ran with official Linux Godot 4.7.2 and Rapier2D 0.35.2.
Windows BAT execution and perceived motion remain for local testing.
The [authoring folder](authoring/) contains the reproducible terrain,
material fixtures, and Play witness. Its `build.py` uses Python, NumPy
and Pillow; `audit.py` and `clearance.py` additionally use SciPy.
The 32k ZIP contains data masks, not importable artwork or one oversized
stock workbench save.
