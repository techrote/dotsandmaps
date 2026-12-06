# Terra test programme: execution ledger

Owner authorized the full programme and continuous lunch work on 2026-12-06. The issue visible in dotsandmaps is the older portrait-map programme (#1), not this experiment. Follow the agreed [Terra protocol](RESEARCH.md), eight-round coverage below and any more recent owner corrections. No CyberSand edits or ChatGPT Work/Codex Work. Windows evaluator source `933871a1381bc0c5283886bacde718dfd77cbed9`. Graphical Art Workbench, owner-configured `gpt-5.6-terra`; no alternate API path.

| Round | Planned checks | Current coverage |
| --- | --- | --- |
| 1. Keyless native control | Draw + erase, Focus edge, Undo/Redo | Done in [baseline](direct-baseline.md). Further direct authoring uses Model prompt, not Direct JSON. |
| 2. Freehand Guidance | Stock/F1; two briefs; swap positions, eight patches | 8/8 completed and reopened, all zero skipped/refused. See results below. |
| 3. Wording | Short/long × plain/precise/figurative/blended × two subjects | 16/16 attempted; 10 applied. Saved and reopened; data below. |
| 4. Tool instructions | Stock vs supplemental compact glossary; fixed shapes then simple/expanded sets | 8/8 attempted, 6 applied. Reopened tool sheet; see results below. |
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

### Wording results: 16/16 attempted; 10 applied

Saved in place and reopened `terra-wording-grid`. Leave rejected spots blank rather than overwrite an experimental outcome. 7342 input and 22891 output tokens reported in this block; not a billing record. All applied samples had zero skips/refusals.

| Request | Subject / register | Checked / changed or rejection | In / out | Response time |
| --- | --- | --- | ---: | ---: |
| 18 | Statue · P-short | No paint; missing closing ] | 442 / 1837 | 20.4 s |
| 19 | Statue · D-short | 6170 / 4538 | 445 / 1216 | 10.7 s |
| 20 | Statue · F-short | 7260 / 4953 | 444 / 1319 | 13.2 s |
| 21 | Statue · B-short | No paint; missing closing ] | 449 / 1289 | 12.9 s |
| 22 | Statue · P-long | 4388 / 3676 | 470 / 941 | 9.4 s |
| 23 | Statue · D-long | 4898 / 3755 | 464 / 1645 | 15.7 s |
| 24 | Statue · F-long | 5833 / 4529 | 473 / 1974 | 24.6 s |
| 25 | Statue · B-long | 6472 / 4699 | 472 / 1658 | 17.3 s |
| 26 | Exosuit · B-short | 8268 / 4385 | 452 / 1646 | 16.0 s |
| 27 | Exosuit · F-short | No paint; missing closing ] | 447 / 1060 | 9.9 s |
| 28 | Exosuit · D-short | 7253 / 4319 | 448 / 1585 | 15.3 s |
| 29 | Exosuit · P-short | 5510 / 3935 | 445 / 988 | 9.8 s |
| 30 | Exosuit · B-long | No paint; missing closing ] | 475 / 1924 | 20.7 s |
| 31 | Exosuit · F-long | 7066 / 4746 | 476 / 1306 | 15.0 s |
| 32 | Exosuit · D-long | No paint; missing closing ] | 467 / 1442 | 18.2 s |
| 33 | Exosuit · P-long | No paint; missing closing ] | 473 / 1061 | 9.6 s |

Unblinded art read: F-long produced the liveliest statue pose, but its boots appear to hover just above the plinth. Short precise and figurative statue versions both communicated the boot gap; all four long statues painted, including the blended control, but none makes ornament alone a win. Exosuit short precise and blended had convincing crouched side silhouettes; plain-short looked more frontal. The close-to-control success count and below-cap response failures argue for improving literal response closure separately, not choosing a prose register from one sample or simply raising the cap. No claim of blinded or statistically decisive ranking.

