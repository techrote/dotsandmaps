# Native qualification

**Shipped save:** version-3 `CYSSTRAT`,
`56c09778c26b564975d1f0ebf9e4ba8797772407031a37b982eda66efd712176`.
Verified that the Windows ZIP carries that exact save. In the pinned 004
source environment the distribution launcher reopened that file as the
intended named setup, correctly selected Arcadelander and left it paused.
It observed all four layer transforms at 16 camera positions: **0.000
px relative error** with the Play position while the camera moved.

The pre-art **blockout** had the same route geometry and passed all 14 checks
for actual route goals. The graphical polish addressed a blank sky and
isolated-looking motifs by thickening the rear silhouette, carrying an
irregular mineral ceiling between regions, and adding hazy terrain behind
the haven without inserting collision. The v1 PNG is preserved as a
before view. The exact save's native Play hash, all starting setup fields,
and the Play plane match v1; only decorative plane cells were changed.

On the finished map a scripted set of **normal Workbench pilot controls**
flew the live Arcadelander through all 14 main goals, under the genuinely
colliding Fossil Gate roof. It landed and came near rest on the Grove pad,
lifted off under its own controls, and made an actual supported final
landing at Haven. No actor teleport or fake renderer. Recorded under-roof
time: 2626 native ticks. The separate above-roof trace shows the bypass
climb, roof clearance and return to Blackglass with the same two landings.
Both route traces are visualized offline in `../route-overlay.png`.

Water and sand moved into their separate catchments during the native
flight. At main arrival, 7634 cells toggled Water occupancy and 8146
toggled Sand occupancy; neither material was observed outside its
catchment at the final sample. These are material-ID occupancy counts, not
a claim of liquid volume or mass conservation.

Graphical Linux Compatibility (llvmpipe) capture on the exact save
completed 434 checks. Ordinary Scripted visibility changed world pixels
but did not mutate Play material cells. The captures use engine shaders;
the wide reference and seam edits are separate art experiments. Slow-pan
geometry was tested, not medical comfort. No Windows or human playfeel
claim. The optional Water Capsule is fitted; firing is not required for
either route and was not part of this map's acceptance.

Key records: `reopen.json`, `overflight.json`, `capture.json`,
`launcher.log`, `play-equivalence.json`.
