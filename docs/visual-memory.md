# Visual Memory Atlas

[Back to SciVisRecipe](../README.md) · [Publication references](atlas.md) · [Learning journal](../learning/README.md)

Three ways to make a comparison visible. Each drawing links to the question, source material and editable work.

## Motivation

**Why can the same eight-pixel step have two very different costs?**

![A coffee rim, the selected patch and the corresponding cost surface.](../scenes/rim/relief/figure.png)

Look at the white rim first. One move follows the rim, the other crosses it. The two endpoints on the surface show how much the patch changed. The height is a computed mean absolute RGB difference for this photograph. It says nothing about other photographs.

[Start with the photograph](../scenes/rim/review.md) · [Inspect the projection](../scenes/rim/relief.md) · [Edit the layout](../scenes/rim/relief_view.py) · [Sample and rights](../scenes/rim/reference.md)

## Architecture

**Can the output at 12 miss the input at 11?**

![Paths through a dilated filter skip odd sites. A local residual block includes adjacent sites.](../research/scene-transfer/causal-path/applied/figure.png)

Trace the blue paths back from the output. The three dilated filters reach only even input sites. A unit-spacing block can reach the missing neighbor. These paths describe possible dependence. Measuring how strongly an observation influences an output would require different evidence.

[Read the decision](../research/scene-transfer/causal-path/README.md) · [Synthetic inputs](../research/scene-transfer/causal-path/data.json) · [Edit the SVG](../research/scene-transfer/causal-path/applied/figure.svg)

## Results

**Which reported means reach 90% coverage?**

![Coverage means and standard deviations for Wind, Electric and Solar, with the same 90 percent reference.](../research/coverage-spread/full/figure.png)

Find the dashed line before comparing methods. Each dot is a reported mean. The bars show one standard deviation over three trials. They cannot establish a paired difference. The values come from [Xu and Xie, ICML 2023, Table 3](https://proceedings.mlr.press/v202/xu23r/xu23r.pdf#page=9).

[Trace the data](../research/coverage-spread/README.md) · [Inspect the recipe](../research/coverage-spread/recipe.json) · [Edit the SVG](../research/coverage-spread/full/figure.svg)

## Replay an archived study

The public history preserves the original file trees with standardized commit attribution. Historical study receipts retain their original revision labels so their checksums remain valid. The [revision map](../learning/revisions.json) translates study-era IDs to the corresponding public commits. The rehearsal tool accepts these archived IDs directly. For raw Git commands, use the public value on the right of the map.

From a full clone, resolve the original study baseline and inspect the recorded files.

```sh
rev=$(python3 -c 'from scripts.history_packet import commit; print(commit("6d367fb"))')
git show --stat --oneline "$rev"
```

Keep private prompts, manuscripts and source screenshots outside the repository. Follow the [three-stage protocol](../learning/three-stages.md) for new work.
