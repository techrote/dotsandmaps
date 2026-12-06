# Hand-cut: engrave, don't demolish

Use on a solid shell that already reads well in silhouette. Pick an interior Focus with several cells of real metal between the window and the outline, limb joints, or contact points. Turn **Erase** and **Image** on, **Full view** off. Start with **Context → None** so a prior paint pass does not become an instruction. Existing Hard Wall is the surface, not the output material.

## Paste into Guidance for the cut-only pass

```text
Cut, do not paint. Every operation must use exactly "material":0. Material 58 is the existing surface, never an output in this pass. Preserve the silhouette and all structural joins. Keep each cut a small island of empty cells inside Focus: short broken seams, louvers or pinholes, separated by solid bridges. Use integer World coordinates; line takes x0,y0,x1,y1 and optional width in cells, pixels takes points as [x,y] pairs. Return one closed JSON array only. Before returning, check that every material is 0.
```

Give one short material story in the brief. A crooked repair seam, three gills, and a pair of fastener holes will read better than all-over flecks. Save before the pass; judge the actual crop and shape at ordinary zoom. A valid reply with zero changed cells is not success. Keep the original and one useful carved variant, not every test edit.

## Live crawler witness · Creative Workflow 003

Paused Windows Workbench, Terra `gpt-5.6-terra`, Focus (60,173,61,20) on the intact Hard Wall crawler, one turn, 4,096 max output, Erase and focused Image on, Context None. The local outgoing request records verified the same text and same 188×61 canvas-image data in both requests, no provider conversation pointer, same model and token cap, and different Guidance.

| Request | Guidance | Returned tools and material | Checked / changed | Input / output tokens |
| --- | --- | --- | ---: | ---: |
| 6 | Stock, including “Use the selected drawing material ID.” | Five lines and two pixels operations, all 58 | 37 / 0 | 491 / 572 |
| 7 | Cut-only, above | Six width-one lines and one pixels operation with two pinholes, all 0 | 40 / 40 | 434 / 498 |

Both valid replies had zero native skips/refusals. The second left a visible broken diagonal seam, three short louvres and two pinholes, with the legs and outline still intact. The first attempted marks in comparable places but repainted the existing Hard Wall. The evidence supports treating this as an instruction-precedence problem to replicate, not an engine Erase failure; one pair does not establish model reliability.

Exact shared brief: “Hand-cut the interior of the existing crawler shell. Erase is enabled: material 0 removes Hard Wall. Use only material 0. Cut one broken, shallow diagonal panel seam with width-1 rounded strokes; add three short slanted cooling louvers and two pinholes with pixels. Stagger the cuts, leave solid bridges, and keep all marks at least two cells inside this interior Focus. Do not fill, outline, or cut through. Aim for 30 to 90 erased cells in 5 to 8 operations. Use the supplied world coordinates and finish with one closed JSON array.”

Original save `terra-art-study-01` remains intact; accepted carved variant saved separately as `terra-art-study-01-detail`. No raw capture, prior chats or traffic file is published.
