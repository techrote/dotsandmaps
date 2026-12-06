# API Workbench wishlist

Proposed product changes, not implemented. Source of examples: live CyberSand Creative Workflow 003 Terra trials and the [execution ledger](terra/execution-ledger.md).

## 1. Rename the panel

Use **API Workbench** as the toolbar and window name: art is one use, and model configuration, context and auditable application are the common capabilities. Keep **Art** as a workspace/preset and keep the old name searchable in help. Don't rename existing save files, schemas or traffic identifiers just to change UI wording.

## 2. Work on another piece while a model is thinking

The current Model prompt flow is effectively one lane. The eight recent freehand requests spent 8.5–21.6 seconds waiting for a response each, excluding UI time. Pilot **two lanes**, then allow 3–4 if the runtime and project limits hold up.

- Each lane owns its canvas or reserved Focus, prompt, selected model, frozen request context, active proposal, history and Stop button. Distinct API connections are optional: allow reuse of the same configured project, or choose another connector/project by name without exposing credentials.
- Let me edit another lane while a response is pending. Show the captured region, elapsed time, token count, live progress, and which canvas would receive edits. Keep the result in its original lane even after I switch tabs. Closing or moving a panel should not discard the receipt or change the destination.
- Run inference concurrently. Commit native writes independently for separate worlds, or through the existing edit owner when they share one. After a request, verify target identity, Focus, material policy and pinned cells before applying; reject or repreview stale results. Keep per-lane Undo/Redo and an auditable native result.
- Give every lane a finite budget and enforce an overall project concurrency/rate/spend policy. Lane Stop must not cancel a sibling; add Stop All explicitly. Show per-lane latency and aggregate usage without implying that "Cost ?" means free.

**First acceptance demo:** A and B send to distinct regions or canvases; B can be edited while A waits; they return out of order and neither paints the other's target. Cancel B without cancelling A. Rearrange tabs and reopen saved results. Compare sequential versus overlapping time using the same two prompts.

## 3. Let models react to each other’s art without racing

Start with **Propose against a named revision**, not unrestricted live writes. One model produces a proposed patch. A second may critique that revision or prepare a bounded replacement on a branch/scratch copy. Show side-by-side native previews, changed-cell overlays, seeds/settings and exact conflicts; let the operator accept one, combine disjoint edits, or send it back.

Once that works, try **live co-edit** in disjoint reserved regions. On overlap or a stale base revision, do not use last-writer-wins. Keep both proposals and require a fresh preview or explicit conflict decision. Route actual writes and Undo through the native history owner; preserve user edits. Cap model-to-model feedback rounds and charge the explicitly selected project for each request; no endless grading loop. A model message is an input, never permission to spend or write into another lane.

**First acceptance demo:** lane A carves vents; lane B redesigns a nearby hinge. Both can preview against the same starting robot. Disjoint patches merge; two different edits to one cell are surfaced as a conflict and neither silently wins. Undoing an accepted change preserves unaffected work.

## 4. Make the prompts and references easier to steer

- **Attach reference…**: independent local PNG preview and removal; authoritative live canvas image remains separate from the visual reference. Only the live image gets a world-coordinate mapping.
- **Prompt workbench**: named short Markdown Guidance profiles (freehand, carve, reference, revision); compact literal tool schemas, no conflicting built-in "paint" instruction during an erase-only run. Keep payload inspection and local logs separate from editable conversation. Offer a clear **omit history from this send** control instead of clearing history.
- **Improve failure feedback**: distinguish malformed response, wrong operation fields, no-op and guard exclusions. Preserve the reply for a bounded repair and show expected schema by shape. No silent auto-fixing or retry that changes the benchmark.
- **Collaboration ergonomics**: visible choice of Discuss / Propose / Develop / Review, then distinct preview/apply actions and clear stale-state explanations. Review and native approval are separate even with multiple lanes.

I’d ship **rename + two lanes + independent receipt/Stop** first, then reference attachment, then bounded co-edit. Four simultaneous unreviewed writers would make the current failures harder to diagnose rather than fixing the wait.
