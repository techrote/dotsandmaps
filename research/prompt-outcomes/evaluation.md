# Scorecard and ranking protocol

Use this to compare whole prompt **structures** or individual **fragments**; keep those experiments separate. This protocol has not run any image generation.

## Blinded scoring

Write one brief and one frozen set of acceptance rules before rendering. Have reviewers inspect pixels without captions or variant names. Resolve rater disagreement with a short reason and keep the unadjudicated sheets. Keep generation misses and bad outputs, not just the harvest. A reviewed missing output is an observed 0, whereas an inaccessible or unreviewed output is **unknown** and goes in a separate coverage report.

| Dimension | Score |
| --- | --- |
| Delivery | 1 = real readable PNG, 0 = failed/suppressed or substituted prose. An independently generated image and a collage salvage are not equivalent. |
| Camera | 0 = materially oblique; 1 = mostly side-on with misleading floor tops/receding paths; 2 = gameplay geometry cleanly side-on. Background parallax is OK. |
| Single scene | 1 = same continuous spatial scene, 0 = strips/grid/multiple incompatible rooms presented as separate designs. |
| Fidelity | 0 = wrong theme/source; 1 = recognizable but material departure; 2 = specified purpose reads, or for edits the source landmarks and dominant geometry remain intact. |
| Route clarity | 0 = obvious disconnect; 1 = readable intent but ambiguous lands/joins; 2 = supported primary route, connected transitions, legible path versus decoration. Score visually; it never replaces a playthrough. |
| Targeted novelty | 0 = same layout with cosmetic changes; 1 = one useful structural change; 2 = clearly different mass/void arrangement **and** circulation from recent peers. For refinement, judge novelty only within the allowed edit (e.g. better weathering or clarity), never reward deviating from the source. |
| Art coherence | 0 = visual noise/conflicting scale; 1 = readable but uniform; 2 = clear focal hierarchy, coherent material relationships, purposeful detailing. |
| Target technical check | 1 = passed, 0 = failed. Ordinary art: dimensions/format and clean export as specified. Alpha assets: log centre zero-alpha %, edge zero-alpha %, binary fraction and silhouette checks on the actual PNG; preset thresholds before review (e.g. centre ≥25%, edge ≤2% for an enclosed cutout asset), not one policy for every map. For GEN edits, record overlay drift at fixed landmark anchors. |

For the scorecard a usable output passes delivery, camera=2, single scene, technical, and fidelity ≥1. Reference-locked runs require fidelity=2; the script switches this with mode. A route clarity 0 is a failure in both modes. Other dimensions rank outputs after passing the gates. Keep both usable yield and aesthetic scores; prettier survivors must not hide a high failure rate.

## Fair comparison

1. **Structure trial:** compare an undifferentiated shared theme brief vs. explicitly ordered camera → mass/void/route → theme → checks. Use the same words and inputs where practical so an order test is not a content test. Do one original batch and one source-locked refinement batch, not a mixed score.
2. **Fragment trials:** hold the structure fixed. Prioritize the projection exclusion list; independent structure/purpose cards vs. themed variants; one-scene cue vs. file-count cue only; and explicit source locks vs. free repaint. Change only the target fragment. Leave camera and source fidelity intact in production; weaker controls are experiments only.
3. Pair blocks by theme, aspect, model/build and source image or GEN seed when supported; use fresh independents and randomize arm order. If imagegen has no controllable seed, don't invent one. Use ≥4 materially different themes/GEN seeds and ≥3 matched blocks per theme for a directional pilot, more for a promotion decision. Keep consecutive siblings together as one block. Run batches for true repetition rather than choosing hand-picked winners.
4. Preserve prompt and output hashes, attempt/run IDs, model if exposed, aspect, source IDs, phase, raw vs. postprocessed, actual file counts, variant assignment and timestamps in your working manifest. A single PNG stored with evidence is worth more than a scheduled status summary alone. Publish only authorized source pixels and redacted provenance.
5. Run the same compatibility check for all map variants; a concept score is not a STRATA test. Report per-arm delivery and pass rate, paired deltas and number of independent blocks, plus repeats and outcomes that drifted. Keep all expected rows explicit, including failures. Unknown/unharvested rows aren't a run success or failure.
6. **Decision rule:** rank comparisons only inside a common experiment with complete, identical block sets. Primary sort: paired usable-yield delta; then paired route/novelty/art utility among usable outputs, with failures worth zero utility. Flag coverage issues and report per-analyzable experiment sample size; ≥12 blocks is enough for the pilot label, not for a causal or statistical claim by itself. Never pool survivor-only historical crops into the paired ranking.

## Run the scorer

From this directory:

```sh
python rank.py trial.csv
python -m unittest discover -p 'test_rank.py'
```

The [blank template](trial-template.csv) lists the required columns. Each row is one planned output slot, not one selected image. `experiment` identifies the frozen comparison (e.g. `STRUCT-001`, `FRAG-CAMERA-001`). Use the same `control` arm once per block and compare any named alternate arms. `specimen` is the planned image slot ID, identical across arms inside a block. `mode` is `original` or `refinement`. Score visible failures as zeros, not missing values. Hold truly unknown outputs outside the CSV and publish their counts; do not present complete-case results as full yield. The scorer requires identical blocks and specimen IDs so an omitted failure can't silently give a larger result for one arm. It ranks against control inside each experiment only and flags smaller samples as exploratory.
