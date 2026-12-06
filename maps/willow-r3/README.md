# Willow Country: The Backwater

An independently playable **2,048 × 1,024 Willow Country study** for
Foldlands. This is a replacement design, not a global recolour or a claim
that all sixteen sectors have already been redone.

Take the downloaded ZIP, extract it one folder inside the pinned Strata
004 build, double-click **Open 01 - Willow Country - The Backwater.bat**
and press **P**. The save name is new; your Foldlands R2 saves are untouched.
Arcadelander is the pilot. Play-only Comfort remains the default. The
Windows BAT itself was not exercised.

## Why this looks different

Old Slate 49 was literally shaded in staggered courses. The emitter was
using a masonry material, not natural bedrock. This study rejects it.
The upper material is weathered earth; the hills have a deeper hollow
and a shelf, with irregular exposed basalt/clay outcrops and buried
stone lenses. There are no continuous decorative bands. A swatch comparison
in the stock material shader allowed the palette to be checked in-engine.
[Slate-course implementation](https://github.com/techrote/cybersand/blob/3af38ea9635445c4e415fef8acd688859fd26649/godot/shaders/material_palette.gdshader#L1124-L1129).

The plant reference was checked visually against the
[UTAD Botanical Garden willow photograph](https://jb.utad.pt/especie/Salix_babylonica)
and the [JC Raulston Arboretum’s photographs](https://jcra.ncsu.edu/resources/photographs/results.php?page=19&pageNum_photographcollectionrecordset=2&search=weeping&totalRows_photographcollectionrecordset=2705).
The intended subject is a mature weeping willow, *Salix babylonica*:
a broad spreading crown, branching low from a substantial trunk, with
long sprays that fall downward and break unevenly around gaps. The
photographs are references; their pixels are not in the map.

The water is one connected **backwater**, placed by its actual stage at
both rock banks. It is not a designed dam break. The willows are native
Wood/Oak and Plant, set well back from wet columns. The dry sand fans
punctuate exposed slopes rather than cover the map or obstruct the river.

## Exact evaluator

The Workbench pin is CyberSand
`3af38ea9635445c4e415fef8acd688859fd26649`, Godot 4.7.2 / Rapier2D
0.35.2. [Matching Strata 004 evaluator](https://github.com/techrote/cybersand/actions/runs/47543238216/artifacts/15942259278).
The playable opening, rendered canopy, water witness, and ordinary-input
pilot replay are recorded separately so one cannot stand in for another.