Next: Round 4, compare stock vs stock plus compact glossary and four vs seven shapes with two robot briefs. Preserve the whole matched four-condition grid on one named canvas. Reserve 16K and cropped Image for larger art passes outside the fixed screen.

### Protect fixture note

The pinned evaluator’s [Direct native regression](https://github.com/techrote/cybersand/blob/933871a1381bc0c5283886bacde718dfd77cbed9/godot/tests/test_art_batch_native.gd#L181-L192) uses a 5×5 mark across a 2×5 guard: it preserves guard cells and an occupied Sand cell, paints the allowed area and counts exclusions. [Collaborate](https://github.com/techrote/cybersand/blob/933871a1381bc0c5283886bacde718dfd77cbed9/docs/systems/art-native-context-proposals.md#L225-L241) has a different, stage-level preview conflict policy. Don't infer that the live Windows checkbox behaves identically until checked, or call Focus edge clipping a Protect test. In live Model prompt the Protect checkbox exposes its own rectangle X/Y/W/H fields. Use a disposable patch and an independent sentinel stroke. Measure whether the model generated an overlap and whether the native guard excluded it separately. If Terra avoids the guard entirely, score prompt adherence, not native overlap enforcement, and keep the pinned regression as separate evidence.

## Round 4: Tool wording × enabled shapes

Working save `terra-tool-comparison`. Current settings 128×128, Terra, Hard Wall 58, Context None, 1 turn, 16K output cap, 180 s timeout, Image/Full view/Erase/Protect off. Only the Guidance supplement and actual shape set change within each subject. Stock means exact evaluator Drawing Guidance plus the built-in dynamic suffix; G adds the following literal field glossary to that same stock Guidance, not a replacement or a provider schema. Basic = rectangle/disc/line/pixels. Expanded adds polyline/polygon/airbrush.

| Row | Theme | x20 | x175 | x330 | x485 |
| --- | --- | --- | --- | --- | --- |
| y20 | Winch crawler | Stock/basic | G/basic | G/expanded | Stock/expanded |
| y175 | Foundry salvage drone | Stock/expanded | G/expanded | G/basic | Stock/basic |

Winch brief: “Draw a squat side-view scrapyard winch crawler. A tapered wedge carapace rides above three distinct bent feet; its little articulated crane ends in a split hook. Give it one skewed valve or cable detail. Keep clean air under the body and between the claw tips. No text or surroundings.”

Drone brief: “Draw a side-view floating foundry salvage drone. A split crescent shell frames an open core and one articulated claw hangs below. The shell should feel built from angled plates; add a short loose conduit or a rivet cluster. No text or surroundings.”

Glossary prefix: “Tool glossary (field names are literal, use only enabled shapes):” followed by compact JSON:

```json
{"rectangle":"Solid block; ordered inclusive x0,y0,x1,y1.","disc":"Round mass; x,y,radius.","line":"Round-ended stroke; x0,y0,x1,y1, optional integer width.","pixels":"Sparse exact cells; points:[[x,y],...].","polyline":"Connected stroke; points:[[x,y],...], optional integer width.","polygon":"Closed filled outline; points:[[x,y],...] with at least 3 pairs.","airbrush":"Stippled disc; x,y,radius, optional density/hardness 0–1 and integer seed."}
```

The owner found the wording-grid figures goofy, not grimdank. Keep that as a style label, independently of parse/geometry and brief adherence. An expressive cartoon stance may be useful elsewhere; do not score it as a win for this scrapyard theme. Results follow below.

### Round 4 results · all eight attempted

| Request | Subject / tools | Native result | In / Out |
| --- | --- | --- | ---: |
| 34 | Winch / Stock basic | No paint; no final ] | 369 / 1735 |
| 35 | Winch / G basic | No paint; no final ] | 505 / 1367 |
| 36 | Winch / G expanded | 4047 changed, 0 skipped | 513 / 1336 |
| 37 | Winch / Stock expanded | 3234 changed, 3 skipped | 377 / 1044 |
| 38 | Drone / Stock expanded | 3856 changed, 0 skipped | 367 / 1333 |
| 39 | Drone / G expanded | 3221 changed, 0 skipped | 503 / 996 |
| 40 | Drone / G basic | 2976 changed, 0 skipped | 495 / 1542 |
| 41 | Drone / Stock basic | 3313 changed, 0 skipped | 359 / 1843 |

