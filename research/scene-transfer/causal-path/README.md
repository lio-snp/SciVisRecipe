# Does the nearest site matter?

[Brief](brief.json) · [Synthetic inputs](data.json) · [Selected proof](applied/figure.pdf) · [SVG](applied/figure.svg) · [Caption](applied/caption.txt) · [Earlier study](../../../learning/cases/causal-path/review.md)

![A scanned strip with holes in the predecessor set](applied/figure.png)

The new application asks whether site 11 influences site 12 in two different calculations. Distances alone are insufficient. A 25-position footprint at the end of a strip with 13 observations can still exclude the immediate neighbor. In (a) every allowed step is even. The only reachable observed positions are 0, 2, 4, 6, 8, 10 and 12. In (c) the two stages with unit spacing include 11 through their filtered branch, while the bypass takes 12 alone. The middle view explains that block. The three filters at left are a separate example. No hardware data or measured influence enters this deterministic exercise.

## Agent choice

I would first ask which physical positions can reach the selected output, which are missing and which part returns unchanged. I need addresses, the boundary convention and the join. A measured amplitude or a mean response cannot supply those paths.

At `b54e800` the unranked directory offered [column correspondence](../../../studies/channel-sum/full/figure.png) and [an encoder crop](../../../learning/cases/crop-join/full/figure.png). Both retain identity, but one subtracts channels pointwise and the other concatenates cropped channels. Neither determines nonlocal parents at a sum. After integration I opened both again and [the layered strip](../../../learning/cases/causal-path/full/figure.png). I selected the last for its dependency trace and its distinct worked example. The subject changed from sequence modeling to a spatial scan. The analogy holds only because the scan has a fixed acquisition order.

- “Which sites can reach the far end of a scan, and where does the unchanged signal return?” and its uppercase equivalent led to the same manual choice.
- “Does the sensor at station 11 matter for the correction at station 12?” needs the two calculations distinguished. The full strip with explicit addresses answers the contrast. A single known yes/no answer alone belongs in prose.
- “Can a spatially averaged response tell me the exact connectivity or memory?” gives insufficient evidence. Keep the mean in its own table and request the filter and boundary definition. No structural proof can establish learned memory.
- The directory is intentionally unranked for every phrasing. These choices are agent judgments. Merely listing the same entry for different strings receives no credit.

The [baseline](before.json) and [new decision](applied/selection.json) have identical general candidates and scores, in order `typed-flow` and `scale-expansion`. Only the former supplies the operation and typed edges. The prior selection contained no specialized view. The new one binds `causal-path@1`. Removing only `boundary_rule` in [the control](missing.json) returns no specialized view and the drawing command stops before writing an output. Wraparound, concatenation and unequal channels are rejected. No keyword scores were added.

In the [first export](draft/figure.png) white input cells looked like left padding. The revision labels all input addresses when there are holes and puts gray crosses only on skipped observations. Follow the 11 at the bottom through both local stages on the right. A gray dotted leg on the left that runs out of space is clipped at the margin. Read exact negative addresses from [the binding](applied/resolved.json). The middle remains small. Both PDF and SVG were inspected at double-column width. [Digests](applied/proof.json) protect the export, without certifying usability.

## Replay

From the checkout root, use the same Python environment as the other scenes. The [page proof](placement.tex) puts both illustrations at 486 PDF points with separate captions. Run the last command separately to see the expected refusal. The general proposals are still available through `find.py`.

```sh
d=research/scene-transfer/causal-path
out=$(mktemp -d)
pdflatex -output-directory="$out" "$d/placement.tex"
q="Which sites can reach the far end of a scan, and where does the unchanged signal return?"
python3 scripts/find.py --query "$q" --json
python3 scripts/find.py --query "$q" --inspect causal-path --inspect crop-join --inspect channel-sum --json
python3 scripts/find.py --task "$d/brief.json" --json
python3 scripts/scene.py --replay "$d/brief.json" "$d/data.json" --out "$out/strip"
python3 scripts/find.py --task "$d/missing.json" --json
python3 scripts/scene.py --replay "$d/missing.json" "$d/data.json" --out "$out/unsupported"
```

This task was used during integration. Exclude it and near copies from independent evaluation.
