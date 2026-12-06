# How to design for verticality

**Recommended starting canvas, not a committed brief:** 1024 × 2048 if supported by the pinned evaluator. Compose in native-cell space. Make the overall image useful, but design first for what fits in the normal camera.

## Route grammar
- **Spine:** one obvious line of progress must read from spawn. Add a visible cue for the first ascent or descent; a single empty giant chimney is not a route.
- **Crossings:** alternate sides, horizontal breathers and near/medium/far turns. Build distinct rooms at lower, middle and upper altitudes. Use an early preview of the top objective if the sightline makes sense.
- **Loop:** a distinct rejoin at a different height gives a second traversal rhythm. A scenic branch that stops at a viewpoint is not a loop. A different coloured duplicate corridor is not a meaningful alternative.
- **Recovery:** include air pullouts, landing ledges, clockwise and anticlockwise correction space, and a way to recover from a missed turn. Keep a dry fallback route if an optional basin floods beyond its intended area.
- **Tools:** tell the player what the actor really supports. A rendered ladder is not a climbing mechanic; a bay called a lift does not move without a working lift system. A Midge route requires piloting the supplied craft. Separate clearance or capability requirements for a runner, Midge, vehicle, digging route, or actual lift.

## Verification
Check the actual hull and turn behavior. Previous maps used a 4 × 3 native-cell Midge footprint and a substantially larger buffer; verify the current actor and build instead of copying those numbers. Straight-line or polygon-clearance checks and flood fills miss dynamics, contact, momentum, and overshoot. Instrument ordinary game inputs and start from the actual gameplay spawn; do not teleport between waypoints. Report which turns, contacts, and recovery cases were exercised. Tool-required routes are not ordinary traversal and should never count as such.

## Where to put the detail
Put the work where the player slows down: bends, landings, optional alcoves, thresholds, and the last climb. Repeat a recognizable handrail, trim, or lamp language. Use sky, large silhouettes and intervening darkness as punctuation; the view does not need equal texture everywhere. Keep decorative paths subdued when they meet a physical gap. Review full height, then three to five tight views, then the flight path overlaid. If those disagree, prefer the real play experience.