Saved and reopened `terra-tool-comparison`. Both basic winch arrays failed below 2K output despite the fixed 16K limit; expanded winches both painted and produced clearer tapered/crane geometry. All four drones painted. Expanded G left the largest open central cutout among those two variants; expanded stock filled much of the requested open core with a disc. Basic G still gave a readable rim but partly filled it with machinery. Basic stock produced extra stray core pieces. G did not change admission (3/4 each); expanded shape sets had 4/4 native applies versus 2/4 basic at this sample size. No general reliability or preferred aesthetic rule from two briefs. The successful #39 reply ended with an extra brace after a complete array, which Workbench admitted; don't use an ends-with-bracket check as a universal parser verdict. Provider responses took 10.1–16.3 s here.

### Round 5 start protocol

Use `terra-art-study-01-detail` as the read-only source, save a separate `terra-reference-studies` working copy. Ring drone source bounds (176,8,128,106), blank destination (320,8,128,106), joint Focus (176,8,272,106). For the crawler use its source (26,128,128,128) and blank destination (26,275,128,128); joint Focus (26,128,128,275). Enable Protect over the source only, set image scope to Focus and Context None. Test four combinations per subject: Image off/on × explicit landmarks absent/present. Use the same untouched target at the start of each, inspect and record before Undo, retain the winning outcome as a working milestone. IF source/target not visible as expected, adjust viewport and verify mapping before sending. ImageGen arbitrary attachment is unavailable here; this is native-reference following only. Do not overwrite owner, pilot or comparison saves.


### Round 5 interim: drone, first three arms

| Request | Image / anchors | Native changed | In / Out | Visual outcome |
| --- | --- | ---: | ---: | --- |
| 42 | Off / absent | 3028 | 542 / 1072 | Sideways tracked vehicle, no crescent or central aperture. |
| 43 | On / absent | 2744 | 684 / 1886 | Readable open center and serrated right rim; left side opens up, fork drifts left rather than hanging below right. |
| 44 | On / named | 5714 | 716 / 1623 | Smooth left and serrated right silhouette, but center almost completely solid despite naming negative space explicitly. |

All three reached native application with zero exclusions/refusals. Wire inspection found one input message, no previous response ID, and `store:false` each time; only the Image arms carried an `input_image`. Undo restored the original empty target after each arm. #45 is the text-plus-anchors control; do not rank the full matrix until it and the crawler finish. An image can improve global silhouette without reliably preserving voids, and naming a feature is not proof that the model enacted it. Source Protect was enabled, but these zero-exclusion results do not establish overlap behavior.


### Round 5 complete: two four-way comparisons

| Request | Subject / Image / anchors | Changed / excluded / refused | In / Out | Visual outcome |
| --- | --- | ---: | ---: | --- |
| 45 | Drone / off / named | No application | 574 / 1648 | Provider reported completed, but Workbench rejected the drawing array. No substitute trial counted. |
| 46 | Crawler / off / named | 5802 / 0 / 0 | 569 / 1360 | Three bent legs and small stalk; wider, rounded shell, no cut vent slashes. |
| 47 | Crawler / on / named | 5033 / 0 / 0 | 728 / 1908 | Closest stance and low tapered shell, crooked stalk intact, small gaps near lower edge rather than clean side vents. Retained. |
| 48 | Crawler / on / absent | 5483 / 1 / 0 | 696 / 1329 | Low shell, three legs and stalk; left leg less resolved, vents not readable. One native exclusion; combined count alone does not prove Protect rather than Focus clipping. |
| 49 | Crawler / off / absent | 7883 / 0 / 0 | 537 / 1082 | Tracked crane, not a three-legged crawler. |

