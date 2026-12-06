# Terra in CyberSand Art Workbench

**Completed run:** [Results and recommendations](RESULTS.md) · [Exact execution ledger](execution-ledger.md) · [Dev diary](DEV-DIARY.md).

## 2026-12-06 · initial setup

Purpose: find prompt structures that produce strong material geometry, both freehand and from a reference. Target: Terra through the real Art Batches panel, not an equivalent API mock or image generator. Initial application is the independently qualified [Creative Workflow 003 Windows evaluator](https://github.com/techrote/cybersand/pull/944#issuecomment-7438910465), source `933871a1381bc0c5283886bacde718dfd77cbed9`, running on the owner-authorized Ryzen 2600X / 32 GB / GTX 1650 Super. Requested alias `gpt-5.6-terra`. This is separate from the Eightfold Flights map pack.

### Preliminary observation, not a controlled result

The owner showed an already completed one-turn 271×301 hard-wall statue from “Draw a cyberpunk robot statue freehand.” The visible panel reported 37,121 checked, 27,384 changed and 9,737 unchanged cells; 327 input and 2,048 output tokens. Visually: clear overall robot cue, plinth, stepped antennae, rough limb attachment and stray fragments. We have not replayed it or proven the exact stock guidance. Its displayed cost was unknown. Treat it as reason to test silhouette and attachment, not as the first member of an A/B.
 
### Run order and controls

1. Preserve the owner’s existing canvas under its current name; make a separate named working canvas. Initial text-only screening: two matched blank 128×128 patches on one canvas, same task, selected material 58, identical enabled shapes and limits, Erase off, Image off, Context None, Turns 1, 4,096 max output tokens, finite request timeout. Use one stock Guidance and one F1 playbook Guidance. Place far enough apart to avoid overlapping output. Rotate A/B order on the next task; world coordinates differ, so normalize image scores within the test focus and repeat at swapped origins before making placement-sensitive claims.
2. Reference screening: use only an approved or self-authored synthetic Workbench fixture. Use identical visible reference, viewport scale and image-to-world mapping for both arms. If the evaluator only attaches the Focus crop, include reference and target in that crop and Protect the source; verify both the image attachment and the native receipt. Start with one image and Context None; no desktop screenshots or unrelated canvases in the request. Stock Image toggle is a canvas capture, not an external upload. Evidence includes landmark preservation, topology and relative placement, not just pixel similarity.
3. After matched trials, incrementally author each canvas in-place using the better prompt on fresh neighbouring sections and bounded polish passes. Keep one working save per canvas, save every filled canvas, and retain only completed milestones or unusual variants that answer a question. Do not snapshot after every edit. Publish compact research rows and small cropped render pairs; raw traffic, key and any unredacted owner desktop content stay out of the repository. Preserve failed/request-incomplete rows rather than replacing them.
4. The [official sharing guide](https://help.openai.com/en/articles/10306912-sharing-feedback-evaluation-and-fine-tuning-data-and-api-inputs-and-outputs-with-openai) lists Terra in the 10M daily Launch/Grow pool, shared with other eligible models. Enrolment and account headroom are separate from app token counts. Prefer a tiny first call plus Usage/Costs corroboration before unattended throughput; stop on surprising billing, repeated throttles, or no evidence of the opted-in project. No use of Astra or Luna in this first study.

### Guidance candidates

[Freehand playbook F1](playbooks/freehand.md) is a standalone Markdown alternative to the stock Guidance. Paste only its fenced block into Guidance; the notes around it are for the operator. Compare stock versus F1 first, with the exact same inline brief and panel settings. Keep R1 below as a separate historical candidate; don't combine or change the variants mid-pair. The initial geometry toolkit stays fixed to rectangle, disc, line and pixels in both arms. The eight stock/F1 runs are complete; see the execution ledger for results.

### Exact R1 guidance, revision 1

> Create the requested side-view pixel-art subject using the enabled shapes and selected drawing material. Return a JSON array of drawing operations only; no markdown or explanation. Each operation supplies the literal shape, material ID, and its integer coordinates. Rectangle and line use x0, y0, x1, y1 (inclusive); disc uses x, y, radius; pixels uses points as pairs. Use the Workbench-provided coordinate frame. Stay within the declared rectangle, including line widths and disc radii. Preserve protected geometry and leave intentional empty space untouched. Make the large silhouette and negative space read first. Join structural parts visibly unless detachment is requested. Use a few primitives per major form, then add detail only at meaningful junctions. Omit isolated decorative pixels. Do not fill the region merely because it is available.

Reference-mode append: “Infer the large silhouette, main voids, anchors and connections from the image before adding detail. Respect the supplied mapping. Match the three named landmarks and their relationships; texture and exact edge pixels are secondary.”

First shared task: “Draw an abandoned side-view salvage robot statue on a low plinth. Give it a round sensor head with two aerials, a broad upper body, two arms attached visibly at the shoulders and two splayed legs attached visibly at the hips. Keep a readable gap between its legs and open air around its outline. No text or surrounding scenery.”

### Authoring-mode progression

- **Direct first.** Use Direct JSON for the keyless fixture, then Model prompt for the first one-turn Terra run. Do not mix proposal mode into the baseline.
- **Then a conversational trial, up to 12 turns.** Explore discussing composition and revising in small stages before committing the drawing. In this build, Direct Model prompt expects executable JSON, `[]` ends the run, and the Turns control sets an automatic request budget, not twelve review pauses. Do not grant a live canvas 12 unattended edits just to simulate a planning conversation. Start with short, manually reviewed exchanges and test what context can be retained without drawing; distinguish a genuine planning exchange from a sequence of paint batches.
- **Collaborate after initial Direct tests.** Pinned source shows Structured collaborative already offers supervised Discuss, Propose, Develop and Review with independent write approval. Prefer that path to a 12-request Direct approximation. See the [workflow audit and live witness plan](collaborate-workflow.md).
- **Scanline is a separate repeatability check, not a shortcut to assume.** On matched simple filled shapes, repeat the same Scanline prompt/settings before comparing to ordinary primitives. Score local registration, malformed or empty responses, applied results and input/output tokens per usable result. Do not generalise from one successful bitmap.

### Protect: separate the prompt from enforcement

The owner previously saw models treat the protected rectangle as a target, and a one-cell overlap cause what appeared to be whole-operation refusal. Those are historical observations, not verified behavior on this evaluator. On disposable Hard Wall geometry, test three otherwise identical marks (use Model prompt and verify the returned coordinates, per owner direction): no overlap, exactly one overlapping cell, and fully inside. Inspect both the in-bounds unprotected cells and protected cells; log refusal and skipped counters. This distinguishes clipping individual cells, rejecting an entire mark, and rejecting the entire edit batch; use a separate nonoverlapping sentinel mark in the same batch to tell the last two apart. Repeat with erase enabled. Then use matched model prompts that describe the boundary either just as a prohibition or as a positive writable target outside it, and score attempted targeting separately from whether the engine actually allowed a write.

### Tool and wording follow-up

Use the [seven-tool JSON reference](tool-descriptions.json) and the [matched wording grid](wording-trials.md). The grid compares short and long plain, dense, figurative, and blended variants. Treat Scanline as model-backed in this evaluator; Direct JSON is the keyless fixture path. Do not call them both offline.

### Iteration and repair protocol

The owner reports that models often leave Erase unused unless told about it and may plan more edit turns than granted. Treat these as hypotheses to check, not Terra results.

- **Erase test:** Leave it off for the untouched first freehand contrast. In two matched repair patches with the same seeded stray cells, enable Erase in both and compare ordinary instructions against “Erase removes existing cells. Use it to reopen the marked gaps and remove the stray fragments inside the focus. Preserve all other material and leave intentional voids alone.” Use only the operation syntax the Workbench exposes. Measure intended removals, surviving artifacts and collateral changes, not whether the model merely mentioned Erase.
- **Layering and multi-turn work:** Turn Image on so Terra can see the rendered focus and what has already been applied. Keep Full view off for this first Terra study; use stable local crops with margins for the relevant joins. Log the actual layer and image scope; separate placement in depth from visually overlapping shapes on one plane. Test Image off versus on only as a separate matched diagnostic if it will teach us something.
- **Turn budget:** Ask for the most important edits first and a coherent stopping point within the stated budget. Inspect actual edits and the rendered crop at the cap. Flag plans for turns beyond the budget, plainly incomplete forms or layers, and no-op loops separately. Preserve the cap snapshot as the benchmark result; grant a small, separate extension when there is a visible, attainable artistic improvement. Log why, extra turns and tokens, and judge what changed. Stop if the extension achieves nothing or makes the work worse.
- **Save cadence:** Save back to the named working canvas every few successful batches and before a risky edit. Check that finished canvases reopen before cleaning up. Keep every finished canvas and only useful milestones or unusual variants. Preserve the last known good save if a batch goes wrong, without archiving every intermediate state.

### Receipt fields

Run ID, source/build, requested/returned model, task, exact guidance variant, focus and protected geometry, material and tool roster, reference crop identity and mapping, context, Image/Full view/Erase settings, target layer, planned versus actual turns, extension rationale and delta, requested/completed tokens and latency when visible, native checked/changed/refused counts, assessment of silhouette/attachment/negative space/reference anchors, milestone filename if retained. Record quota classification as verified or unknown separately from the drawing.

The first Windows programme is complete. See the [Direct baseline and pilot robots](direct-baseline.md) for exact settings, results, and the on-wire Context None check. Use Model prompt for ongoing runs; the one earlier keyless fixture is a control, not an ongoing authoring path. The [execution ledger](execution-ledger.md) has the current matched results and verified save names.