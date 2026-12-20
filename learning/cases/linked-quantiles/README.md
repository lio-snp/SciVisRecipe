# Opening · Gal and Ghahramani arXiv:1506.02142v6 Fig.1 PDF p.2

[Study record](study.json) · [sanitized problem](problem.md) · [synthetic inputs](data.json) · [source observations](../../runs/2026-12-20-reading.md) · [new application](probe/brief.json)

## Before seeing the reference

A1 already paired the levels. Its central 95 percent differs from the 90 percent in B2.

B2 changed from response alone to a paired native-scale reading via rolling-pair. Prediction-bands informed the translucent layer. The upper square merges with the circle.

## Independent reader and scientific check

C1, A, B, paper. Reader preferred B in both passes for the corresponding lower endpoint and half threshold. The isolated probability view loses the reason for the spread.

At 4.5 f=13.1 and sd=8.54. Logistic center 0.999998. Gaussian probability below zero about 0.0625, while 41 of 560 draws in C1 are negative. Neither quantity measures errors. The original is a sketch.

The original point cloud gives the uncertainty more presence. The synthetic spread grows gradually and shows a left tail as well. Favor C2 for untruncated interval endpoints and avoid interpreting the cloud as paths. See the study record for three choices per arm, the original crop hash, decision before reveal, exposure and reader limits. The daily private directory uses key **x**. All new work is synthetic. The paper and comparison stay outside Git.

## Use in another domain

What if a valve normally opens fully but its lower response collapses under high pressure?

The competing temperature example compares a response to known support. Here the independent variable stays fixed while the dependent quantity changes scale. The same decile must move through the same function.

Missing q10 withholds both panels. At the last pressure, the median drive is 5, but the lower decile is −2. The opening fractions are about 0.993 and 0.119. A median-only plot erases the failure.

linked-quantiles requires an increasing link and supplied marginal quantiles. The new application appears below. [Separate caption](probe/caption.txt) · [before and after](probe/selection.json) · [resolved inputs](probe/resolved.json) · [negative](probe/missing.json).

![Synthetic application](probe/figure.png)

Run from the repository root. Inspect the unranked questions before opening the two examples. The second command records a human or agent choice of comparisons. It does not rank them. The structured brief supplies no example identifier.

~~~sh
p=learning/cases/linked-quantiles/probe
python3 scripts/find.py --query "What if a valve normally opens fully but its lower response collapses under high pressure?" --json
python3 scripts/find.py --query "What if a valve normally opens fully but its lower response collapses under high pressure?" --inspect linked-quantiles --inspect support-distance --json
python3 scripts/find.py --task "$p/brief.json" --json
python3 scripts/transfer.py "$p/brief.json" --out "$(mktemp -d)/proof"
python3 scripts/find.py --task "$p/missing.json" --json
~~~

The authoring functions are in [transfer.py](../../../scripts/transfer.py) with validation in [bindings.py](../../../scripts/bindings.py). Inspect the actual SVG and the separate caption after any input change. This is an exposed exercise, pending independent transfer and author judgment.