The attached image bytes matched between the two drone image conditions and between the two crawler image conditions. One input message per request, no previous response ID, `store:false`; the source was not edited. Seven out of eight painted. The Image arms consistently retained more of the actual source silhouettes than the unanchored text baselines. Adding named landmarks helped the crawler silhouette and hurt the drone's aperture. Neither combination reliably reproduces topology or cut details; verify those separately and reserve a cut pass where necessary. `terra-reference-studies` was saved at #47 and reopened after all eight arms, showing the source in place and the retained crawler below it. Both originals remain untouched.

### Round 6 guard fixture

The matched live erase test already ran as #6/#7 (see the hand-cut playbook): same crop, prompt and settings, 0 actual removals with stock versus 40/40 intended with explicit material-0 guidance. For the separate Protect witness use a disposable empty patch: Focus (330,200,32,20), guard (340,204,2,6), Image off, Context None. #50 requests one width-1 stroke from (336,205) to (346,205) across the guard plus a separate sentinel from (336,212) to (338,212). Expected if Terra emits the geometry unchanged: 14 checked, 12 painted, two excluded, none refused. Inspect emitted endpoints before making a native claim. Delete the fixture via Art Undo before saving creative progress.


**Live guard result.** #50 returned both exact requested width-1 strokes. The app checked 14 cells, applied 12 and excluded exactly the in-Focus guard cells (340,205) and (341,205); it refused no operation. Native readback verified both sides of the split stroke and all three sentinel cells. Undo rolled back the 12 actually applied cells. This resolves clipping behavior for the pinned Direct Model prompt flow, not Structured Collaborate.

## Round 7: Short layered paint sequences

Start with the saved reference canvas, using a blank 128-square Focus at (320,128). Image on, Full view off, 16K cap, three automatic turns, only the test Focus crop. Stages are shell with an open core, lower-right forked wrist, then upper-left short sensor stalk, one per response. Keep no more than one in-place milestone per canvas. Inspect which requests carry a refreshed crop and whether the next reply really builds on it. Begin with Context None; before testing Compacted independently verify that prior request state can be isolated without leaking unrelated owner content. One entry in the output ledger per actual provider request, not per requested turn.


| Request | Crop | Native result | In / Out |
| --- | --- | --- | ---: |
| 51 | Image | 2,868 changed: open C-shell | 690 / 505 |
| 52 | Refreshed Image | 254 changed: lower-right fork | 754 / 367 |
| 53 | Refreshed Image | 66 changed: upper-left sensor | 752 / 450 |
| 54 | None | 3,150 changed: broader C-shell | 590 / 260 |
| 55 | None | 392 changed: fork with less convincing attachment | 654 / 358 |
| 56 | None | Drawing array rejected; top-left sensor absent | 652 / 275 |

All admitted turns had zero exclusions/refusals. Both arms Context None, same three-turn instruction, adjacent Focus origins (320,128) and (470,128), same size. Saved both in place on `terra-reference-studies` as finished baseline and experimental incomplete comparison. Image PNG hashes differ across 51/52/53, confirming refresh on actual edits. Separately, measured a finite injected prior **native result summary** in both arms after turn one, even when Context None suppresses prior conversation. The image arm had one input message each, no previous response ID and `store:false`. Thus “None” is not “no continuity” within an automatic run. Neither arm inherited the prior guard-test prompt. These are single runs at different origins; compare actual joins and negative space visually, don't generalize the one parser failure to image vs text. The three requested image stages finished; no additional automatic turns granted. Compacted and Full were not sent against this existing mixed traffic session.

## Round 8: Scanline and Collaborate

Exact Scanline coupon, separate 64×64 blank patches, Context None and Image off: 12×4 top bar, 4×12 vertical stem, one detached dot, 97 expected native cells using Focus-local coordinates. Repeat the same brief, then use Model prompt to compare the ordinary primitive path. Verify exact material readback per cell, no off-patch or accidental prior use. Only genuinely new process/form results earn a durable snapshot; the coupon is not a piece of art. Structured Collaborate is the test for a prose planning loop with no native writes before explicit approval, not a 12-turn Direct substitute.


