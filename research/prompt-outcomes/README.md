# What the sandmapping prompts actually produced

**Recommendation:** Keep the precise camera rule. Brief the structure and the theme independently: decide where the mass and void go, how the main route crosses them, and only then what belongs there. Ask for one location per canvas. Change one thing when correcting drift, then judge the pixels before declaring the edit worked.

This is a retrospective and a reusable scorecard, not a new map commission. No schedules were edited or run; no images were generated for this audit.

## What is covered

- **29 paused task definitions** read: 12 SANDMAPPERS, 14 SANDMAPS image workers, and three SANDMAPS coordination tasks. The [inventory](saved-prompt-inventory.csv) fingerprints their final saved wording, not the text sent to image generation for a particular run. The older SANDMAPS Sci-Fi Worlds author is visible in the early conversation and output ledger but was not among the 29 recovered snapshots.
- **174 of 439 public artworks** matched by a unique exact suggested filename in a worker reply and in the [pinned catalogue](https://github.com/techrote/sandmapsreference/blob/cf8b8f9e7bb4c4d22312be141555bc41250d3c6a/catalogue.json). The [join ledger](gallery-links.csv) carries the reply time and original catalogue link classification: 38 direct links and 136 adjacent-image matches. This identifies reported outcomes, not necessarily raw output byte identity. All 439 catalogue rows have a null generation prompt. Existing visual tags are useful corroboration, not input text.
- **36 public images visually spot-checked**, selected to show contrasts and failure clusters, not a random sample. See [casebook](casebook.md) and [review IDs](reviewed-ids.txt). The remaining joined records were not visually scored.
- **50 later candidate filenames** in the visible 22–25 Nov replies did not join the pinned catalogue. Some are actual image links, others are reports or alternate filenames for the same artwork. This is not 50 confirmed assets or a failure count. These later SANDMAPPERS jobs are a separate, incompletely harvested cohort. Do not rank their themes against the curated gallery on these data.

### Provenance ladder

| Evidence | What it supports | What it does not support |
| --- | --- | --- |
| Exact version + run + image bytes, verified | Attribution of that result to that input | Individual fragment causality without a control |
| Time-stamped shepherd report + filename-linked before/after artwork | A visible change after a reported intervention | A measured treatment effect or proof the effective model prompt was identical to saved text |
| Filename-linked output + saved definition | Outcome and plausible prompt family | Version assignment from a final snapshot |
| Output report without accessible pixels | Reported delivery or reported problem | Visual compliance, distinctness, or playability |
| Gallery tags/captions alone | Searchable traits and possible candidates | Prompt wording, labels for missing generations, or acceptance rate |

The catalogue is curated and excludes unharvested work, failures and some alternates. An image near a task update is not automatically post-treatment: image calls may have started earlier. Separate export time, reply time, and generation time. Do not substitute filename time for run time. Structural variation and fidelity have opposite rankings in an original brief versus a refinement brief.

## Prompt structure: what I'd reuse first

This is an **authoring priority**, not a leaderboard for historical worker productivity. See [fragment register](fragments.csv) for useful wording, scope, support and failure modes.

1. **Contract → structure → material/theme → checks.** Lock projection and a single scene, then independently choose dominant mass, void location, route and landmark, then give the architecture a reason to exist. Finish with observable rejects rather than another paragraph of adjectives. Artist interventions on Information Strata, Civic and Orbital show useful changes along these concrete axes.
2. **Source locks → one repair → checks**, specifically for refinements. Lock the landmark outline, void and primary route, then change only the targeted defects. Ask for truthful fallback if no source pixels were seen. A new pretty cave is not a successful repair.
3. **Shared contract + independent premise cards** for a series. Rotate landform and circulation as different axes from geology, era, density and lighting. Use a recent contact sheet to reject matching silhouettes. Small preset menus without memory can switch motifs but still repeat over adjacent runs.
4. **Shared contract + theme-only variants**, usable for an initial sketch but insufficient as a long-running diversity policy. Common geometry can win even when the broad themes differ. The later 2048-square mappers don't have a fair gallery comparison yet.
5. **Ever-growing instructions and standing “next image” examples** are the least reusable. A well-specified next intervention can be useful once; retaining it next to a separate fixed rotation and a growing ban list makes intent less clear. Archive edit history outside the runtime prompt.

### Reusable camera and layout block

> Draw one orthographic 2D side elevation with the camera exactly perpendicular to the gameplay plane. Floors are horizontal profiles and walls are vertical profiles. Show no walkable platform tops, receding floor planes, vanishing lines, or three-quarter architecture. Distant scenic layers may suggest depth, but cannot read as collision or shift the projection. Draw the primary route as visibly supported cross-section geometry; connectors touch both landings.
>
> Before detailing, fix the dominant mass, the position and shape of the largest empty space, and the route that connects three landmarks. Change the silhouette and route, not just the materials or colors, when making a new piece.

For **GEN → imagegen** keep this as a refinement brief: preserve the projected geometry, openings, normalized scale and panel-free frame; ask for weathering and material detail, not a new floorplan. For a portrait flight map, make clearances, turning space and recovery routes explicit; do not copy the legacy “walk edge-to-edge” condition as a universal rule. For an alpha asset, make transparency a verified output requirement; for a full scene, empty-for-travel does not mean transparent scenery. None of these images alone proves actual CyberSand movement.

## Use the ranking system

See [scorecard and test design](evaluation.md). The historical register ranks what to reuse and what to test, with contrary examples. The script can rank measured prompt structures or one-fragment variants against a paired control once actual experimental scores are entered. The historical join is deliberately **not** fed into its causal comparison.
