# How far can information travel, and where does it rejoin?

**Method overview · checkpoint 5 · candidate.** [Bai, Kolter and Koltun, arXiv:1803.01271v2, Fig. 1, p. 4](https://arxiv.org/pdf/1803.01271v2#page=4) · [source inspection](../../../knowledge/inspections.json) · [synthetic redraw](full/figure.pdf) · [code](draw.py) · [working application](../../../research/scene-transfer/causal-path/README.md)

## Paper and reading

The authors define the causal tap at s − di in Eq. 2 and the activated sum in Eq. 3. In (a) a final blue cell sits above aligned gold strips. Broad diagonals become smaller jumps as one traces back down. The longest jump alone would suggest gaps. The shorter jumps explain how those gaps can be filled. In (b) eight named operations occupy the transformed path. A thinner shortcut passes a conditional projection and meets a red addition mark. In (c) the same addition sits over real addresses in a schematic strip. A green arc detours around the local blue fan. Faint neighbors imply repetition without drawing the entire network. The two dotted borders bound explanations. No arrow connects the three views in series.

My reading is that the center repays its small type by separating the reusable operator from a concrete application. Dropping it saves space for numbers but loses where the two stages repeat and which branch is projected. The authors' caption supplies dilation, filter size, color meanings and the projection rule. Keep the post-sum activation and channel-wise dropout in the paper discussion. Preserve panel letters as a key to that caption. Do not bake the paper's running title, figure number, or caption into the artwork.

## What the three first drawings missed

[Problem](blind/problem.md) · [Assignment and evidence](../../runs/2026-12-16-01.md) · [Initial reading](first.md) · [After disclosure](second.md)

| First render | What survived | What to reconsider |
|---|---|---|
| [A](blind/A/figure.pdf) | The strongest single path goes from 0 through 2 and 2 to 10. | Orange changes meaning. Extending the dashed graph before a padded hidden position suggests actual computation there. |
| [B-old](blind/B-old/figure.pdf) | [Column registration](blind/B-old/plan.json) from Channel Sum keeps the last address purple. Boxed zeros clarify the finite boundary. | The eye has to return to the axis for intermediate indices. The [locked region](blind/B-old.focus.png) contains the column and loses part of the left labels. |
| [B](blind/B/figure.pdf) | [Repeated anchor and changing separation](blind/B/plan.json) from the folding study. Numbered nodes make 5 → 6 → 6 → 10 checkable. A U-Net bypass inspired the detour. Concatenation was discarded. | The [locked region](blind/B.focus.png) clips part of 10 and of the padding key. Only local spacing transferred. A and B-old also drew fans. The minus sign looks like a value. The output above the plus risks implying the activation was omitted. |

The frozen crops remain unadjusted. A header and a list of steps were the default in all three first drafts. All spent space explaining the same two objects with two graphs. The newer catalog added a helpful index reading but did not supply the missing operator view. For a single witness use A's path, for padding compare B-old, for many queries use B's labeled sites. For a reproducible architecture the paper's division of labor remains the stronger starting point. These are local judgments. No owner decision or causal library effect follows.

## Reconstruction

![Synthetic causal filters and the separate block](full/figure.png)

[First proof](draft/figure.png) · [Revised vectors](full/figure.svg) · [External caption](choice.md)

The first rendering crowded the last three labels, clamped multiple padded origins onto one site and omitted the faint neighboring block. Revision one separated the labels and clipped long padding legs at the sheet margin without inventing a shared parent. It reinstated the translation at T−1 and strengthened the two module names. Revision two aligned the generic vector's first index to zero. In the paper the vector begins at 1 and the strip at 0. The synthetic suffix explicitly uses T−4 through T. The neighboring fan is secondary. Its loss in print would cost the translation cue. The paper's legend makes the projection exception clearer. C keeps the option in the middle and depicts only equal channels at right. It omits other pale endpoints at left.

Source panel font resources contain Computer Modern and Helvetica Neue. The source point sizes were not measured. The three frozen PDFs use DejaVu Sans with bold and oblique faces. C and the scan proof embed Helvetica Neue, Arial Bold, STIXGeneral and Computer Modern math. Bold Arial substitutes for the source module names. All PDFs are 486 × 140 pt. The 216 dpi PNGs are 1458 × 420. The middle labels at 4.4 pt are small even at two-column width. Keep the full width, compare a separate operator diagram for a narrow page, and check physical print before publication. No font preference was inferred.

## Reuse and limits

When a reader must verify a terminal output, compute its actual predecessors before coloring an entire interval. Start with one end position. Draw the spacing and stop each leg at the first padded layer. Show the two operands at a registered sum. If the reader must reproduce the block, give the generic operator its own view. For a lookup instead, label the required addresses and leave the implementation in text. This distinction enters [view selection](../../../knowledge/views.json), [the placement check](../../../knowledge/feedback.json) and [the renderer](../../../scripts/scene.py).

With three taps at spacings 1, 2 and 4 the nominal width is 15. Index 10 reaches 2, 6 and 10 in the preceding layer, then 0, 2, 4, 6, 8 and 10 plus a padded −2. At the raw input all eleven observations are reachable. The direct raw zero reads are −2 and −1. The two earlier nominal sites are not directly evaluated. A separate block's second stage at 10 reads 8, 9 and 10, which touch inputs 6 through 10. The identity operand is 10 alone. A variable-size skip, concatenation, noncausal padding or empirical memory estimate requires a different design.

Run `python3 learning/cases/causal-path/draw.py --out /tmp/causal-study`. The [input](data.json) is a deterministic structural construction without random draws, model weights or sampled data. The script computes paths and saves editable vector geometry, PDF and PNG. The first draft has its own script and input. To replay a frozen design, copy its folder to a scratch directory and run `python3 draw.py` there. Regenerating in place would replace the historical evidence.
