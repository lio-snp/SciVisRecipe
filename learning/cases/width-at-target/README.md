# How much narrower, compared with whom?

13 December 2026 · Main results · One-step time series prediction · Candidate adaptation `width-at-target-v1` of [metric-profile](../../../docs/body.md). [Source reading](../../runs/2026-12-13-01.md) · [Blind design](blind/proposal.md) · [Independent readings](first-read.md) · [Exact input](blind/measurements.csv)

**After the source comparison.** See the [Fig. 4 and Fig. 5 reconstructions](spci/README.md) for tracking and local reliability. Keep the table for exact comparisons. The frozen alternatives below address a separate question about the choice of comparator.

## A choice for the results paragraph

On Solar the same SPCI mean width, 47.61, gives two very different reductions. EnbPI is the narrowest other method at 48.95 and averages 88% coverage. AdaptiveCI at 56.34 is the narrowest alternative whose printed mean reaches 90%. Its coverage is 96%, five percentage points above SPCI. A paragraph on sensitivity to the comparator needs **both** rows. Keep the original table if that sentence already explains enough.

![Coverage and reduction in width for the closest competitor before and after screening](final/figure.png)

**Focused caption.** Each row compares SPCI with the method named on the left. The right scale gives the reduction in mean width relative to that row's comparator. The gray 2.7% is descriptive because EnbPI falls below the 90% mean target on Solar. The bracket repeats the same Solar observations. Percentages use rounded means from three independent trials. [PDF](final/figure.pdf) · [SVG](final/figure.svg) · [Four contrasts](final/effects.csv)

If the paragraph asks how all six methods trade coverage for width, use the overview instead. It preserves the far wider variability of TFT on Wind. The other figure would hide it.

![Three series with directly labeled method means, trial spread and a common 90 percent line](overview/figure.png)

**Overview caption.** Top percentages compare SPCI against EnbPI throughout. Width units and horizontal scales are specific to each series. Compare horizontal positions within panels. Dashed lines mark the common nominal target. Whiskers show one SD across three trials where available, some smaller than a marker. The asterisk indicates an unreadable width SD for Electric DeepAR in the published table. [PDF](overview/figure.pdf) · [SVG](overview/figure.svg)

## What was available and when

