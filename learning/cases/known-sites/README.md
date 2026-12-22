# Can the estimate recover a supplied observation?

[Kim et al., Fig. 1, p. 2](https://arxiv.org/pdf/1901.05761v2#page=2) · [Study](study.json) · [Application](probe/figure.pdf) · [External caption](probe/caption.txt)

**Observation.** Follow a cross that lies far below the first mean. Find it again at the same address in the second plot. The supplied upper face is repeated as a bounded region in both outputs. The authors describe accuracy at the contexts. Their experiment uses trained models. An attractive lower face alone cannot establish recovery of the supplied pixels.

**Correction.** A1 put the known pixels between predictions and held the dots steady. B2 moved the curves into matched rows as in the historical SPCI illustration. This almost doubled horizontal space but halved the vertical extent of the discrepancy. Open circles made our reader question whether the samples had changed. More seriously, the locked E16 source crop near 670 shows no escapes. The full figure shows misses around 700–708 including one missed by both systems. Preserve only the registration claim. C1 recovered the repeated red boundary, labels and keys. C2 kept that boundary, enlarged the plotting symbols and returned the input to the center. C3 extended local residuals but separated the axes. Our reader favored the original without a caption, C2 with one and A over B for motivation. The sampled crop failure is a counterexample to accepting a source on the strength of a verbal match.

**Construction.** The [blind input](data.json) contains a regular 161-site grid from −2.4 to 2.4, broader than the caption's stated target interval. Two analytic bumps and a sinusoid give P. Add fixed deviations at 25 inputs. Interpolate those observations and perturb by a small sine for Q. Spreads increase with distance to known inputs. Four observations escape P and none escape Q. At x = −1.32 the absolute differences are 1.8900 and 0.0101. The base64 PNGs are synthetic geometric portraits with Gaussian blur. Q copies the given upper 32 rows. P blurs them. No hidden reference, empirical calibration or photo-level realism is implied.

## A different question

An intermittent thermometer registered a short excursion. Do both continuous reconstructions retain it? [The brief](probe/brief.json) supplies 13 readings. At minute 18 the upper curve misses the peak. Hold the crosses fixed and leave unmeasured times unscored. The missing record shortens the index list without shortening the observations. A separate regression test changes just one model's support. Both must abstain. Future-only predictions require a different comparison.

```sh
p=learning/cases/known-sites/probe
python3 scripts/find.py --query 'Does a smoother preserve a peak in the readings it received?' --inspect known-sites --inspect shared-origin
python3 scripts/find.py --task "$p/brief.json" --json
python3 scripts/transfer.py "$p/brief.json" --out /tmp/recovered-temperature
python3 scripts/find.py --task "$p/missing.json" --json
```

The [receipt](probe/selection.json) records unchanged candidate scores. This single-column application borrows repeated support only. Transferring image-region registration still needs inspection.

The smaller error is not uniform. P is closer at −2.01, −0.12 and 1.56. Open markers encode band escape, a different comparison from absolute mean error.
