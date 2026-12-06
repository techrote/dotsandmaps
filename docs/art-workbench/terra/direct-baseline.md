# Direct baseline and tapered mecha · 2026-12-06

Actual Windows evaluator, Creative Workflow 003 source `933871a1381bc0c5283886bacde718dfd77cbed9`, loaded on the Ryzen 2600X. Owner robot saved separately before creating the scratch scene. Study save: `terra-art-study-01`. Existing owner's original setup name was not overwritten.

**Keyless preflight only:** 16×16 Hard Wall minus a 4×4 inner erase yielded 272 changed write operations and 240 net cells. Undo and Redo each confirmed 240 cells. A two-cell mark crossing Focus (x91–92, left edge x92) applied one cell, skipped one and refused none. That tests Focus clipping, not the stricter Protect behavior; the one-cell coupon was undone. Subsequent model tests use Model prompt only.

**Common:** stock Guidance, OpenAI `gpt-5.6-terra`, native pause, Focus (176,128,128,128), Hard Wall 58, 1 turn, 4,096 requested output tokens, 180s timeout, Context None, Image/Full view off, Erase/Protect off. Verified actual local redacted outgoing bodies, not merely UI settings. Both bodies had a single user input text plus current instructions; no earlier brief/reply/canvas receipt or image, no conversation/previous-response identifier, `store:false`. Request #3 did not inherit #2. No conversation or traffic was cleared. Exact wire bodies and private UI captures not published.

| Request | Outcome | Tokens in / out | Native evidence |
| --- | --- | ---: | --- |
| 2, stock salvage statue, rectangle/disc/line/pixels | HTTP 200 and provider status completed, but its geometry starts with an array and ends with `}` rather than `]`. Workbench refused: “Use a nonempty JSON array of drawing operations.” | 376 / 1,071 | No art applied. Not evidence that the native Direct JSON path is broken or of why the model omitted the bracket. |
| 3, tapered mecha + explicit 8–14 complete operations, additionally enabled polygon and polyline | HTTP 200; complete array, 14 operations (5 disc, 4 polyline, 3 polygon, 1 pixels, 1 rectangle). | 414 / 1,909 | 4,471 checked; 3,763 changed; 708 unchanged; zero skipped or refused. Saved and visible after reopening. |

First brief: “Draw an abandoned side-view salvage robot statue on a low plinth. Give it a round sensor head with two aerials, a broad upper body, two arms attached visibly at the shoulders and two splayed legs attached visibly at the hips. Keep a readable gap between its legs and open air around its outline. No text or surrounding scenery.”

Second brief: “Draw one grimdank salvage mecha on a low plinth. Taper the torso and shin armor with filled polygons; hinge the limbs on round discs. Use slanted round-ended lines for linked arms and splayed legs. Leave daylight between the boots. Add one odd mechanical greeble at a joint. Use a rectangle only for the plinth. No text or scenery. Finish in this single turn with 8 to 14 complete operations in one JSON array, no prose or trailing comma.”

Visual read: connected and distinctly less boxy, with a pronounced leg gap, tapered shins and joined diagonal arms. The head and torso read as one slab; the plinth doesn't quite meet both boots, and the greeble isn't particularly legible. Keep as a working checkpoint, not a finished canvas. Prompt, op budget and available tools changed together, so this is not the paired stock/F1 result or evidence of a single improvement's cause. The panel says `Cost ?`; complimentary usage is not independently verified.


## Two more live silhouette pilots

Same finite Model prompt settings, stock Guidance and tool set as #3. Both read successfully after the shared save `terra-art-study-01` was reopened. Figures are original prompt pilots, not a matched wording test or finished canvases. The small square from the keyless control stays as the only calibration coupon on this working sheet.

| Pilot | Focus XYWH | Checked / changed / unchanged | Skipped / refused | Input / output | Art note |
| --- | --- | ---: | ---: | ---: | --- |
| Scrapyard inspection crawler | 26,128,128,128 | 4,766 / 3,911 / 855 | 0 / 0 | 419 / 1,253 | Three readable legs and a distinct periscope. The wedge edges read clearly; the fairly solid belly could use a deeper notch. |
| Foundry service drone | 176,8,128,106 | 3,837 / 3,501 / 336 | 0 / 0 | 413 / 1,463 | Strongest silhouette: large open core, unequal shell edges and dangling claw. Interior material detailing remains absent. |

Crawler brief: “Draw one squat scrapyard inspection crawler, side-on. An asymmetrical wedge carapace carries a short segmented periscope. Three visible diagonal legs hinge on round discs; give each foot a distinct contact point. Thread a narrow negative-space notch between the belly and legs. One inexplicable bundle of conduits, no lettering, no floor or scenery. Use filled polygons, discs and rounded strokes, not boxes. Fit the entire silhouette inside Focus. Return one complete JSON array of at most 15 drawing operations, closed with ].”

Drone brief: “Draw one hanging foundry service drone in side view: a ring of open space between twin crescent shells, one broad and one serrated, with a dangling two-prong tool. Cant the assembly diagonally. Suggest cables with narrow rounded strokes and one mismatched round sensor. Leave the central opening genuinely empty; no text, frame, box or scenery. Use polygons, discs and rounded strokes. Fit wholly inside Focus. Return one complete JSON array, at most 15 operations, ending with ].”
