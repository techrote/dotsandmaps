# Why the rear still jumps when parallax is zero

Pinned evaluator: CyberSand `3af38ea9635445c4e415fef8acd688859fd26649`, probed with Godot 4.7.2 Linux headless. Engine was not modified.

## Confirmed cause in the projection

- `godot/scripts/depth/workbench_strata_presentation.gd:294–307,510–513` floors the requested camera in **world cells** and places the decorative planes using that origin. The rear TextureRects filter nearest (line 98).
- `godot/scripts/depth/depth_compositor.gd:176–181` sets the effective parallax factor to exactly one when the authored global strength is zero. Optical mask displacement from depth also goes to zero (`strata_optical_renderer.gd:119–124`). This does **not** change the rear origin.
- `godot/scripts/pixel_camera_transform.gd:17–30` instead rounds Play translation in **physical framebuffer pixels**. `godot/scripts/main.gd:5038–53,7248–55,7268–75` shows the common Play/presentation camera mapping and resolved origin used for actors.
- These are separate quantization choices. Even identical material coordinates in two planes can slide relative to one another and snap back during a single continuous camera move. At common zooms the rear can stay still through several requested positions, then jump by one full cell. Disabling traditional parallax never makes those origins equal.
- Separately, selected-actor follow takes its target from the accepted presentation (`main.gd:5002–21,5146–58`; `shared_workbench.gd:1938–55,2118–19`). An uneven target or submission could produce a *common* jump visible even with rear scenery off. This is a possible additional cause, not measured on the owner's machine.

## Measured synthetic frames

`camera-test.gd` prepares the production rear presentation, calls its real `layer_to_screen`, and compares a static same-coordinate landmark with the production Play mapping. The test sends quarter-cell requests across two full cells, at four screen scales and zero parallax. It also checks that a hidden rear leaves Play visible.

| Framebuffer px / cell | Peak absolute rear-to-Play difference in this sweep |
| --- | ---: |
| 1 | 1 px |
| 1.5 | 1.5 px |
| 2 | 2 px |
| 3 | 2 px |

At 2 px/cell the first five frames project the landmark to rear x = `158,158,158,158,156` and Play x = `158,157,157,156,156`, though the camera moves exactly 0.25 cell every request. This is native Godot projection telemetry, not a GPU capture, replay, live frame time, or Windows test.

Reproduce from the worktree containing `foldlands32-r2` (adjust engine location if unpacked separately):

```sh
XDG_DATA_HOME=/tmp/foldlands-camera-audit/data \
XDG_CONFIG_HOME=/tmp/foldlands-camera-audit/config \
XDG_CACHE_HOME=/tmp/foldlands-camera-audit/cache \
godot --headless --path "$PWD/strata-techn0006/engine/godot" \
  --script "$PWD/foldlands32-r2/camera-test.gd"
```

## Map-side response and evaluator follow-up

- Save `presentation.enabled=false` to default to the authoritative Play plane. The authored rear cell data need not be removed or baked into collision. `effective_visible()` takes exactly the Play-only path in that case (`workbench_strata_presentation.gd:339–347`); an explicit alternate is flat mode with active Play, not flat mode with any other layer active. To opt in again without resetting the scene: **STRATA Theatre → Layers → Layered presentation**, with **Stack · all visible planes** selected.
- A quiet solid/low-contrast rear mode can make relative slip less noticeable but is not a repair. Frozen rear clocks and zero parallax avoid material animation and intentional relative movement, respectively, but neither fixes the whole-cell snap.
- Free camera with no pan makes a useful fixed-anchor diagnostic. It avoids movement of a static background, not the mismatch during a deliberate pan. Workbench has **Free camera**, **Follow selected**, and **Overview**; saved native Workbench camera modes restore at `shared_workbench.gd:904–913`. Fixed Free camera is less suitable as the default for a voyage.
- For an owner-side check, record three short clips of the same clear coastal section at the same zoom: paused Free-camera pan with rear on, same pan with rear off, and a normal Follow flight with rear off. Track one solid Play lip and one static rear edge in the first clip. Variable difference diagnoses differential slip. Remaining uniform cadence breaks with rear hidden do not. The existing Workbench engine lab **Trace poses: manual** captures per-submission camera requests/presented positions, follow source step/held and body projection at the real submission boundary (`workbench_engine_lab.gd:239–243,395–426`; `main.gd:5400–55`).
- A future **engine** fix is to pass the exact submitted Play camera mapping/common presentation origin to the rear adapter and form any deliberate depth offset from that single accepted frame; test zero-parallax rear/Play alignment under fractional zoom and window transforms, bounded edges, pan, Follow and reversed direction. No map option can switch the pinned rear adapter to that camera.
