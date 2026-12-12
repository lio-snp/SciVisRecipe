# Every patch has a neighbor. Can we reach every patch?

[![A 140 m spatial network and the last two changes in connectivity](figure.png)](figure.pdf)

**At 140 m the last isolated patch finds a neighbor. The two groups remain separate until 240 m.** This is an exact counterexample on constructed coordinates. A geometric edge only allows a step under the model.

## Decide whether the paper needs a figure

Read the [short note and table](note.md) and [planner output](decisions.md). The agent stated the missing relationship and supplied the evidence inventory. The selector retained Table 1 for distance lookup, proposed an Analysis figure for the bridge and withheld the claim about actual crossings. There are no tracking data.

## Compare two readings of the same evidence

[![The same sites at 140 and 240 metres](comparisons/maps.png)](comparisons/maps.png)

**Spatial comparison.** The two maps hold patch positions and scale fixed. The gap between L and M closes as the disks grow. This version shows how much denser the internal links become. It does not locate the first range at which the groups connect without further calculation.

**Spatial network plus event plot.** The selected figure above pairs the 140 m network with the exact step functions. The reader can locate the missing link and verify the half-open interval. A new edge can leave both plotted counts unchanged. The chart deliberately omits earlier changes in the counts.

| Component | Specific use | Source inspected |
| --- | --- | --- |
| states | Compare identical sites across ranges and plot their ordered count changes. | [Bi-Bridge Fig. 2](https://openaccess.thecvf.com/content/CVPR2026/papers/Hua_Bi-Bridge_Bidirectional_Diffusion_Bridges_for_Low-Light_Image_Enhancement_CVPR_2026_paper.pdf#page=3) |
| mapping | Carry A–B and L–M from the map to their corresponding events. | [NESTOR Fig. 1](https://arxiv.org/pdf/2610.31818#page=2) |
| term | Bind the inclusive edge rule to the endpoint marks. | [Bi-Bridge Fig. 2](https://openaccess.thecvf.com/content/CVPR2026/papers/Hua_Bi-Bridge_Bidirectional_Diffusion_Bridges_for_Low-Light_Image_Enhancement_CVPR_2026_paper.pdf#page=3) |

## Inspect the revision

[![First proof with a full count axis](comparisons/first.png)](comparisons/first.png)

The first proof above squeezed the decisive 2-to-1 transition into a small fraction of the count axis. Compare the [final PDF](figure.pdf) and [review with feedback replay](review.md). The [recipe](recipe.json) includes the caption and placement. [Drawing source](draw.py) · [Comparison source](compare.py) · [SVG](figure.svg) · [Resolved settings](resolved.json).

## Reproduce from the repository root

```sh
case_dir=examples/habitat-links
out=$(mktemp -d)
python3 "$case_dir/draw.py"
python3 scripts/portfolio.py "$case_dir/paper.json"
python3 scripts/find.py --task "$case_dir/brief.json"
python3 scripts/references.py user-ref-04
python3 scripts/references.py user-ref-05
python3 scripts/render.py habitat-links --style legacy --out "$out"
python3 "$case_dir/compare.py" --out "$out/comparisons"
python3 scripts/lineage.py habitat-links@2
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
```

Follow the [screen proof procedure](../../docs/review.md) on the rebuilt bundle. The comparison PNGs are retained for critique. Only the final composition has a reviewed three-format release in this example.
