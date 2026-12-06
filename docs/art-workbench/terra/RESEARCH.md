# Terra in CyberSand Art Workbench

## 2026-12-06 · initial setup

Purpose: find prompt structures that produce strong material geometry, both freehand and from a reference. Target: Terra through the real Art Batches panel, not an equivalent API mock or image generator. Initial application is the independently qualified [Creative Workflow 003 Windows evaluator](https://github.com/techrote/cybersand/pull/944#issuecomment-7438910465), source `933871a1381bc0c5283886bacde718dfd77cbed9`, running on the owner-authorized Ryzen 2600X / 32 GB / GTX 1650 Super. Requested alias `gpt-5.6-terra`. This is separate from the Eightfold Flights map pack.

### Preliminary observation, not a controlled result

The owner showed an already completed one-turn 271×301 hard-wall statue from “Draw a cyberpunk robot statue freehand.” The visible panel reported 37,121 checked, 27,384 changed and 9,737 unchanged cells; 327 input and 2,048 output tokens. Visually: clear overall robot cue, plinth, stepped antennae, rough limb attachment and stray fragments. We have not replayed it or proven the exact stock guidance. Its displayed cost was unknown. Treat it as reason to test silhouette and attachment, not as the first member of an A/B.
 
### Run order and controls

1. Preserve the owner’s existing canvas under its current name; make a separate named working canvas. Initial text-only screening: two matched blank 128×128 patches on one canvas, same task, selected material 58, identical enabled shapes and limits, Erase off, Image off, Context None, Turns 1, 4,096 max output tokens, finite request timeout. Use one stock Guidance and one R1 Guidance. Place far enough apart to avoid overlapping output. Rotate A/B order on the next task; world coordinates differ, so normalize image scores within the test focus and repeat at swapped origins before making placement-sensitive claims.
2. Reference screening: use only an approved or self-authored synthetic Workbench fixture. Use identical visible reference, viewport scale and image-to-world mapping for both arms. Place reference outside the writable focus. Start with one image and Context None; no desktop screenshots or unrelated canvases in the request. Stock Image toggle is a canvas capture, not an external upload. Evidence includes landmark preservation, topology and relative placement, not just pixel similarity.
3. After matched trials, incrementally author each canvas in-place using the better prompt on fresh neighbouring sections and bounded polish passes. Keep one working save per canvas, save every filled canvas, and retain only completed milestones or unusual variants that answer a question. Do not snapshot after every edit. Publish compact research rows and small cropped render pairs; raw traffic, key and any unredacted owner desktop content stay out of the repository. Preserve failed/request-incomplete rows rather than replacing them.
4. The [official sharing guide](https://help.openai.com/en/articles/10306912-sharing-feedback-evaluation-and-fine-tuning-data-and-api-inputs-and-outputs-with-openai) lists Terra in the 10M daily Launch/Grow pool, shared with other eligible models. Enrolment and account headroom are separate from app token counts. Prefer a tiny first call plus Usage/Costs corroboration before unattended throughput; stop on surprising billing, repeated throttles, or no evidence of the opted-in project. No use of Astra or Luna in this first study.

### Exact R1 guidance, revision 1

> Create the requested side-view pixel-art subject using the enabled shapes and selected drawing material. Return a JSON array of drawing operations only; no markdown or explanation. Each operation supplies the literal shape, material ID, and its integer coordinates. Rectangle and line use x0, y0, x1, y1 (inclusive); disc uses x, y, radius; pixels uses points as pairs. Use the Workbench-provided coordinate frame. Stay within the declared rectangle, including line widths and disc radii. Preserve protected geometry and leave intentional empty space untouched. Make the large silhouette and negative space read first. Join structural parts visibly unless detachment is requested. Use a few primitives per major form, then add detail only at meaningful junctions. Omit isolated decorative pixels. Do not fill the region merely because it is available.

Reference-mode append: “Infer the large silhouette, main voids, anchors and connections from the image before adding detail. Respect the supplied mapping. Match the three named landmarks and their relationships; texture and exact edge pixels are secondary.”

First shared task: “Draw an abandoned side-view salvage robot statue on a low plinth. Give it a round sensor head with two aerials, a broad upper body, two arms attached visibly at the shoulders and two splayed legs attached visibly at the hips. Keep a readable gap between its legs and open air around its outline. No text or surrounding scenery.”

### Receipt fields

Run ID, source/build, requested/returned model, task, exact guidance variant, focus and protected geometry, material and tool roster, reference crop identity and mapping, context and turn cap, requested/completed tokens and latency when visible, native checked/changed/refused counts, assessment of silhouette/attachment/negative space/reference anchors, milestone filename if retained. Record quota classification as verified or unknown separately from the drawing.

No new agent-run Terra request yet; desktop opened but app-level input was not approved at the first attempt.