# API Workbench wishlist

Proposed product changes, not implemented. Source of examples: live CyberSand Creative Workflow 003 Terra trials and the [execution ledger](terra/execution-ledger.md).

## Design posture

**CyberSand doctrine: avoid hard rules and declarations wherever practical.** The specific options below are reversible defaults and experiments, not doctrine. Prefer orchestration, prompting and Undo over a new behavioural rule. If testing reveals a genuine constraint, record the observed failure, the smallest necessary boundary, its scope, and what would justify revisiting it. A proposed acceptance demo is evidence for a prototype, not a mandatory product contract.

## 1. Rename the panel

Use **API Workbench** as the toolbar and window name: art is one use, and model configuration, context and auditable application are the common capabilities. Keep **Art** as a workspace/preset and keep the old name searchable in help. Don't rename existing save files, schemas or traffic identifiers just to change UI wording.

## 2. Work on another piece while a model is thinking

The current Model prompt flow is effectively one lane. The eight recent freehand requests spent 8.5–21.6 seconds waiting for a response each, excluding UI time. Pilot **two lanes**, then allow 3–4 if the runtime and project limits hold up.

- Each lane owns its canvas or reserved Focus, prompt, selected model, frozen request context, active proposal, history and Stop button. Distinct API connections are optional: allow reuse of the same configured project, or choose another connector/project by name without exposing credentials.
- Let me edit another lane while a response is pending. Show the captured region, elapsed time, token count, live progress, and which canvas would receive edits. Keep the result in its original lane even after I switch tabs. Closing or moving a panel should not discard the receipt or change the destination.
- Run inference concurrently. Commit native writes independently for separate worlds, or through the existing edit owner when they share one. After a request, verify target identity, Focus, material policy and pinned cells before applying; reject or repreview stale results. Keep per-lane Undo/Redo and an auditable native result.
- Give every lane a finite budget and enforce an overall project concurrency/rate/spend policy. Lane Stop must not cancel a sibling; add Stop All explicitly. Show per-lane latency and aggregate usage without implying that "Cost ?" means free.

**Small trial:** A and B send to distinct regions or canvases; B can be edited while A waits; they return out of order and neither paints the other's target. Cancel B without cancelling A. Rearrange tabs and reopen saved results. Compare sequential versus overlapping time using the same two prompts.

## 3. Live jam: orchestration, prompts, Undo

Let 2–4 models directly edit the same canvas in a selected jam. Use the operator's prompt and optional roles (sculpt, carve, detail, revise) to coordinate. Let a lane see recent edits and choose whether to extend or overpaint them. Don't require reservations, branches, conflict approvals or a formal editor/critic hierarchy. A useful first scenario: one model carves vents while another reworks the hinge, then they have another look at the result.

Keep ordinary native **Undo/Redo** on the shared applied order. Attribute each applied batch to a model/lane, with its prompt, timestamp and actual edit result. When Undo would discard unrelated work, offer **optional action replay per model** from a named start: play every recorded batch or turn one model's edits off, scrub by turn, preview, then save the replay as a new variant. Replay applies recorded actions in their original order without making more API requests; it does not regenerate edits or promise other models would have chosen the same actions on a different history.

**Small trial:** two models work over the same robot, including an intentional edit to a previously drawn area. No modal conflict ceremony. Undo/Redo works. Replay from the saved start with one model omitted; preserve the original and label the replay as a counterfactual edit sequence.

## 4. Make the prompts and references easier to steer

- **Attach reference…**: independent local PNG preview and removal; authoritative live canvas image remains separate from the visual reference. Only the live image gets a world-coordinate mapping.
- **Prompt workbench**: named short Markdown Guidance profiles (freehand, carve, reference, revision); compact literal tool schemas, no conflicting built-in "paint" instruction during an erase-only run. Keep payload inspection and local logs separate from editable conversation. Offer a clear **omit history from this send** control instead of clearing history.
- **Improve failure feedback**: distinguish malformed response, wrong operation fields, no-op and guard exclusions. Preserve the reply for a bounded repair and show expected schema by shape. No silent auto-fixing or retry that changes the benchmark.
- **Collaboration ergonomics**: visible choice of Discuss / Propose / Develop / Review, then distinct preview/apply actions and clear stale-state explanations. Keep proposal/review mode available when the operator wants it; it is not a requirement for live jam.

I’d ship **rename + two lanes + independent receipt/Stop** first, then reference attachment, then live jamming with optional per-model replay. Start with two lanes so we can check independence before opening it up to four.
