# Terra bench scraps: larger stamps (informal)

These are **downtime observations**, not a matched study, not part of the planned Run 2 ledger, and not a reason to postpone it. One attempt per setup, no randomisation, no overall winner. One (unused) Line+Polygon configuration was opened then restored without generating anything. All seven ordinary shape tools were restored before Run 2.

All runs used the Windows Creative Workflow 003 evaluator, gpt-5.6-terra, model prompt (not the custom JSON editor), 1 turn, a 16,000-token UI cap and a 180-second request timeout. The Image checkbox was on; Full view was off. Focus, attached image and on-screen view are **not** interchangeable. The line-only trial requested 230×150, but its conversation entry records an actual visible image of 354×131 px showing only ~229.6×84.95 world cells. It still wrote geometry down to focus-local y=133. Focus got clipped by the current viewport when providing the crop. Check the attached image extent before interpreting any apparent resolution effect.

| Informal attempt | Focus and tools | Workbench receipt | Saved occupied cells | What I saw |
| --- | --- | --- | ---: | --- |
| Wide crawler silhouette | 288×184, normal tools, blank crop | 26,356 checked / 18,131 changed, 903 in / 1,320 out | 18,131 at first pass | Recognisable cab and crane, almost uninterrupted slab at the base. |
| Wide crawler detail | Same focus, one visual follow-up | 11,825 checked / 447 changed, 814 in / 1,314 out | 18,578 total | More material names in the prompt did not translate into materials in the save. Almost no visible improvement. No net erasure. |
| Square crawler | 230×230, normal tools, fresh context | 22,700 checked / 18,542 changed, 924 in / 1,993 out | 18,542 | Better cut-out track silhouette, but several disconnected pieces. Render clarity is not the same as connected geometry. |
| Line-only gantry | 230×150, Line only, clipped crop | 6,604 checked / 5,884 changed, 709 in / 1,447 out | 5,884 | Legible repeated truss diagonals. Three components; not yet proof it survives native simulation as one joined structure. |

All receipts showed zero outside/protected skips and zero refusals. Direct decode of the named save finds every occupied cell in all three candidate stamps is material **58 Hard wall**. I did not count palette requests as palette changes. The saved outer air margins are 13, 21, and 13 cells respectively; 4-neighbour component counts 3, 10, and 3. The different focus boxes, location/visible crop, and differing numbers of refinement requests make causal conclusions inappropriate.

[Raw stamp crops](downtime-stamp-crops.json) are normalized from the actual saved edit rectangles. Each entry stores world focus `[x,y,w,h]`, focus-local bounds, material totals, 4-neighbour components and a SHA-256 of the exact row-major U8 material bytes. Decode `u8_zlib_base64` with base64 then zlib; 0 is air. These are reusable source data and can already be selected in the saved Workbench canvas `terra-run02-pilot`. The raw JSON is not claimed to be an import format, and no transplant or in-world integrity pass has been run yet.

Operational takeaway: a large focus can produce a complete silhouette in a single provider turn, but a weak material/erase request can spend another full response with little visible gain. Keep the better first-pass silhouette, scope edits to missing joins and voids, and ensure the model actually receives the whole focus before spending a revision.
