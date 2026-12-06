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

## Build and cut in one response: riveting-crab pilot

A blank 86×108 patch at (20,8), Context None, Image off, Erase on, stock material 58 plus 0, one turn. Same brief on both requests: a squat boiler-bodied scrap riveting crab with two splayed hinged legs, a bent split claw, an eccentric valve, a round inspection port and three diagonal vents. No backdrop/plinth.

- **Request 8:** 4,096 output cap; concise art Guidance said to supply the fields for enabled shapes but did not enumerate them. Terra correctly intended material 0 for a round cut and three line cuts, but used `points` on `line` instead of four endpoints. Workbench stopped at “Missing integer: x0.” 335 input / 1,573 output; no new art.
- **Request 9:** 16,000 output cap, explicit literal field names and a range of 12–25 operations. Returned 14 valid operations: ten additive shapes and four cuts. Actual executor: 4,416 checked, 3,506 changed write events, 908 unchanged, two outside/protected skips, zero refusals. 394 input / 2,266 output. The rendered result has the round port, three diagonal vents and the open claw. Request 8 was below its cap, so the evidence identifies a schema error there, not token starvation. The second trial also changed instruction text and operation budget, so it is not a controlled test of output cap.
- Original baseline retained. After window hand-back, saved the crab in the same detailed working canvas `terra-art-study-01-detail` and reopened it. Checked visible port, vents and split claw on the reloaded crab, and the seam and louvres on the reloaded crawler.

For the hybrid Guidance, preserve the compact tool key: **line + rectangle** `x0,y0,x1,y1`; **disc** `x,y,radius`; **polyline, polygon, pixels** `points:[[x,y],...]`; **line/polyline** optional integer `width`. Don't force the model to infer fields from common API conventions.
