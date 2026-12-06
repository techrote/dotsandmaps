# Native materials, layer ownership, and lighting

Use the [material atlas](../material-atlas-12-26.png) for visual reference, then confirm the native material ID, physics capability, and shader appearance in the chosen engine. A representative Sandmappers colour is not a physical material or a faithful shader preview. Select new materials by semantic role first: structural plates are hard and stable; roots, lamps and phantom arches are generally decorative; water is actual simulated Water unless deliberately marked scenic.

| Plane | Role | Do not do |
| --- | --- | --- |
| Play | Actual terrain, collision, actors, and live materials | Do not substitute scenic glass for Water just to match an image. |
| Scripted | Nearest decorative equipment, growth, trim, shutters and light regions | Do not mark a decorative rail as walkable. |
| Effects | Middle-distance framing, bridges that are merely scenery, ring ribs, cascades marked scenic | Do not obscure Play edges with confusing lookalike routes. |
| Background | Far silhouettes and sky with no gameplay authority | Keep high contrast details sparse. |

Judge material capability from the exact catalogue, not the name or a colour swatch. Even a seemingly structural material can turn out to be mobile or interactive. Adjacent wet cells and plate re-skins warrant a containment/contact check. If artwork must preserve the same routes, compare occupancy, spawn, route points and water mask. For a wholly scenic pass, try for exact Play material fingerprints, not just similar geometry.

## What made Last Light more cohesive
The original appeal wasn’t detail count. It came from protected rooms set off against the cold outside, connected by one believable structure. The early weathering pass made surfaces more interesting but left rooms feeling like disconnected displays. Last Light introduced connected rear support spines and three distinct focal shelters: cool green conservatory, amber workbench nook, and a softer seed archive. Repeated lamp housings, trim and planters link them. Keep areas quiet between focal rooms. Shield scenery and living spaces from unbroken exterior voids with depth, not necessarily collision.

Native version-3 scene optics and bounded authored atmosphere effects are editable presentation, not physical illumination. Last Light used twelve local regions for shafts and light pools; the project’s exact limits are version-specific. It also disabled optical grading on the far plane after an actual shader capture turned the blue planet grey. Do the whole-map value review before adding texture, then repeat at player zoom. An editable pool should anchor to a physically believable fixture, not look like a floating filter.

## Known mismatch worth stating
Stock Play Water is simulated but does not show all the submerged detail a concept can portray. Own this limitation in the notes. Keep actual basin walls and retest the water after a useful interval rather than painting a convincing fake pool. See [the Biosphere case study](../maps/orbit-0001/README.md).
