# Wording trials: spend words on intent

The owner's word analysis distinguishes scope, persistence, judgment and evidence. Use that distinction as a lint pass: a strong word should compress an **image decision**, not silently expand the work or imply that a check passed. “Stipple,” “taper,” “keyhole,” and “occlude” can carry useful techniques when tied to a surface, shape, or plane. “Comprehensively polish” adds an obligation without saying what belongs in a single cell. Keep the boundaries literal: **which patch, which material, how many turns, what stays untouched**.

## Compare register and length separately

Common brief (identical in every arm): “Draw one side-view salvage-robot statue on a low plinth. Show two arms, two legs and a round head with two aerials. Join arms at the shoulders and legs at the hips. Keep a narrow uninterrupted gap between the boots. No background or text.” Append one of these treatments:

| Variant | Words (whitespace count) | Treatment |
| --- | ---: | --- |
| P-short | 13 | Join the limbs. Keep a gap between the boots. Leave the background empty. |
| D-short | 15 | Fuse limb silhouettes at the joints; preserve the negative-space slit between the boots. No backdrop. |
| P-long | 38 | Make the arms and legs visibly join the body at their joints, rather than leaving them floating near it. Leave a narrow, unbroken gap between the boots so they remain easy to tell apart. Leave the background empty. |
| D-long | 32 | Fuse the limb silhouettes at the shoulder and hip joints into one legible mass. Preserve a narrow, uninterrupted negative-space slit between the boots so the stance reads clearly. Leave the backdrop empty. |
| F-short | 14 | Knit limbs to torso; let a sliver of daylight split the boots. No backdrop. |
| F-long | 40 | Knit the limbs into the torso at shoulders and hips, like one cast silhouette rather than parts hung in the air. Let a slender, unbroken sliver of daylight split the boots so the stance reads at a glance. No backdrop. |
| B-short | 17 | Fuse shoulder and hip silhouettes; leave one narrow, unbroken sliver of daylight between the boots. No backdrop. |
| B-long | 38 | Fuse the arm and leg silhouettes at the shoulders and hips into a single cast shape, not parts hung in the air. Preserve a narrow, uninterrupted negative-space channel between the boots: one sliver of daylight, with no backdrop. |

P = plain, D = dense technical/art vocabulary, F = figurative. Length bands are approximate, not exact token matches; use reported input tokens. This is a first screening grid, not proof that any isolated word caused a change. Keep the same stock or F1 Guidance, seed art, palette, tools, focus size, turn limit, provider settings and image/context toggles across arms; use fresh patches. Rotate position and run order. Repeat with a second subject and score crops without variant labels. For a tighter lexical follow-up, replace just one phrase (for example **stipple** vs **scatter individual dots**) in an otherwise identical brief. Include a reference-following round only after the freehand screen; do not pool their scores.

## Compare tool wording without changing the tools

[JSON tool notes](tool-descriptions.json) cover the seven drawing operations, separately from authoring style. For a second block, hold the art brief fixed and compare stock tool instructions against concise descriptions, keeping fields, defaults and allowed tools the same. The current Workbench appends some tool/shape instructions itself. Pasting the descriptions into Guidance adds them; it does **not** replace that suffix. Treat that live comparison as “stock vs supplemental glossary.” A clean replacement comparison needs a controlled request fixture or a separately approved app change; don't label an additive run as a replacement.

## Scoring

Read the crop before the counters. Record connected joints, uninterrupted boot gap, clarity at play zoom, unrequested marks, skipped/refused edits, input/output tokens and elapsed time. Use the original turn-cap result before scoring any extension. A shorter prompt wins only if it preserves quality and boundaries; a vivid one earns its place if the drawing improves. Keep null and failed runs in the table.

**Status:** Offline wording and JSON checks only. No Terra outputs have been collected for these arms.
