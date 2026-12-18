# Which surface gets corrected at the edge of a scan?

A fitted component leaves the measured part of a profile. An extrapolation accumulates on a different grid. I opened the causal footprint because it also carries an unchanged input into an arithmetic join. That diagram answers which earlier sites can contribute. It leaves no place for the other head on the future grid. Follow the two enlargements instead. Solid arrows reach a subtraction or an addition. The colored fans only associate an output with its stage.

In the [render](applied/figure.pdf) the first contribution now changes direction at five sampled anchors. The pooling widths are 16, 3 and 1. The knot counts are 5, 25 and 192. Only the first 288 sites enter the model. The first summed contribution at site 288 is approximately −1.3182. The supplied full strip provides context and is never used to fit a parameter. The [numeric record](applied/resolved.json) includes the sum. A reader who must verify the sum by eye would benefit from an extra trace as in the unaided worked example.

The design assumes three stages of three blocks, the same grids and a fixed normalized scale. The adapter checks shape and ordering. It cannot verify how the supplied forecasts were fitted. No observed backcast decomposition or reconstruction accuracy is implied.

## Replay

[Questions and requested examples](consulted.json) include an uppercase repeat and a paraphrase. The agent could choose the same relationship from all three unranked lists. This was an exposed application. The [unchanged input](brief.json) produced [no eligible specialized view](before.json) at `eb2d00b`. Compare [the current choice](applied/selection.json). Candidate scores and order stayed fixed. Removing `residual_route` prevents the specialized drawing while retaining the broader composition.

Run from the project root. Use [the deterministic generator](../optics_surface.py) in a scratch folder to reproduce the checked-in data.

```sh
p=research/scene-transfer/nested-forecast
q='Where does the remaining fit travel while the profile grows beyond the sampled edge?'
python3 scripts/find.py --query "$q"
python3 scripts/find.py --query "$q" --inspect nested-forecast --inspect causal-path
python3 scripts/find.py --task "$p/brief.json" --json
python3 scripts/scene.py --replay "$p/brief.json" "$p/data.json" --out "$(mktemp -d)"
```

Read the [external caption](applied/caption.txt) together with the figure. The [case review](../../../learning/cases/nested-forecast/review.md) distinguishes reconstruction from this new exercise. No reader benefit has been established.
