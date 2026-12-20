# Method · Kingma and Welling arXiv:1312.6114v11 Fig.1 PDF p.2

[Study record](study.json) · [sanitized problem](problem.md) · [synthetic inputs](data.json) · [source observations](../../runs/2026-12-20-reading.md) · [new application](probe/brief.json)

## Before seeing the reference

A1 separates directions by row. Formula placement made it the reader preference despite duplicated nodes.

B3 rotated the two readings and made global dependencies explicit. The book supplied checks on registration and scope but no released historical image. Repeating the pair still costs space.

## Independent reader and scientific check

B, C1, paper, A. Reader familiar with variational models favored A twice. With prose the original and C1 better convey one pair. The B crop includes nearly everything.

For item two, theta enters the prior on z2 and conditional on x2 given z2. The estimator uses phi and x2 to describe z2. No exact recovery or feedback. Later fixed priors require deleting an edge.

The compact source wins for the paper with caption. The reconstruction has slightly narrower node glyphs. For standalone instruction retain A. See the study record for three choices per arm, the original crop hash, decision before reveal, exposure and reader limits. The daily private directory uses key **y**. All new work is synthetic. The paper and comparison stay outside Git.

## Use in another domain

Does estimating moisture from a reading recover the exact original soil state?

The receiver precedent needs an unchanged pilot. It previously triggered a request for gain and offset. Here no invertible channel is supplied. Follow both dependencies of theta, then read the dashed observation dependency with phi.

Missing prior parameters block the diagram. Twelve pairs share parameters. A fixed prior or coupled sites require different edges. The first local proof lost the Greek theta to an escaped tab. The corrected glyph was inspected before release.

shared-latent keeps approximate inference distinct from invertible coupling. The new application appears below. [Separate caption](probe/caption.txt) · [before and after](probe/selection.json) · [resolved inputs](probe/resolved.json) · [negative](probe/missing.json).

![Synthetic application](probe/figure.png)

Run from the repository root. Inspect the unranked questions before opening the two examples. The second command records a human or agent choice of comparisons. It does not rank them. The structured brief supplies no example identifier.

~~~sh
p=learning/cases/shared-latent/probe
python3 scripts/find.py --query "Does estimating moisture from a reading recover the exact original soil state?" --json
python3 scripts/find.py --query "Does estimating moisture from a reading recover the exact original soil state?" --inspect shared-latent --inspect reverse-coupling --json
python3 scripts/find.py --task "$p/brief.json" --json
python3 scripts/transfer.py "$p/brief.json" --out "$(mktemp -d)/proof"
python3 scripts/find.py --task "$p/missing.json" --json
~~~

The authoring functions are in [transfer.py](../../../scripts/transfer.py) with validation in [bindings.py](../../../scripts/bindings.py). Inspect the actual SVG and the separate caption after any input change. This is an exposed exercise, pending independent transfer and author judgment.
