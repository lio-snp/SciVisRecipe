# Did local normalization erase detector differences?

The same periodic shape arrives at increasing gain and offset. A common sampling clock alone could support a phase comparison. Here the question is which distinctions survive a transform. I opened the folded time series, then compared the three excerpts from a parent signal. The fold reorganizes one index under alternative periods. It cannot show which weights become indistinguishable. Keep the complete scan at left and read each treatment down a column on one scale.

The synthetic optical readout contains 192 samples. For each excerpt a dot product and periodic term define logits. A softmax across keys makes a comparable distribution per query. The maximum cross-window difference at the same cell is 0.03244 before standardization, zero after it and 0.08029 after reintroducing local statistics. The [render](applied/figure.pdf) shows the repeated middle pattern. Small changes in the first column remain hard to see. Use a specific row or table for equality, especially in a narrow setting.

This adapter accepts three disjoint, nonconstant 24-sample windows and three sets of row-normalized arrays in the stated order. It checks support, shape and mass. The caller still needs to verify the treatment provenance and the claim. A flat or rescaled colormap per array could fabricate the comparison.

## Replay

[Questions and requested examples](consulted.json) include an uppercase repeat and a paraphrase. The agent could choose the same relationship from all three unranked lists. This was an exposed application. The [unchanged input](brief.json) produced [no eligible specialized view](before.json) at `eb2d00b`. Compare [the current choice](applied/selection.json). Candidate scores and order stayed fixed. Removing `normalization_statistics` prevents the specialized drawing while retaining the broader composition.

Run from the project root. Use [the deterministic generator](../optics_surface.py) in a scratch folder to reproduce the checked-in data.

```sh
p=research/scene-transfer/window-collapse
q='Which differences disappear when offsets are removed from the sensor segments?'
python3 scripts/find.py --query "$q"
python3 scripts/find.py --query "$q" --inspect window-collapse --inspect cycle-fold
python3 scripts/find.py --task "$p/brief.json" --json
python3 scripts/scene.py --replay "$p/brief.json" "$p/data.json" --out "$(mktemp -d)"
```

Read the [external caption](applied/caption.txt) together with the figure. The [case review](../../../learning/cases/window-collapse/review.md) distinguishes reconstruction from this new exercise. No reader benefit has been established.
