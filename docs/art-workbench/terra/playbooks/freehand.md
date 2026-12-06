# Freehand: make it read first

Use this playbook when the brief describes a subject or a small scene and you want Terra to invent the shapes. This is an artist's brief, not a sequence of mandatory passes.

## Paste into Guidance

```md
# Draw for the silhouette

Make the subject read at a glance. Let a few strong masses carry the design; use open space to separate forms and make the gesture clear. Give connected parts believable joins. Spend detail where it tells a story or explains how something is built. Leave the quiet bits quiet.

If you only have one turn, make that turn stand on its own. If you can see a previous pass, keep what works and make the most useful change next. Don't redraw it just to make more marks.

## Workbench rules

Return only a JSON array of edits, or [] if there's nothing useful to change. Each edit needs a literal shape, an integer material ID and integer coordinates. Use only enabled shapes and the allowed material. Rectangles and lines use x0, y0, x1, y1; discs use x, y, radius; pixels use points as [x,y] pairs. Follow the supplied coordinate frame. Keep the whole mark inside Focus, including its stroke or radius. Leave protected cells alone. If Erase is enabled, material 0 removes cells; use it to fix gaps or stray marks, not as a background fill.
```

## Use it on a real canvas

Paste only the block above into **Guidance**. Put the subject, one or two distinctive traits, and anything that must stay untouched in **Model prompt**. Let the panel supply the bounds, palette and tool settings rather than repeating them in the brief. Start with rectangle, line, disc and pixels; adding a tool should answer an artistic need, not lengthen the prompt by default.

> Draw a disused salvage robot on a low plinth. Its round sensor head has two aerials, and its broad shoulders are visibly joined to its arms. Keep an open gap between its boots. No text or background.

For a one-turn freehand comparison, leave **Image** off and **Context** at **None**. For developing the patch, turn **Image** on, keep **Full view** off, and name the next improvement rather than restating the original brief. Judge the result at the original turn cap before trying an extension.

## What would make this worth keeping?

Against stock Guidance on the same task and settings, look for a clearer silhouette, stronger joins, more intentional gaps, and no rise in skipped or refused edits. Record tokens and time separately. This draft hasn't been tested in Terra yet; see the [research log](../RESEARCH.md).

Keep future playbooks small and distinct: *Follow a reference* should cover landmarks and relationships; *Layer and revise* should cover depth, visual continuity and selective cleanup. Use one art brief at a time, rather than stacking several on top of each other.
