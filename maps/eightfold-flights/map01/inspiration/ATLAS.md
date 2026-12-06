# Spillway Relay material authority

Atlas: the user’s [64 × 64 material gallery](https://github.com/techrote/dotsandmaps/blob/c229dd4/material-atlas-12-26.png), captured with Godot 4.7 production palette. Local reference SHA-256 is f5b3b2952dc1d8779fed91eb063bd4380bde56beb3f32162c04dc2d7234a4aea. The native render is the final appearance check; reference illustrations have no material authority.

- 058 Reinforced Concrete: cool mineral aggregate, best for wet retaining faces, large piers and ribs. Avoid Slate 049 and plain Stone 013 for bedrock; the atlas shows repeating masonry.
- 098 Marble: pale with visible broken veining, not “white concrete.” Keep limited original arch faces only where a stone finish fits; repaint an industrial arch as 058 if the native image reads decorative.
- 062 Steel Plate: visibly segmented cool plates; use on service decks and bolted reinforcement, not on continuous mineral faces. 050 Wrought Iron and 117 Bare Iron read darker/finer and can carry hollow braces and silhouettes. 066 Steel Grating reads as mesh; verify occupancy and collision rather than assuming the pattern is permeable.
- 065 Rusted Steel is strongly orange under the native shader. Break up the oversized repeated bands: retain local wet-edge corrosion and joints; use darker 050/117 structural through-lines and 054 Verdigris Copper selectively where there is a copper return.
- 121 Frosted Glass looks milky and hides depth; restrict it to sidelight panes. 072 Dark Glass reads subtle and recolours convincingly in shadow; a glass texture is not proof of pass-through.
- 003 Water is blue and reactive; place a physically contained volume rather than using water-colored glass. 002 Sand is a loud gold; use selective light silt trapped on shelves, not warm-colored fill everywhere. 097 Moss Wall visibly resembles masonry with growth; use actual 011 Plant only with growth and encroachment checked, not as an all-over paint.
- 077 Cyan and 079 Amber have nearly white cores. Use a handful of short fixtures to mark turns or scale, never as letter shapes or floating design arrows.

Use the native GEN receipts and route blockout as geometry custody. A source color, ImageGen pixel, appearance name, or shader texture never proves collision, support, flow, light transport, or transmutability; check those in the actual engine before claiming them.
