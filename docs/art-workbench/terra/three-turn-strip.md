# Terra: one 3:1 strip, three assignments

**Best observed sequencing:** numbered coordinate table + Compacted, 2/2 valid three-panel strips, 12.35–13.42 seconds. **Lowest token and request count:** one batched array, 1/2 strips, about 16.2 seconds for either attempt. It is not a measured overall speed win against Compacted here. A malformed one-call array loses the entire strip; a malformed last turn loses only the last panel.

## Setup and evidence

Pinned Windows Creative Workflow 003, `gpt-5.6-terra`, Model prompt, Hard Wall 58, expanded shapes from the study, 16K output cap, 180-second per-request timeout, no Protect/Erase/Full view. Blank 216×72 strips, each split into three disjoint 72×72 squares. Same scout with periscope, fork-boom crawler, open-core drone, and no lettering/scenery; up to 12 operations per figure. Except the named Image arm, Image was off. Changed-cell triplets are **left / middle / right** for each individual request, from native readback. Time is first actual provider dispatch through final response, including gaps between sends but excluding human setup. No streaming timing or service tier proof. Input/output are provider-reported tokens, not billing.

| Delivery | Calls | Strip origin | Changed cells each call | Elapsed | In / Out | Outcome |
| --- | --- | --- | --- | ---: | ---: | --- |
| Plain ordinal, None | 76–78 | (20,20) | 1142/0/0 → 378/0/0 → 267/0/0 | 16.50 s | 2,056 / 1,442 | Left, left, left |
| Numbered table, None | 79–81 | (20,106) | 976/0/0 → 365/0/0 → 427/0/0 | 17.75 s | 2,130 / 1,555 | Left, left, left |
| First empty panel from fresh crop, None | 82–84 | (20,192) | 949/0/0 → 0/1289/0 → 0/0/0 | 24.19 s | 2,500 / 2,227 | Left and middle; surplus closing bracket on right |
| All three in one request, None | 85 | (20,278) | 1016/1359/1603 | 16.20 s | 666 / 1,623 | All three in one array |
| Move Focus while pending, None (16 s minimum between sends) | 86–88 | (20,364) | 968/0/0 → 0/1379/0 → 0/0/0 | 46.20 s | 2,077 / 2,578 | All three snapshots correct; third array missing final bracket |
| Numbered table, Compacted | 89–91 | (20,450) | 1092/0/0 → 0/1729/0 → 0/0/2437 | 13.42 s | 11,144 / 1,361 | All three in order |
| All three in one request, None, repeat | 92 | (20,536) | 0/0/0 | 16.29 s | 666 / 1,611 | No art; missing closing bracket |
| Compacted translation error, excluded | 93–95 | (260,20) | 1164/0/0 → 0/1124/0 → 0/0/0 | 14.85 s | 12,487 / 1,403 | Operator supplied wrong bounds. 1,031 cells rejected by Focus on turn 3. |
| Numbered table, Compacted, corrected repeat | 96–98 | (260,106) | 1140/0/0 → 0/1148/0 → 0/0/1212 | 12.35 s | 10,995 / 1,321 | All three in order |

The standard [Workbench continuation](https://github.com/techrote/cybersand/blob/933871a1381bc0c5283886bacde718dfd77cbed9/godot/scripts/art_batch_panel.gd#L1817-L1898) reuses task text and appends a latest native-result summary, but supplies no ordinal. In None, each request carried one input message and no previous response ID. In [Compacted](https://github.com/techrote/cybersand/blob/933871a1381bc0c5283886bacde718dfd77cbed9/godot/scripts/art_batch_panel.gd#L1671-L1695), the recent history includes a maximum of 12 saved entries; these requests carried 14 total input messages including wrapper/current input. Verified the prior entries were from this synthetic strip study before enabling it. Keep it off in mixed sessions unless disclosure is appropriate.

For live Focus, set Turns=3, temporarily set **Limits → Gap s = 16**, and begin at Focus (20,364,72,72). While each provider request was waiting, move x to 92 and then 164, only after observing that the preceding request was dispatched. Traffic confirmed x=20/92/164 on requests 86/87/88; the first two native writes stayed in their original dispatched squares after the changes. Request 88 coordinates targeted the right square, but it did not paint. Without added pacing the next request followed the preceding response in roughly 0.3–0.5 seconds. Don't rely on getting there by hand. For the crop arm, each image was a fresh 333×111 full-strip crop; right-hand operation coordinates were also in the correct panel, before parsing rejected the duplicate bracket.

## Reusable prompts

Use the same short art brief for all methods. For an automatic, context-aware sequence append:

```text
Turn schedule (world coordinates; y=106..177 for all):
1 | Scout | x=260..331
2 | Crane | x=332..403
3 | Foundry | x=404..475
Use only the row for the current turn. One complete operation array for
one new figure. Do not retouch a previous panel.
```

For a single call use Turns=1, Context=None, and replace the schedule with: “Draw all three now, in this one response. Return ONE complete operation array, all three figures in panel order, at most 12 operations per panel and 36 overall. No separate arrays and no future turns.” Use inclusive world-coordinate panel ranges. The retained batched strip has the cleanest simple ring; the correctly translated Compacted repeat has a more irregular open ring. The first Compacted ring was more crowded. Visual ranking remains unblinded and the sample small.

Saved all rows on native `terra-three-turn-strip` and reopened it; earlier study saves were untouched. Restored Gap=0, Turns=1, Context=None. Run two was not started. Next choice: use Compacted with a verified clean/related history for sequential work, and one call for cheap independent drafts where a full-strip retry is acceptable. For definitive throughput compare paired replicates with response completion and first-token events instrumented separately; the present results do not establish queuing, TTFT, or the priority of free-token requests.
