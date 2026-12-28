# Does a better sediment fit extend to reserved stations?

![Synthetic concentration errors at held-out and fitting stations across solver iterations](full/figure.png)

The fine mesh gives a temporary increase in held-out error while its fitting error continues to fall. The coarse mesh provides a useful exception. Its held-out error stays at 3.20 mg/L from iteration 64 onward even as the fit improves. Read the [caption](full/caption.txt) with the [PDF](full/figure.pdf) or [outlined SVG](full/figure.svg).

| Solver iteration | Fine, held out | Fine, fitting | Coarse, held out | Coarse, fitting |
|---|---:|---:|---:|---:|
| 16 | 2.50 | 2.16 | 4.30 | 3.80 |
| 64 | 4.50 | 0.96 | 3.20 | 2.62 |
| 1024 | 1.40 | 0.15 | 3.20 | 1.70 |

All values are synthetic concentration RMSE in mg/L. The [76 records](synthetic.csv) are hand-set examples for one channel, two meshes, two station groups and 19 unevenly spaced saved iterations. Stations 1–8 are assigned to fitting and 9–12 to evaluation. There are no field measurements, solver runs or trial uncertainties. Trace crossings fall between saved iterations. Their exact times and a stopping rule cannot be inferred.

## What the source supplied

On 2026-12-28 I opened the full page and figure crop of [Nakkiran et al., Figure 10, PDF p. 8](https://arxiv.org/pdf/1912.02292v1#page=8). In each of three columns a test trace can turn upward while the training trace below it continues down. Each noise condition keeps its color between rows. Only the lower axes carry epoch labels. The horizontal spacing follows a logarithmic scale. Figure 11 lower on the same page poses a different question about sample count. No artwork or values were copied. Reuse rights for the paper artwork were not established.

My initial alternatives grouped observations by station use or by mesh. The [paired operating points](../../learning/cases/operating-points/README.md) keep the same method identity at matched settings, but their short sweeps mark each point. The [windowed diagnosis](../transit-forecast/README.md) aligns two responses, but window statistics would change this question. Here the two responses share the same metric and scale. A single condition key, a solid and dashed stroke and vertical registration let the reader compare mesh order above and follow the corresponding fit below. Without the lower row the continuing improvement is lost. Without the upper row the reader misses both the reversal and the plateau.

## Selection and proof

The [brief](brief.json) names the inference and inputs without prescribing a source or encoding. At revision `26c7ec208bcd2c565c8eb4e4564d17f5a6872cf3` the same task deferred because the ordinary options could not bind both sample roles. [Before, after and missing-input results](retrieval.json) retain the relevant assessments from `find.py --task`. The `paired-error@1` extension of `sampled-pair@1` binds the roles to actual state and sample keys. The [resolved settings](full/resolved.json) record all four native traces, the schedule, shared identities and source. The [selected proof](full/proof.json) pins the files. The selector applies no score bonus.

I inspected the [linear rows](previews/absolute-series.linear/figure.pdf), [mesh rows](previews/absolute-series.by-condition/figure.pdf) and [logarithmic rows](previews/absolute-series.checkpoints/figure.pdf) at 252 × 242 pt. The first pass crowded the long mesh labels and placed no tick at the early local minimum. Two-line axis labels now separate each row from its neighbor. The log ticks use actual checkpoints 1, 5, 16, 64, 256 and 1024. The [decision](decision.json) records the loss on each alternative. Linear spacing gives elapsed iterations more directly, but compresses the early reversal against the left frame. Grouping by mesh exposes the fit gap while separating the two reserved curves.

All three revised PNGs were inspected at 300 dpi, their PDFs at 144 dpi in color and 96 dpi in gray, and their SVGs independently rasterized at 504 px. The 1.15 pt lines retain distinct dash patterns in gray. PDF and SVG resources report ArialMT and the smallest labels are 8 pt. Intersections and tightly spaced early errors still require the CSV for precision. This is an informed local review of a practice example. It supplies no independent reading, physical print check, owner acceptance or efficacy evidence.

Removing `sample_ids` from the inventory led to deferral and a refused preview. The [tests](../../tests/test_paired_error.py) also check mismatched schedules, duplicated or missing observations, sample changes, state reuse, units, exact plotted values and a withheld review. Identifiers cannot certify that samples were actually kept separate upstream.

## Replay

Run from the repository root with the same fonts and rendering environment. A changed export needs fresh review.

```sh
p=research/paired-error
out=$(mktemp -d)
q='Do errors at independent stations keep falling as fitting error declines?'
python3 scripts/find.py --query "$q" --inspect paired-error --inspect rolling-pair --json
python3 scripts/find.py --task "$p/brief.json" --json
python3 scripts/body.py "$p/brief.json" "$p/synthetic.csv" --preview-all --out "$out/previews"
python3 scripts/body.py "$p/brief.json" "$p/synthetic.csv" --decision "$p/decision.json" --out "$out/selected"
python3 -m unittest discover -s tests -p test_paired_error.py -v
python3 -c 'import json,sys; d=json.load(open(sys.argv[1])); d["inputs"].remove("sample_ids"); print(json.dumps(d))' "$p/brief.json" > "$out/negative.json"
python3 scripts/find.py --task "$out/negative.json" --json
if python3 scripts/body.py "$out/negative.json" "$p/synthetic.csv" --preview-all --out "$out/blocked"; then exit 1; fi
mkdir "$out/base"
git archive 26c7ec208bcd2c565c8eb4e4564d17f5a6872cf3 | tar -x -C "$out/base"
python3 "$out/base/scripts/find.py" --task "$p/brief.json" --json
```
