# How much spatial detail reaches a join?

[U-Net, Fig. 1, PDF p. 2](https://arxiv.org/pdf/1505.04597v1#page=2) · [Shape ledger and revisions](craft.md) · [Final](full/figure.pdf) · [Renderer](draw.py) · [New network](../../../research/scene-transfer/crop-join/applied/figure.pdf)

## Two questions about one path

Given the [sanitized problem](blind/problem.md), the separate [reader](blind/reader.md) asked to trace localization back to its source. The [designer](blind/choice.md) chose a folded path over a ledger. The [frozen drawing](blind/figure.pdf) compresses each pair of convolutions into a box. That saves room for arithmetic and the final margin. Equal-height boxes, however, make the repeated loss of border pixels invisible.

The original gives that loss physical extent. At the top right the white and blue halves are equally tall. Trace the white one left along a long gray line to the dashed crop. Follow the blue half down a shorter green arrow to the lower resolution. The large blank center lets the reader switch paths without following every operation. Without the white half the skip might mean addition. Keep the operation key in the empty corner and identify the copied part in the external caption. Save exact per-edge trims for a ledger when they are the primary question. The [initial proof](draft/figure.pdf) demonstrates the cost of repeating every count.

## Reader check and scope

A was the revision, B the source and C the freeze. The [first reader](first.md) recognized U-Net. They received no key, case-specific answer or code. The [second reading](second.md) checked the paper caption and both sets of sizes. B best shows spatial contraction and individual operations. C wins for verifying crops. The study is drawn from known dimensions and vector operations, without author artwork. At small sizes a white sliver and rotated numbers need enlargement.

For [land cover](../../../research/scene-transfer/crop-join/brief.json), the four saved extents 440, 216, 104, 48 meet 264, 136, 72, 40. The first trim of 88 pixels per edge differs from the 92-pixel margin around the 260-square output. The revised [caption](../../../research/scene-transfer/crop-join/applied/caption.txt) names scores and the margin. These are calculated tensor shapes. No segmentation quality, held-out result or human approval follows.
