# Cutting Room: Counterweight City (A07)

A registered architectural cutaway for the Portrait Atlas. This proof of concept does not modify or run CyberSand.

The exact A07 concept stays unchanged in Exterior mode. The cut designates only the face of the large building, while the sidewall, roof, hanging machinery, sky, right-hand tower and spans remain. An ImageGen edit using the full A07 source proposed the machinery, rooms and service spine. Its pixels are clipped to an authored aperture; changes elsewhere in the generated image are discarded. The façade uses exact source pixels and is treated as one separate optional-near occluder.

## Proposed authoring contract
- Keep walkable floor edges, the real doors, and collision on the native Play plane. Keep upholstery, masonry interiors and the hoist's noninteractive surfaces on rear scenery as appropriate. Foreground façade visibility changes must not modify collision or materials.
- Start with one named façade occluder and one spatial reveal region, not the entire near plane. Key it to the followed actor's world-space foot point, not screen space or camera. For engine implementation consider separate entry/exit margins, a short fade and a stable default exterior when there is no followed actor; the gallery only approximates the idea.
- The included pixel-space polygon and walk-through points are editable authoring notes, not geometry imported by Workbench. The upper bridge lands higher than the freight gallery. That gate needs a short lift or stepped landing before the route can be playable. The left shaft, stairs and middle bridge are the other joints to fit to the real mover.
- Closed composite is exactly the source pixels; the open image changes only within the face cut polygon. This holds at original alignment; do not use this cut as a free parallax layer.

`build_plates.py ORIGINAL.png IMAGEGEN_EDIT.png` creates registered RGBA PNGs and lossless WebP derivatives. In the PNG package compositing order is base → interior → façade. In the gallery the unchanged full original can also be used as the backdrop because the registered interior is opaque within its footprint.
