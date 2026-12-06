# Foldlands R2 quality programme

Two increasingly integrated passes per round, with review and an actual
correction recorded before calling each round done. Findings are tracked
separately from planned checks; no “pass” asserted merely for making a file.

| Round | First pass | Second pass | Evidence to keep |
|---|---|---|---|
| 1 | Trace the zero-parallax mismatch | Ship Play-only presentation; compare frame/position behavior | Source math and native viewer witness |
| 2 | Assess foliage as a simulated material | Rebuild real plant/log trees and correct their collision envelopes | Material witness and material IDs per scene |
| 3 | Audit initial active liquids | Rebalance creek/pool lip placement, visible wet traversals and containment | Before/after native inventories |
| 4 | Assess stable and flowing grains | Shape scree, beach bars and ash drifts; adjust for motion and material compatibility | Live dynamic snapshots |
| 5 | Review details with rear layers hidden | Restore natural detail by attaching geology to the Play floor and cave roof | Native crops and contact/corridor review |
| 6 | Audit all routes with enlarged ground features | Correct altitude/placement and replay with proper actor physics | Offline collision envelope + actual inputs |
| 7 | Review interactions and comfort in the combined build | Rework where native shader, controls or layer defaults disagree with author view | Runtime view witnesses plus performance caveats |
| 8 | Audit final load, simulation and preservation | Correct distribution, rerun confirmations on exact saves and reconcile every receipt | Exact save hashes, actual route receipts, install and handoff |

## Working receipts

1. Measured the native rear-versus-Play projection discrepancy at four
   scales; the 2px/cell layered sweep independently produced up to two
   framebuffer pixels of disagreement. Zero parallax did not fix it.
2. Reworked the saved default to native Play-only. First validation
   revealed that the absent rear worlds were deliberately not instantiated,
   so changed the witness to distinguish byte-exact stored rear data from
   the native Play readback. The native opt-in visibility A/B is separate.
3. Native material baseline measured Plant's growth and lack of a hard
   collision bit, unlike native Wood and Oak. Moss Wall is not foliage.
4. Foreground tree placement now uses real native trunks and leaves,
   checked against the buffered route and existing active materials.
   First review found too many skipped locations; reworking dry root sites.
5. First material inventory found the automatic basin heuristic regressed
   the main dive sink from 122k Water cells to 3.6k total sector liquid.
6. Kept the deep native sink and used the new basin solver for surrounding
   seep paths. Rebuilt all inventories before reopening a native save.
7. Reviewed dry and wet grain compatibility (including Dust's ignition
   risk); stock material probes moved Sand and Dust from y33 to y100.
   Kept Dust in cool ash, not next to lava, and actual native granular
   material on the other scree.
8. The Shale framebuffer showed visually heavy continuous gold
   blankets. Notched real bedrock back through the steep heads and
   retained thicker runout toes. The 125-tick draft showed real change.
9. With the rear gone, the cave teeth and offshore relief disappeared.
   Reviewed what actually needed solid presence, not just an attractive
   shape behind the flight line.
10. Put physically grounded mineral shapes on the Play cave lips.
    Added two visible ocean stacks and a low reef. A follow-up inventory
    showed the first stacks displaced excessive sea water, so narrowed
    them, raised the source shoreline coherently, and checked clearance
    and material totals again.
11. Independent join and course review found clipped hard-edged water in
    the dive basin and an 81-cell angled puddle in Brine Mouth. A static
    line scan alone would not have told us whether those placements were
    visually believable.
12. Rebuilt Deep Dive to a nearly level 799–801-cell surface reaching the
    actual banks, and split the Brine Mouth seep. Independent exact-cell
    audit: old unsupported lip depths 157/196 became 2/2, water count
    122,017→123,136, minimum initial dip-route centerline clearance
    32.28→60.00 (compare the prior clipped basin).
13. Opened the revised material scenes in graphical Workbench; toggled the
    old layered art on at the same viewport and measured changed world
    pixels. Confirmed the exact named default had no effective rear plane.
14. Retook the pictures after restoring Comfort and advancing native
    simulation 125 ticks at the same Free-camera viewport. This is a
    deliberate change to the review method: a pretty still is not motion
    evidence. Counted 16,424 and 84,631 changed viewport pixels in Willow
    and Deep Dive respectively at the documented threshold. The full
    Willow replay independently measured living Plant 4,003→8,166 while
    Wood/Oak counts stayed unchanged. The cloth of Dust in Ash Fall is
    relatively settled (26 changed IDs); its mobile Sand and Water are
    the stronger in-play movement there. No claim of Windows FPS.
15. Bound every final source version to its exact 2,048×1,024 CYSSTRAT bytes
    and reopened all sixteen fresh. Actual Arcadelander input reached
    all 128 gates with native materials advancing; performed a separate
    clearance scan of recorded centers against authored hard cells.
16. Changed the installer to distinct R2 labels and made its launcher
    refuse any differing saved bytes or a non-Comfort startup. Static
    distribution audit checks all launchers and ZIP entries; independent
    packaged-loader smokes on exact Willow, Deep Dive and Sea saves
    selected Arcadelander with no sampled rear layer. Reconciled the
    complete archive, full-width masks, observations and Windows limits.
