# Independent reader recommendation

**Exposure.** I read only the supplied problem and synthetic CSV for this exercise. I saw no candidate display, source paper or reference design. This is a reading proposal, with no rendering or legibility test.

## What the evidence supports

I checked nine runs, each with 401 distinct radii from 0 to 4 in steps of 0.01. Each run's counts are nonincreasing. Every percentage uses all 500 cases. For each family and radius, take the largest count over eligible **runs** before dividing by 500. Repeat within each scale, then restrict to the designated configuration. B has one configuration per scale throughout. Pooling successes across runs would answer a different question.

**Suggested results paragraph.** On the synthetic grid, A's best tested percentage exceeded B's through radius 3.82. Both were zero from 3.83 onward. The lead persisted at each matched scale while certificates remained, but depended on the freedom to choose a configuration near zero. At scale 0.50 and radius 0.25, A went from 272/500 (54.4%) with selection to 239/500 (47.8%) when fixed, against B's 249/500 (49.8%). A's best scale rose from 0.25 to 0.50 at radius 0.96 and to 1.00 at 1.92. B switched earlier, with ties near the first transition.

## How I would spend the space

Include one figure. The table handles exact percentages at selected radii. It cannot show how narrow the reversals are or how long the fixed configuration matches the best one. Keep individual run values in the supplement.

- **Left, about 165 pt.** Start with the two families' pointwise best certified percentages against Euclidean radius, on a 0–70% axis. Directly label A and B. Mark A's two scale changes on the curve. Explain B's earlier switches in prose. At radius 0.75 the two best runs already use different scales, so comparing only matched runs would miss this distinction.
- **Right, remaining width.** Stack three short rows labeled by scale. In each, plot A's best and designated percentages **minus B at that same scale** in percentage points. Align all rows to radius 0–4 and the same vertical range, about −6 to +18. A clear zero line shows who leads. Use a solid line for the best and a thinner dashed trace for the designated run, with light fill only between them. The gap is the cost of commitment. Preserve the observed zero tails, including when both curves coincide. Use a shared key and bottom ticks. Check whether the earliest negative stretches and coincident traces survive reduction to 390 × 146 pt.
- **Caption and detail.** Define the denominator, grid, selection sets, line overlap, and synthetic status. State that each choice applies to all cases at one radius and that the envelope can change runs. Put exact switching and tie ranges with the detailed runs. Avoid smoothing across the drops.

## Checks and limits

With scale still selectable, fixed A trails B from 0 through 0.10, then leads through 3.82. At matched scales 0.25, 0.50 and 1.00, fixed A trails through 0.10, 0.38 and 0.11 respectively. At 1.00 there are also ties at 0.29–0.30. The first all-zero radii by scale are 0.96, 1.92 and 3.83. B's first switch includes ties at 0.62 and 0.68–0.69, and scale 1.00 leads from 1.74 through 3.82.

Fixing A cannot improve on its own maximum. It can equal it, as at scale 0.25 and radius 0.50, where fixed scores 266 and the alternative 264. Selection compares six eligible A runs with three B runs. These constructed counts describe the available choices on this grid only. They do not isolate a family effect, establish behavior between observations or show what a single advance choice would achieve across all radii.
