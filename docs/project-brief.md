# Project brief: portrait canvases

**Status: the owner approved the three pilots tracked in [workshop issue #1](https://github.com/techrote/dotsandmaps/issues/1).** See the [pilot packages and exact qualification](../maps/portrait-pilots/README.md). This does not authorize a wider production batch or engine work.

The goal is original, playable CyberSand sandmaps with extensive verticality. Start from genuine Architectural Generator outputs, then develop their visual language with image generation and hand-author the native canvas. The first batch contains one pilot for each approved theme. Use the tested pilot kit per map, not one mandated mover for every lane.

## Defaults for new maps

- **Pilot: Arcadelander (Vector Rush, `arcadelander`).** Make it the saved starting pilot and select it in any launcher. Size and verify routes with its real hull, steering, thrust, braking, and loaded assembly. Other actors can be optional.
- **Presentation: static STRATA depth.** Keep the authored planes, but set camera-relative parallax strength to zero by default. Use overlap, occlusion and material contrast for depth. Check a slow camera pan for unintended relative layer movement on the target evaluator; do not require an opt-in effect for play.
- These defaults are for new map work. Existing published saves and launchers are unchanged.

## Standing workflow for the portrait project

1. Generate architecture in Workbench. Prioritize the final twenty displayed styles, and use at least two styles from earlier in the same lineup in each piece.
2. Render what GEN makes. If the composition needs it, crop and collage at a declared scale and preserve the unmodified source frames.
3. Give the resulting architecture render to imagegen for detail, stronger silhouettes, weathering, lighting and atmosphere. Keep the original camera and essential route structure.
4. Use that result as reference, not as a playable file. Author and edit genuine Play plus three scenic panes, and test the map with the intended controls.
5. When targeted polish is needed, feed an actual work-in-progress view or tight feature crop back to imagegen as a visual reference, then implement the selective changes in native materials.
6. Deliver the native map, exact evaluator and installation instructions, design/evidence notes, full rendered map, route diagram, and player-scale views.

Use this repository for map work. Keep the CyberSand engine read-only unless a later explicit brief says otherwise. Do not copy user-supplied private artwork onto this public repo. Do not open a separate Work or Codex task as part of this workflow without the owner's applicable authorization.

## Ultrawide natural landscapes

Use distinct material themes and a lateral journey, with short vertical moves rather than a whole-map shaft. Start with a true 4:1 native canvas within the target evaluator's bounds (2048 × 512 on Strata 004). Give the selected Arcadelander a dry open route and a more deliberate route with different terrain, landmarks or approach rhythm. Prototype the real route and stock physics before committing the art.

For art direction, assemble several credited actual Sandmapreference images into a new photocollage and feed that collage to ImageGen. Archive the collage, provenance, and generated visual reference. The result can suggest material palette, atmosphere and memorable formations, but must not set the playable geography. Build STRATA by hand in the actual supported roles, with fixed relative registration by default. Use real Water and powder only where they make the landscape legible and keep recovery available after material settlement.

See [Ultrawide Landscapes](../maps/wide-landscapes/README.md) for exact packages and evidence. The prior portrait work and save defaults are unchanged.
