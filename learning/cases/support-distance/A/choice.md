# Selection

I chose **three**. The upper plots keep the predictions and the observations in response coordinates. In those plots the narrow bands nearly disappear under their own mean lines. Reading the aligned lower plots makes it possible to compare all four widths at the same input, including the difference between the two single-model profiles on the right.

## External caption for the selected illustration

**Predictive spread beyond the observed inputs.** The upper plots repeat 20 observations (orange) from the synthetic example $y=x^3+\varepsilon$, with independent Gaussian noise of standard deviation 3. The dashed curve is $x^3$. Blue lines and shading show the supplied predictive means $\mu$ and ranges $\mu\pm3\sigma$. Below, each range’s half-width $3\sigma$ is shown on a common logarithmic scale. All four means lie above the cubic at $x=-6$ and below it at $x=6$. The NLL-1 band opens more on the right, while NLL-AT-5 widens sharply at both ends. The profiles are illustrative. No model was trained, and these curves establish neither coverage nor a performance ranking.

## First reads and trade-offs

- **One — response curves.** The repeated observations and cubic make the sharp flare in the fourth plot immediately visible. This layout gives the most space to the response curves. In MSE-5 the width over much of the domain is smaller than the line stroke, so its changes are hard to see.
- **Two — common example and deviations.** Read the observations and cubic on the left, then compare each mean’s signed departure from the horizontal truth line. The dotted guides mark the smallest and largest observed inputs. This makes the left-tail bias explicit. The reader has to reconstruct the response scale, and the first pair of guides comes close to the interval key.
- **Three — response and half-width.** The eye can move down from a cluster of observations to the corresponding spread profile. The cost is less vertical space for mean differences and a switch from linear response to logarithmic half-width. Read the lower traces by height against the tick marks. Their filled areas carry no probabilistic meaning. Some nearby observations overlap at this size. Their positions have been retained without jitter.

## Provenance and preflight

The data and all four profiles come directly from `data.json`. The configuration names are identifiers for constructed profiles. I recognize the noisy cubic and these loss and ensemble names as reminiscent of the Deep Ensembles example. I did not consult any external figure, target, or publication to verify the association or its layout.

Run `python3 draw.py` with NumPy and Matplotlib. The script writes the three PDF/PNG pairs under `options/` and copies the selected pair byte for byte to `figure.pdf` and `figure.png`. It uses STIX General with STIX math so the labels, numerals and formulas share a type family. I inspected all three PNGs, spaced the axes and improved the lower ticks, then corrected a key overlapping the first curve. Earlier outputs are under `drafts/initial/` and `drafts/spacing/`.

Each final option has a one-page PDF with a direct 374 × 70 pt MediaBox and a 1496 × 280 px PNG at 288 dpi. The PDF resources include embedded STIX General regular, bold and italic TrueType subsets with Unicode maps. I checked the minus, Greek characters, superscript and configuration names in the rendered material, and inspected a 144 dpi raster of the chosen PDF. These are visual and file checks. There was no print proof or independent reader test.