1. A coordinator extracted numerical facts from [Xu and Xie, ICML 2023, Table 3, p. 9](https://proceedings.mlr.press/v202/xu23r/xu23r.pdf#page=9). The earlier [coverage-spread](../../../research/coverage-spread/README.md) study uses coverage from this table. It does not supply the width contrasts. This source was already exposed to the project.
2. A separate designer with no inherited conversation received the [brief](blind/brief.md) and alphabetical CSV. No source page, author, title, caption, aesthetics, code, project results, previous designs or feedback were supplied. The designer reported no outside search. Method names were retained, so recognition from training remains possible. Only this design step was blind. The coordinator prepared the evidence and was aware of the source.
3. Both drafts, rationale, code and data were [hashed](blind/SHA256SUMS) before the design comparison with the publication. The coordinator then inspected the figure sequence and the table in its original page context. No publisher artwork is distributed. A coordinator adaptation followed, then two fresh reader contexts each received a separate randomized set. Each first reading was saved before any numerical validation.
4. The authors report trial summaries for a nominal level. The printed Electric DeepAR width SD reads `2.56e0-3`. That cell stays unavailable. All 18 pairs of means are retained. The reported averages and SDs do not identify error bars on a paired gain. No raw trajectories, individual predictions, matching between trials or acceptance test were supplied for this comparison.

## What survived disclosure

| Version | What the reader gains | What is at risk |
| --- | --- | --- |
| [Published Fig. 4, p. 8](https://proceedings.mlr.press/v202/xu23r/xu23r.pdf#page=8) and Table 3 | The aligned time panels show changes in coverage alongside width. The table supports exact lookup for more methods. Retain both for these distinct duties. | A local excursion and a marginal result have different denominators. Series change order between page 8 and page 9. |
| [Blind A](blind/a.pdf), 482 × 227 pt | Two measured quantities on the axes. Direct names, consistent comparator and a common target. The designer and first reader favored it for the broad comparison. | Width scales vary. Wind labels compete. The alternative comparator requires prose. |
| [Blind B](blind/b.pdf), 482 × 355 pt | Exact widths and all 15 derived contrasts with coverage on the same row. | A longer bar can look like a better result for the named competitor. No width SD on the mark. The height competes with the original lookup. |
| [Exposed trial](trial/figure.png), 482 × 150 pt | Condense B to the closest rival and any changed comparator. Place coverage before reduction. Keep the paired columns from the paper. | The open effect circle can read as a miss by SPCI. Two 91% labels cross the target rule. |
| Focus revision, 482 × 163 pt | The hollow square belongs only to the below-target comparator. White behind the numbers interrupts the rule. A local sentence explains the extra row. | The gray mark still needs a caption. Other methods, absolute widths and SDs stay in Table 3. |
| Overview revision, 482 × 222 pt | Revisit A with consistent series order, local labels and an explicit missing-data key. Color marks the shortfall only on Solar. | The second reader needed the footer to identify the denominator. Dense Wind labels remain. |

The table is preferable for exact retrieval. The trial and revised pair explore optional interpretations. Do not infer a temporal path from these 18 points or put both new figures in the paper by default. The [two independent readings](first-read.md) disagree on emphasis across different sets of alternatives. Neither provides a human test or owner approval.

## Conditional design rule

When a main result compares interval widths at one target and the reader must interpret a changing competitor, align each effect with the **same named comparator's** achieved coverage. Compute the unrestricted and screened comparisons from the full pool. Retain the unrestricted result even when it looks worse. Check the focal method too. If none reaches a specified threshold, report the shortfall and leave the screened contrast absent. If a study defines eligibility by a lower bound, use that bound. A descriptive screen on rounded means cannot establish qualification.

For this example the screen is our sensitivity exercise. Divide the difference in mean widths by the comparator mean, multiply by 100 and round once to a tenth, half up. Wind gives 58.5% and Electric 31.3% against EnbPI. Solar gives 2.7% against EnbPI and 15.5% against AdaptiveCI. These are neither matched-coverage estimates nor tests of significance. At several measured targets an ordered profile may be preferable. For three rows at one target, a table can carry the whole comparison. For local drift, revisit [the trajectory examples](../../runs/2026-12-13-adaptive.md).

## From observation to a usable check

- **L3 and L4.** Align a comparator's status with its estimate. Preserve the row key across the two quantities. Match series by name. Keep the trial's mistaken status placement as a negative example.
- **Portfolio.** Use one overview, a short focused alternative, or a single sentence with the existing lookup according to what the paragraph needs. Preserve the original local-time evidence.
- **Retrieval.** [Feedback](../../../knowledge/feedback.json) record `width-comparator-switch` is conditional guidance on `aligned-dots` and `lookup` for lower-is-better absolute “Mean interval width” at a fixed main result. Exact field matching limits recall, including differently named metrics. Its score adjustment is zero. [Paper roles](../../../docs/paper-roles.md) gives a human-readable route.
- **Use check.** A [new synthetic yield brief](probe.json) at 95% names no recipe. Before and after writing feedback, the CLI proposed aligned dots and lookup in that order, with no automatic selection. Their previously empty review checks now prompt a coverage comparison. A mean absolute error control receives no such check. The test only establishes retrieval and scope.

For that new brief, keep this short lookup. Local is 5.9% wider than Pooled and 10% narrower than Regional. An isolated 10% headline hides the comparison unfavorable to Local. No plot is needed for these three inputs. This is an editorial application by the coordinator, with no learned ranking or held-out transfer claim.

| Method | Mean width (t/ha) | Observed coverage |
| --- | ---: | ---: |
| Pooled | 1.70 | 92% |
| Local | 1.80 | 96% |
| Regional | 2.00 | 95% |

## Reproduce from the repository root

```sh
d=learning/cases/width-at-target
out=$(mktemp -d)
export MPLBACKEND=Agg SOURCE_DATE_EPOCH=0
(cd "$d/blind" && shasum -a 256 -c SHA256SUMS)
mkdir "$out/blind"
cp "$d/blind/draw.py" "$d/blind/measurements.csv" "$out/blind/"
python3 "$out/blind/draw.py"
python3 "$d/draw.py" --trial --out "$out/trial"
python3 "$d/draw.py" --out "$out/final"
python3 "$d/overview.py" --out "$out/overview"
python3 scripts/find.py --task "$d/probe.json" --json
```

The two editable sources [draw.py](draw.py) and [overview.py](overview.py) bind offsets, comparison assertions and positive-effect scales to this dataset. Use the reading rule independently of these coordinates. Adapt the scale for losses or ties before plotting other data. [Blind code](blind/draw.py) uses DejaVu Sans regular and bold, with live SVG text. These were the designer's own choices. The revised pair uses the existing publication resolver with a 482 pt override, evergreen palette, light marks and local Helvetica Neue. Green identifies SPCI, slate identifies rivals, orange outlines the subtarget rival. No mathematical font was exercised. Regular 7.5–10 pt type sets the two hierarchies without heavy boxes. PDF faces and SVG outlines resolve to HelveticaNeue in the [focus](final/resolved.json) and [overview](overview/resolved.json) logs. Substitute fonts require a fresh layout check.

Local review used Python 3.11.5 and Matplotlib 3.9.2, direct PNG, PDF and SVG proofs and reduced grayscale versions of the revised pair. The repository keeps a PNG and a replay option for the intermediate trial. The frozen SVGs preserve Matplotlib’s path whitespace to retain the pre-disclosure hashes. No physical print or paper integration was tested. The learning case stays outside the accepted library.
