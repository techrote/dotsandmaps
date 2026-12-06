# Terra test programme: execution ledger

Owner authorized the full programme and continuous lunch work on 2026-12-06. The issue visible in dotsandmaps is the older portrait-map programme (#1), not this experiment. Follow the agreed [Terra protocol](RESEARCH.md), eight-round coverage below and any more recent owner corrections. No CyberSand edits or ChatGPT Work/Codex Work. Windows evaluator source `933871a1381bc0c5283886bacde718dfd77cbed9`. Graphical Art Workbench, owner-configured `gpt-5.6-terra`; no alternate API path.

| Round | Planned checks | Current coverage |
| --- | --- | --- |
| 1. Keyless native control | Draw + erase, Focus edge, Undo/Redo | Done in [baseline](direct-baseline.md). Further direct authoring uses Model prompt, not Direct JSON. |
| 2. Freehand Guidance | Stock/F1; two briefs; swap positions, eight patches | 8/8 completed and reopened, all zero skipped/refused. See results below. |
| 3. Wording | Short/long × plain/precise/figurative/blended × two subjects | Active on `terra-wording-grid`; first plain-short sample submitted. |
| 4. Tool instructions | Stock vs supplemental compact glossary; fixed shapes then simple/expanded sets | [Tool notes](tool-descriptions.json) ready. Explicit field names fixed a pilot schema failure, not a matched comparison. |
| 5. Reference following | Native local synthetic reference crop + anchors and matched text-only controls | Available via focused Image; independent ImageGen PNG attachment is not supported in this build. See [bridge options](imagegen-reference-bridge.md). |
| 6. Erase and Protect | Stock/erase-specific, protected boundary, one-cell overlap and sentinel, native versus model behavior | [Matched hand-cut witness](playbooks/hand-cut.md) completed (0 vs 40 removed). Protect checkbox live check and matched repeats remain. |
| 7. Layering and continuity | Image, context and finite turns; record cap-state before extension; native depth roles independently checked | Wire Context None confirmed for earlier requests. Multi-turn/plane checks still open. |
| 8. Other modes | Repeated Scanline, Stop, Structured Collaborate request/preview/revision/write boundaries | [Source audit](collaborate-workflow.md), live witnesses still open. |

## Round 2 grid (all 128×128)

Hard Wall 58; Rectangle, Disc, Line, Pixels only; same exact material and tool contract; Image, Full view, Erase, Protect off; Context None; 1 turn; 4,096 max output; 180 s timeout. The lower cap is a fixed small-patch control, not a cap for detailed art. Use 16K for art/detail work away from this fixed comparison. Stock and F1 are the only Guidance variants here.

| Row | Brief | First patch | Second patch |
| --- | --- | --- | --- |
| y20 | A, salvage statue | stock x20 | F1 x175 |
| y20 | A repeat, roles reversed | F1 x330 | stock x485 |
| y175 | B, inspection crawler | F1 x20 | stock x175 |
| y175 | B repeat, roles reversed | stock x330 | F1 x485 |

A: “Draw an abandoned side-view salvage robot statue on a low plinth. Give it a round sensor head with two aerials, a broad upper body, two arms attached visibly at the shoulders and two splayed legs attached visibly at the hips. Keep a readable gap between its legs and open air around its outline. No text or surrounding scenery.”

B: “Draw one squat scrap inspection crawler in side view, with an asymmetric wedge shell, a short periscope, three bent legs visibly attached to the shell and three distinct feet. Leave clear air between the legs and beneath the shell. No text, ground or scenery.”

Preserve failed rows, never retry one unilaterally into a benchmark patch. Change one variable at a time. Coded logs identify mode/focus/variant and native outcome; don't publish local traffic, credentials or old conversations. Inspect saved outputs visually before accepting. Working save plus selected checkpoints only; exact original robot studies remain separate. Finish four authored canvases if the live controls permit, not one file per test tile.

Fallback wake is only to resume an interrupted/incomplete run; no duplicate active Windows input. Stop at owner request, pause/takeover or real blocker. Continue from the most recent durable row and verified named save. Cost display is not account billing evidence; use finite reviewed runs and do not escalate into high-volume unattended use while complimentary classification is unknown.

## Round 2 results: eight actual Workbench outputs

All eight recorded outgoing bodies had one text-only user message and no provider conversation pointer. The recorded context, image, cap, materials and toolkit matched the design. All eight native batches completed without exclusions or refusals. The named comparison sheet reopened with every figure visible at the same zoom.

| Request | Focus origin | Guidance | Checked / changed | Tokens in / out | Response time |
| --- | --- | --- | ---: | ---: | ---: |
| 10 | 20,20 | stock | 7231 / 4935 | 376 / 1063 | 8.51 s |
| 11 | 175,20 | F1 | 8547 / 6169 | 440 / 1236 | 11.45 s |
| 12 | 330,20 | F1 | 6589 / 5151 | 440 / 1148 | 12.61 s |
| 13 | 485,20 | stock | 8574 / 5154 | 376 / 1176 | 10.09 s |
| 14 | 20,175 | F1 | 3869 / 3154 | 425 / 1063 | 10.52 s |
| 15 | 175,175 | stock | 7023 / 2884 | 361 / 1448 | 13.94 s |
| 16 | 330,175 | stock | 9927 / 3630 | 361 / 1255 | 12.54 s |
| 17 | 485,175 | F1 | 2516 / 2299 | 425 / 2070 | 21.59 s |

Visual read (unblinded): all statues had two aerials and a readable open stance. F1 bent the elbows in both samples and gave a clearer break between torso and head; stock’s straight arms felt more posed and less mechanical. All four crawlers showed three feet and a periscope; F1 produced both the widest clean-foot stance and the smallest, more crowded exemplar, so not a global superiority claim. F1 added 64 input tokens per request. Prefer F1 for authored silhouettes, keep stock as control, and score blind before generalising.

## Round 3 grid

Keep the same panel settings and F1 Guidance for all 16 patches. The first two rows are the [published salvage statue common brief](wording-trials.md); the other two rows use the same suffixes on this second brief: “Draw one side-view ironworks boiler exosuit with a crouched stance, a slanted boiler torso and a bell-shaped pressure helmet. Show two arms and two legs, visibly joined at the shoulders and hips. Keep a narrow uninterrupted gap between the boots. No background or text.” All patches are 128×128 on `terra-wording-grid` with x origins 20,175,330,485 left to right. Fixed layout, with traversal alternating between left/right to avoid consistent order bias where practical. Do not label the art in the world.

| y | Subject | Left to right variants |
| --- | --- | --- |
| 20 | Statue | P-short, D-short, F-short, B-short |
| 175 | Statue | B-long, F-long, D-long, P-long |
| 330 | Exosuit | B-short, F-short, D-short, P-short |
| 485 | Exosuit | P-long, D-long, F-long, B-long |

### First wording checkpoint

The `terra-wording-grid` save contains the two rendered short controls and the completed plain-long statue. The other short arms are failed spots, not empty work still to do. These are actual sent requests; no rejected tile was retried.

| Request | Statue arm | Native outcome | Tokens in / out |
| --- | --- | --- | ---: |
| 18 | P-short | Returned operation text without final array bracket; no native paint | 442 / 1,837 |
| 19 | D-short | 4,538 changed, 0 skipped/refused | 445 / 1,216 |
| 20 | F-short | 4,953 changed, 0 skipped/refused | 444 / 1,319 |
| 21 | B-short | Returned operation text without final array bracket; no native paint | 449 / 1,289 |
| 22 | P-long | 3,676 changed, 0 skipped/refused; saved | 470 / 941 |
| 23 | D-long | Sent before switching away briefly; read result and save before any rerun | pending at checkpoint |

Next run F-long (175,175), B-long (20,175), then all eight exosuit arms. The two missing-array failures happened below the 4K cap and do not by themselves show that either wording style is worse. Don't alter syntax wording mid-factorial. Do not initiate a request in two Workbench sessions at once.

### Protect fixture note

The pinned evaluator’s [Direct native regression](https://github.com/techrote/cybersand/blob/933871a1381bc0c5283886bacde718dfd77cbed9/godot/tests/test_art_batch_native.gd#L181-L192) uses a 5×5 mark across a 2×5 guard: it preserves guard cells and an occupied Sand cell, paints the allowed area and counts exclusions. [Collaborate](https://github.com/techrote/cybersand/blob/933871a1381bc0c5283886bacde718dfd77cbed9/docs/systems/art-native-context-proposals.md#L225-L241) has a different, stage-level preview conflict policy. Don't infer that the live Windows checkbox behaves identically until checked, or call Focus edge clipping a Protect test. In live Model prompt the Protect checkbox exposes its own rectangle X/Y/W/H fields. Use a disposable patch and an independent sentinel stroke. Measure whether the model generated an overlap and whether the native guard excluded it separately. If Terra avoids the guard entirely, score prompt adherence, not native overlap enforcement, and keep the pinned regression as separate evidence.