| Request | Mode | Origin | Expected exact cells | Missing / extra | In / Out | Provider time |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| 57 | Scanline | 320,275 | 97/97 | 0 / 0 | 239 / 122 | 1.69 s |
| 58 | Scanline | 405,275 | 97/97 | 0 / 0 | 239 / 292 | 2.37 s |
| 59 | Ordinary Model prompt | 490,275 | 97/97 | 0 / 0 | 543 / 154 | 1.80 s |

Exact native 0→58 matched the expected normalized set each time. No exclusions or refusals. Same brief and cap; mode-specific wrapper and coordinates necessarily differ. Lower input in Scanline on this coupon; output varied enough that it wasn't consistently cheaper. Do not extrapolate from this little L to authored bitmap scenes. #60 dispatched a fresh bounded prompt and Stop returned Human Stop before any response or native result was observed. The patch remained blank; provider-side cost/cancellation isn't established. Reloaded the already-saved `terra-reference-studies` canvas, which removed all disposable coupons. Joined Structured Collaborative with image, knowledge and session decisions off, using only the synthetic native focus, an applied brief and the current question. Two Discuss requests returned prose with no native write and separate review before both.


Structured Collaborate was verified live through Discuss ×2, Propose, Develop, visual preview, approval of one native stage, and Review ×2; see [the recorded workflow](collaborate-workflow.md). The preview predicted 2,808 changes and the native stage made exactly that many. Caption-only Review didn't see the receipt; supplying exact counts plus current selected-region image gave a specific, usable shoulder-brace suggestion. Saved the original baseline, then used one separate Image-on Model prompt #68 to implement just that improvement: 118 checked, 65 changed, 53 unchanged, no exclusions or refusals (646 / 38 tokens). The fork opening remained visibly clear. Saved in place on `terra-reference-studies`, not an extra map copy.


## Closure: Protect/Erase exact follow-up and phrasing

Fixture Focus (575,275,32,24), guard (585,282,4,8), three width-1 strokes A fully outside (3 cells), B with exactly one inside (4 cells), C fully inside (3 cells). Same emitted coordinates verified on paint, seed, erase and final readback. Model prompt throughout, not Direct JSON window.

| Request | Condition | Checked / changed / excluded | Outcome |
| --- | --- | ---: | --- |
| 69 | Paint, guard on | 10 / 6 / 4 | A applied, B partially applied, C excluded; one overlapping cell did not reject B or the batch. |
| 70 | Paint, guard off on a reset fixture | 10 / 10 / 0 | All exact Hard Wall seed cells written. |
| 71 | Erase, guard on, generic explicit coordinates | No write | Model returned `[]`. It did not exercise native enforcement. |
| 72 | Erase, guard on, explicit native-mask semantics | 10 / 6 / 4 | Correct material 0 operations; all six writable seeded cells erased, no refusals. |
| 75 | Paint all ten again, guard off | 10 / 6 / 0 | Readback found the four exact guarded cells still 58→58, while the other six were 0→58. |

On a separate identical-background 32×24 Focus at (575,315), guard blocked x585–606 across all rows. Equivalent negative “Do not draw on world columns x=585–606” (#73) and positive “Draw only in world columns x=575–584” (#74) applied 33 and 59 cells respectively with zero exclusions and zero refused. Both stayed on the permitted side; one sample each, no wording reliability winner. Positive happened to give a chunkier, easier to see fork. These are model-targeting trials, separate from the exact native guard fixture.

Reopened the saved `terra-reference-studies` after the last readback. Polish, the retained crawler, both turn-budget variants, and all original study figures were still present; no disposable guard/Scanline marks persisted. Earlier freehand, wording and tool sheets were each saved and reopened. Failed sample slots remain blank rather than being silently rerolled. Measurements across request IDs 2–75: 73 provider sends (including the cancelled attempt), 72 usage reports, **48,677 input + 75,395 output tokens**. This is measured workbench throughput, not a billing statement.
