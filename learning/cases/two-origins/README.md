# When the source of a reference location changes, does the same query keep its nearest neighbor?

[Prototypical Networks for Few-shot Learning, Figure 1, PDF p. 2](https://arxiv.org/pdf/1703.05175v2#page=2) · Introduction. Two oblique planes repeat the same query, centers and partition. Incoming evidence differs between them. Small examples converge on a black center on the left. A single curved arrow reaches each center from a descriptor on the right. Dots link the query to all three. Variables stay beside their marks. Manuscript subcaptions identify the regimes. Only the source link and observations are retained. Rights to redistribute its artwork were not established.

## What survived the comparison

A2 keeps class probabilities available for lookup. Its compact numeric array distracts from the evidence substitution. E42 repeats spatially registered sites. B2 keeps the same query and class marks but removes all fifteen supports from the right. E23 helps preserve identity. E43 motivated tracing one class in B3. Losing the others defeated the contrast. The first B2 typeset several math commands as letters. The frozen version fixes the expression without moving any data.

**Reader.** B for a first comparison, A to read probabilities. The reader used the background to infer class 2 in C1, then confirmed that screen length alone would give class 3. The source makes two origins coexist with a partition. A and B omit the decision regions. I retain C1 for its archival role only. C2 restores equal units and is the deployable distance explanation. See the [frozen choices, alternatives, reversal checks and lookup attempts](study.json). A separate model reader made these judgments. Familiarity with the paper is possible.

**Check.** Squared distances in class order are 0.0964, 0.0761 and 0.12169. The oblique projection of these NEW data makes the third look closest. This is not a finding about the original values. The third center is (0.69, 0.23002) for the supports and (0.69, 0.23) for the swapped descriptor. The near agreement is a constructed condition. The slight lead over the other classes should not be read as a large gain. Distances below round the two cases to the same precision.

**Placement.** Preserve the white query and region boundaries. C1 uses embedded mathematical labels only, set in STIX. Its 127 by 98 unit bases and 30 point shear can reverse the nearest screen length. Use C2 to teach distances. C1 only shows the schematic comparison. Each full candidate occupies 376 × 104 PDF points. [External manuscript text](placement.tex) is typeset independently of the drawing. The reproduction is a synthetic exercise. No model was trained.

## A different use

Change the incoming evidence and recompute representatives while fixing the query, metric, coordinates and decision rule. Matched classes, a common coordinate frame, labeled support observations, a specified descriptor map and the same query. An arbitrary projection can change the nearest neighbor. Do not imply that the two inputs were jointly used or silently break ties. If the metrics differ, compare decisions separately and report their calibration before discussing distance.

![Synthetic application](probe/figure.png)

Repeated red and infrared coordinate spaces exchange measured means for calibrated signatures. Nearest class changes from A to B. Withhold without calibration. [Before, after and missing input](probe/selection.json). The earlier neighborhood keeps sites paired but does not check calibration or metric distortion. The application is the reviewed visual precedent. The three author-comparison variants stay outside the default pool.

## Replay

Run from the repository root. The generator writes the numerical inputs in a fresh directory. Inspect the PNGs in `options` and the compiled manuscript at placement. The checksums in the record belong to this machine. Font and library changes may change export bytes.

```sh
p=learning/cases/two-origins
work=$(mktemp -d)
python3 scripts/first_draw.py "$work/art"
cp "$p"/generate.py "$p"/draw.py "$p"/placement.tex "$work/art/"
(cd "$work/art" && python3 generate.py && python3 draw.py && pdflatex -halt-on-error placement.tex)
python3 scripts/find.py --query 'Will a soil sample keep its nearest class when calibrated signatures replace measurements?' --inspect two-origins --inspect site-offsets
python3 scripts/find.py --query 'Will a soil sample keep its nearest class when calibrated signatures replace measurements?' --source-notes --inspect two-origins
python3 scripts/find.py --task "$p/probe/brief.json" --json
python3 scripts/transfer.py "$p/probe/brief.json" --out "$work/selected"
python3 scripts/find.py --task "$p/probe/missing.json" --json
```
