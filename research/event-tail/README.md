# How long does the response depart from the reference after the command ends?

The [brief](brief.json) asks whether two approximations track the same pressure samples while a valve is commanded open and during relaxation. The [CSV](synthetic.csv) contains 23 deliberately constructed samples and two illustrative predictions per sample. The values are hand-authored teaching data. No chamber was measured and no physical solver was fitted. A separate synthetic command schedule specifies onset at 4 s and exclusive stop at 10 s. Keeping this schedule independent prevents a peak or a sudden error from defining the event.

## Replay the unnamed comparison

Run from the repository root with the usual rendering environment. Use a fresh destination.

```sh
p=research/event-tail
out=$(mktemp -d)
python3 scripts/find.py --task "$p/brief.json" --json > "$out/selection.json"
python3 scripts/body.py "$p/brief.json" "$p/synthetic.csv" --preview-all --out "$out/previews"
python3 -m unittest discover -s tests -p test_events.py -v
```

The [before](before.json) and [after](after.json) outputs contain the same task. Before the change the selector deferred because the manual window lacked explicit tracking, event timing and recovery readings. Afterward it proposed two previews. Neither specifies a winning layout. The input names no precedent, mark or recipe. The gate checks the scientific reading and available inputs. The [adapter](../../scripts/events.py) performs the actual sample join.

* [One common frame](previews/event-response.overlay/figure.pdf) places both estimates directly against the reference. At 11 s the reference is 111.1 kPa and the estimates with and without the lag term are 112.3 and 101.9 kPa. At 18 s the corresponding values are 100.7, 98.2 and 100.3 kPa. The smaller absolute error changes sides. Keep the [caption](previews/event-response.overlay/caption.txt) with the plot.
* [Aligned rows](previews/event-response.aligned/figure.pdf) repeat the reference at the same scale to separate nearly coincident estimates. Comparing methods now requires a vertical lookup. The [caption](previews/event-response.aligned/caption.txt) specifies the order.

## Construction and limits

Before drawing, the implementer opened the local [synthetic timing device](../../stylebook/micro/event-alignment.svg) as a [raster](device-review.png). Two separate responses share a zero marker and their peaks occur at different offsets. Here there is one common response, an absolute clock and a nonzero command duration. A separate timing line retains those distances without drawing an event as a pressure value. This step used no external paper images. Any publication comparison is a separate inspection.

The [first exports](first/) preserve the original boundary and color issues in [the inspection note](first/verdict.json). The revision labels both boundaries, separates the event hue from both estimates and keeps thickness as a grayscale cue. The two revised folders contain PNG, PDF, outlined SVG, captions, render settings and file digests. The implementer checked PNGs, color and gray PDF rasters and independent SVG rasters on screen with the inputs known. The 504 pt pages are 183 and 246 pt high respectively, with a minimum text size of 7.5 pt. Coincident samples near baseline still require the CSV for exact values.

Only samples 4 through 9 fall inside the command. Sample 10 begins the post-command period. The display preserves the remaining observations without declaring a time of full recovery. Removing independent timing, breaking a sample match or deleting both predictions at a scheduled time blocks the automatic drawing. Source independence and causal interpretation require separate scrutiny. This practice transfer provides no evidence of general method performance, reader preference or physical print quality.

## Reviewed export

The coordinator separately opened the [TiDE reconstruction](../../learning/cases/event-tail/review.md), its source page, both initial plans and the repeated-observation example from SPCI. The latter preserves the shared reference, but intervals would imply unsupported uncertainty here. See [three probes and the requested alternatives](consulted.json). The questions, uppercase repeat and paraphrase all allowed the same agent choice from an unranked list. This supplies no independent test of retrieval.

The [decision](decision.json) selects the [overlay](full/figure.pdf). It keeps the reversal visible without vertical lookup. The connected lesson `event-tail@1` sets the three line widths and records the independent clock and the late check in [resolved.json](full/resolved.json). The supplied run uses STIXGeneral at 504 × 183 pt.

```sh
p=research/event-tail
q='Which deviations continue after a valve closes?'
python3 scripts/find.py --query "$q"
python3 scripts/find.py --query "$q" --inspect event-response --inspect prediction-bands
python3 scripts/body.py "$p/brief.json" "$p/synthetic.csv" --decision "$p/decision.json" --out "$(mktemp -d)"
```
