# Collaborate: plan before painting

Source audit of Creative Workflow 003, `933871a1381bc0c5283886bacde718dfd77cbed9`. Source-based procedure first; a verified live Terra run follows below.

**Use Structured collaborative, not 12 automatic Direct turns.** Guided starts in Propose and hides the full request-intent selector. Structured exposes Discuss / Propose / Develop / Review and requires separate stage approval. Advanced also exposes the intents but adds specialist controls. Rapid and Guided are suitable for previewing and building a known proposal, with optional approval of a finite remaining plan.

| Step | Input | Output and side effect |
| --- | --- | --- |
| Discuss | Applied brief, short question, reviewed bounded context | Prose in Conversation. No proposal and zero native writes. |
| Propose | Construction request and reviewed context | Typed finite proposal; admitted geometry receives a zero-write preview. Malformed text is retained for local correction. |
| Develop | Feedback and the current admitted proposal | A new candidate bound to owner constraints. Prior revisions remain inspectable; no construction. |
| Approve next stage | Inspect the fresh preview and approve one stage | Actual native write and readback. This approval is separate from the model request. |
| Review | Question about results, plus optional recent native receipts | Prose and revision suggestions. No automatic redraw. |

Pause the World, select a bounded patch, apply the brief, then use **Review context → Approve and send** for each request. Read what will be sent: native material summary, optional canvas image, example knowledge and recent conversation. Do not send an owner's prior artwork or traffic merely because a default is enabled. Use a synthetic patch. For a clean start, turn off recent-session context rather than deleting the log; for Develop, the current proposal is included explicitly regardless. The code attaches up to eight recent messages (4,096 chars each, 16,384 total), so keep enduring design decisions in the applied brief instead of assuming a long discussion stays in memory. Changing the applied constraints or native source can require fresh preview/admission.

**First live witness:** two Discuss exchanges on one asymmetrical salvage mech; pin one decision in the brief, then Propose, inspect, Develop one tangible correction, and inspect again. Verify all four planning steps change zero native cells. Approve one stage on the disposable patch, then ask Review to distinguish actual readback from predicted geometry. After the initial Direct experiments, run a local example first if UI blockers obscure the state machine. Stop on a stale or unreviewed source rather than reissuing blindly.

Sources: [owner guide](https://github.com/techrote/cybersand/blob/933871a1381bc0c5283886bacde718dfd77cbed9/docs/operations/art-workbench-collaborative-evaluation.md), [workflow profiles](https://github.com/techrote/cybersand/blob/933871a1381bc0c5283886bacde718dfd77cbed9/godot/scripts/creative_workflow_policy.gd), [request and response gating](https://github.com/techrote/cybersand/blob/933871a1381bc0c5283886bacde718dfd77cbed9/godot/scripts/art_collaboration_session.gd#L384-L608), [native contract](https://github.com/techrote/cybersand/blob/933871a1381bc0c5283886bacde718dfd77cbed9/docs/systems/art-native-context-proposals.md).


## Live Terra witness, Windows Creative Workflow 003

On the disposable blank 128-square focus at world (320,275), used Structured Collaborative, Native cells on, Knowledge and Session decisions off. Rendered image was off until the last Review. Every provider request had its own Review context and explicit Approve and send. Current decisions were carried by hand and then pinned into the brief rather than replaying the session.

| Provider request | Intent | What happened |
| --- | --- | --- |
| 62 / 63 | Discuss twice | First compared shoulder motifs; second refined the selected oblique repeat into a silhouette and detail direction. Both returned prose, no construction. |
| 64 | Propose | One stage, 3,753 requested and 3,114 predicted changed; zero conflicts or writes. |
| 65 | Develop | Parent-linked replacement stage, 3,461 requested and 2,808 predicted changed, zero conflicts/writes. Cyan preview showed the open fork. |
| Local approval | Approve next stage | Actual readback checked 3,461, changed 2,808, preserved 653, excluded/refused zero. The preview count matched actual changes. No additional stage. |
| 66 | Review without rendered image or session decisions | “No receipt supplied”; correctly declined to infer the verified count. The operator could see it, but the prompt did not carry it under these settings. |
| 67 | Review plus selected-region image and explicitly quoted native counts | One image was verified on the wire. The critique identified a visually weak fork root and recommended a short diagonal shoulder brace. No action or pending write. |

**Practical path:** Discuss → pin decisions → Propose → Develop → visually inspect blue preview → Approve next stage → Review with a deliberately scoped crop and a short manually supplied receipt when needed. Two Discuss rounds were enough for this decision, not a twelve-turn obligation. The UI still said “Capturing native materials… / 0 of 16,384” while requests, preview, approval and readback all succeeded; judge from proposal and native receipts, not from that stale top-line text. Do not infer that enabling Session decisions is necessary for every review or that it would share only the last receipt. Leave it off unless its disclosure is explicitly reviewed.
