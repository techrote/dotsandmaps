# Actor and mover notebook

Living notes for CyberSand map authors. Find the mover first, then size the route. A trick that works once in a fixture is a starting point, not a clearance guarantee or a claim about which actor feels best.

**Evidence language:** **Observed** = scripted ordinary inputs into the real Workbench; **Source** = behavior or controls read in the pinned engine; **Try** = promising technique or layout, not confirmed. Record **human playtest** separately. Do not turn “not tested” into “not supported.”

## Entry index

- [Gyrocrate: wind up, roll, then hop](#gyrocrate-wind-up-roll-then-hop)
- [Afterimage and Trials Rat](#afterimage-and-trials-rat)
- [Runner, Pouncer and Springjack](#runner-pouncer-and-springjack)
- [Midge: takeoff is not landing](#midge-takeoff-is-not-landing)
- [Scripting and replay errata](#scripting-and-replay-errata)
- [How to add an entry](#how-to-add-an-entry)

## Baseline: 2026-12-06

[Trial record in workshop issue #1](https://github.com/techrote/dotsandmaps/issues/1) · [engine source revision](https://github.com/techrote/cybersand/commit/3af38ea9635445c4e415fef8acd688859fd26649)

Headless Linux, Godot 4.7.2, Rapier2D 0.35.2. A 512 × 512 native STRATA fixture with an ordinary Wall deck, one stock actor and a fresh start per trial. Selected and piloted through Workbench. Pose samples came from the physical session, with no actor teleportation. Distances are **native cells**; rise is chassis-center displacement, not cleared step height. No camera readability, controller feel, or human route completion was tested. Recheck all of this on the actual map and evaluator.

## Gyrocrate: wind up, roll, then hop

- **Source, `gyrocrate`:** Primary winds up the flywheel; Secondary spends charge for a hop when supported and off cooldown. Charging increases the hop; a weak or mistimed hop is not evidence that the actor cannot jump. In this build Gyrocrate is in Mechanical Utilities, not the formal Player movement tab. Find it by name, not by a memorized tab or index.
- **Observed:** A wound-up hop from rest rose about **31 cells**, but trying to steer only after takeoff barely moved it sideways. Rolling before takeoff reached the **8-cell** step. Starting the hop **eight simulation ticks earlier** with the same approach reached the **16-cell** step. The **24-cell** face stopped both tested rolling sequences; the actor could reverse back to the lower deck. These are tested sequences, not a height ceiling. After reaching the 8- and 16-cell ledges, continuing the drive could carry the crate off the far side; do not count reaching the top as a settled stop.
- **Replay recipe:** deck top y=348; test step x=266–307, rising from the deck; spawn near x=252 and settle before winding up. In the running variants, rightward input began at elapsed tick 354 and Secondary began at 372 (later) or 364 (earlier), with Primary released before the hop. The central observation is that contact timing at the near rim changes with the approach even when free-air rise looks ample. Use the same start and support between comparisons.
- **Try / design:** Put a visible, straight run-up before the first hop. Give the player somewhere to brake after the landing and catch decks on the far side. Prefer forgiving low stair flights over a tall vertical face on the mandatory route. For [Counterweight City](../gallery/cutting-room/README.md), test both directions at the bridge–gate–freight joint, including back-out clearance. The gallery path and its reveal are not a physical test.

## Afterimage and Trials Rat

| Actor | Source/control distinction | Observed on the fixture | Try in a map |
| --- | --- | --- | --- |
| **Afterimage** (`acrobat`) | Horizontal run/steer; separate jump presses; official moves include slide, roll, bullet jump and airglide. | Single jump rose ~13 cells; the tested second press raised that to ~24. Accelerated much faster than Gyrocrate. | Put the first double jump in sight of a safe landing. Retest with a running start, a late second press, and an overshoot catch. Do not require slide or bullet jump from these results alone. |
| **Trials Rat** (`trialsbike`) | Throttle uses negative/positive **move.y**; **move.x** is lean/rotation. Hold Primary to preload, release to hop; Secondary brakes. | Charged hop rose ~15 cells. A short reverse command did **not** immediately reverse travel in the tested run. | Brake before switching direction; test whether this beats brute reverse at the available stopping distance. Start on a broad side route rather than a blind switchback. |

See the [Player catalog and control cards](https://github.com/techrote/cybersand/blob/3af38ea9635445c4e415fef8acd688859fd26649/godot/scripts/player_actor_catalog.gd) and [vehicle input mapping](https://github.com/techrote/cybersand/blob/3af38ea9635445c4e415fef8acd688859fd26649/godot/scripts/player_vehicle_controller.gd). For controls in a user-facing map, copy from the actual target build or verify them at the keyboard/controller.

## Runner, Pouncer and Springjack

| Actor | Observed | Try / layout consequence |
| --- | --- | --- |
| **Runner** (`runner`) | ~14-cell single jump; shorter than the charged movers in this test. | Use as the simple comparison actor. Require its own ledge witness if claiming it can take a shortcut; don't inherit Gyrocrate's clearances. |
| **Pouncer** (`pouncer`) | Hold Primary, then **release** to leap; ~31-cell chassis rise in the charged trial. | Teach a charge/release on a safe deck before putting it by a drop. Try a forgiving organic ascent and test glide/recovery separately. |
| **Springjack** (`springjack`) | Secondary preload before a Primary pogo gave ~31 cells in the tested sequence. | A rhythmic short-hop route is a candidate, not qualified. Test repeated strokes separately from a single charged hop and leave headroom over the next landing. |

Same rounded peak height does not imply the same horizontal reach, headroom, contact shape, recovery, or input timing. The [physical rig implementation](https://github.com/techrote/cybersand/blob/3af38ea9635445c4e415fef8acd688859fd26649/godot/scripts/physical_actor_rig.gd) is where to verify action gates, support, cooldown and current charge logic.

## Midge: takeoff is not landing

- **Observed:** A fixed-input first attempt did not complete the observation window. A second run with bounded analogue steering and waypoint feedback rose ~70 cells and returned to the deck. The longer run confirmed contact and near-rest. This was a test driver operating the ordinary control path, not a player automating a craft in the engine or a human flight-feel test.
- **Try:** Keep Midge on a clearly marked optional Orbital exterior route. Give it approach space and room to arrest vertical motion. Qualify clearing a corner, a slow approach, actual deck contact, and a go-around separately. Do not infer that the player can stop in a space just because the body fits there statically.
- **Erratum:** Fleet actions may go through a different admitted-input path from physical Player actors; in this baseline the human flight path admitted the movement axes here. Do not expect every human action field to produce the same result across actor families. Verify the [session admission code](https://github.com/techrote/cybersand/blob/3af38ea9635445c4e415fef8acd688859fd26649/godot/scripts/physical_actor_session.gd) and use the actual inputs that survive it.

## Scripting and replay errata

1. **Get a valid baseline.** Pin the application, native libraries, controller definition/ID, materials, gravity, normal-speed tick rate, actor spawn and fixture. Note pilot versus vehicle/controller. Select and pilot the actor via the real Workbench before Play. Start fresh and confirm the body has settled before the first input. Never bypass a qualification gate by changing the actor pose.
2. **Drive the player path, not the physics object.** Submit normalized inputs through the existing player-input lane. Schedule from completed simulation ticks, not wall-clock sleeps or render frames. Preserve holds, releases and neutral ticks; those differences matter for Pouncer, Trials Rat and Afterimage. Use a timeout only as a guard. A timeout or denied command is not an actor limit. An example [external Workbench driver](https://github.com/techrote/cybersand/blob/3af38ea9635445c4e415fef8acd688859fd26649/godot/tools/qualify_workbench_strata2.gd) uses the existing session path instead of patching body state.
3. **Measure each gate separately.** Log action edges, chassis pose/velocity, support or contact when available, furthest progress and retries. A centerline crest is not a cleared lip. A cleared lip is not a landing. A landing is not a stop or recoverable turn. Require a sustained landing on the correct surface, then test a stop, overshoot or safe retreat. If contact is inferred from pose and velocity, say so.
4. **Sweep one factor at a time.** Compare standing vs rolling hops; shift the input by a few ticks at the same start and speed; vary step height, lip setback and landing depth separately. Include misses with successful resets. Only promote a route to mandatory after it survives reasonable timing variation and a fresh load.
5. **Play the camera too.** At normal scale/speed, can a player see the cue, launch point and safe landing before they commit? In layered scenes, check that decorative edges don't read as footholds. For a cutaway, hiding the façade must not change collision. See [vertical map design](vertical-map-design.md) and [qualification](workbench-and-qualification.md).

## How to add an entry

Append a dated note under the actor, or add a new actor heading and index entry. Keep previous results; correct or supersede them with a pinned build and the reason for the change. Link the test report or issue. Mark **Observed**, **Source**, **Try**, or **Human playtest** and record the negative result that would most help the next person.

```text
Date / exact game + native build / platform / driver:
Actor stable ID / configured controller / pilot or vehicle:
Fixture / gravity / support and at-rest spawn / units:
Tick-addressed approach, hold, release, landing or abort:
Observed rise, cross/contact, stop/recovery, retries:
Known miss or unresolved camera/controller issue:
Practical map tradeoff / evidence link:
```

## Workshop pilot findings: 2026-12-06

- **Observed, Afterimage repeatability:** an independent Workbench ledge driver reached and stopped on an 8-cell riser with its single jump. Its first jump was arrested by a 16-cell face; a second press recovered to the top and settled. The 8-cell trial traveled about 85 cells horizontally from launch to landing under that test's continuous input. Reserve run-out and test braking on the authored deck instead of using the footprint as the clearance budget.
- **Observed, matchup changes on a real chain:** Pouncer and Afterimage both reached and settled on separate 8- and 16-cell steps in independent tests. Pouncer cleared only six of thirteen in the X11 prototype route under the tested input, while Afterimage reached all thirteen. Pouncer's independent retreat needed a longer reverse interval to clear a lip. Keep detached fixture success separate from a chain of support transitions. This result supports Afterimage for this revision of X11, not a universal mover ranking.
- **Observed, Gyrocrate on A07:** different Workbench input drivers completed the freight and east needle descents, with distinct stops at their catches and sustained settling after a shared 12-cell **terraced rise**. This is a gentler design than a 12-cell vertical lip. The paths rejoin in the refuge; no whole-course return to the top was shown. Use catch decks, reachable reverse inputs, and a climb that does not require a single-frame hop on the mandatory route.

See the [three pilot evidence packs](../maps/portrait-pilots/README.md). Detached fixtures and real native scripted courses are different evidence classes; neither is a human controls verdict.

## Living Portraits: mounted flyers and NPC validation

- The exact Strata 004 Review Fleet declares **no physical Usable mount** on Midge. Its nozzles are a separate feature. Do not pass an incompatible starting `usable_index` or claim a physical item on it. Some 4LY actuator paths accept only movement payloads; inspect ordinary human-command admission as well as physical mount topology.
- Stock physical Skimmer and Vector Rush are mount-capable in this build. Save the supported tool as starting actor control configuration and verify the held body, accepted native worker receipt and actual material footprint. Compare a fresh no-trigger run or a region with zero possible natural ingress; increased material in an already-flowing basin is not a clean tool witness. Sand Scatter deposits a carried powder fan; Water Capsule releases carried water on impact. Neither is proof that an existing stockpile was pushed as a whole.
- Give the mounted flyer somewhere to stop and fire that is off the flight line. Re-test the same save and loaded rig through the real clearance; a lighter predecessor's trajectory does not qualify a mounted revision. Leave a dry way around stock water/powder, and record before/after native Play occupancy and escaped material. Occupied liquid cells are not liquid mass.
- A scripted motion controller's input count plus visible displacement is stronger evidence than an actor sprite. For reactive Ambient, log the selected intent or override tied to an observed ledge, material, neighbor, or point. A paired same-save controller-disabled run helps separate actuation from gravity, pressure and collision.

See the [Living Portraits map and evidence archives](../maps/portrait-living/README.md) for exact actor choices and tested scope.
