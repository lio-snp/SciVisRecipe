# Cubic regression under four illustrative configurations

## External caption

**Predictive spread beyond the sampled inputs.** From left to right, MSE-5, NLL-1, NLL-AT-1 and NLL-AT-5 share 20 black training points drawn from $y=x^3+\epsilon$ with independent $\epsilon\sim\mathcal{N}(0,3^2)$. Both axes are dimensionless. Above, the dashed orange cubic gives the noiseless response, the solid blue curve the predictive mean $\mu$, and the ribbon the interval $\mu\pm3\sigma$. Below, the half-width $3\sigma$ shares the same input axis. Vertical guides mark the smallest and largest observed inputs. All four means follow the cubic near the data and pull away at the left edge. The last ribbon widens enough to include the cubic there despite the displaced mean. All observations and profiles are synthetic. No model was trained, and the illustration establishes neither coverage probabilities nor an empirical ranking.

## Reading the figure

At $x=-6$ the true response is $-216$. In the third column the mean is $-130$ and the interval runs from $-145$ to $-115$. Follow that same input straight down to a half-width of 15. In the fourth column the mean is $-153$ and the interval spans $[-309,3]$. The lower trace ends at 156 on the left, half the distance between those endpoints. At the opposite edge the last half-width is about 172. The vertical comparison changes the quantity from response to half-width, keeps response units and starts the latter scale at zero. All four columns use the same scales within each row.

The cropped comparison preserves the separation of the means from the cubic and the difference between the left fans. Covering that region leaves the right fan visible but removes the matched left-end comparison. These are visual checks on the illustration. They do not measure reader comprehension.

## Source check and limits

I checked the supplied full E14 image and its source crop against the Wind axis. **Correction to the locked plan** — the orange EnbPI trace is still above the dashed 0.90 level near index 690. It crosses around 705. At 720 the trace is near 0.83, while orange rolling width in the neighboring plot is nearly level around 6.4. These are visual estimates from the image. Retaining the same method and index between two scales prompted the aligned lower row here. A column fixes configuration identity and a vertical move fixes input. This transfers the reading operation only. The present figure contains no rolling statistic, target coverage line or historical data.

E13 showed foreground dots against a translucent interval with a fine edge. It informed the visible outlines and frames. Repeated observations, a common scale, blue ribbons, a dashed cubic and four columns were already in the unaided design. I omitted historical score headings and left the configuration order in the caption. E09's separate context view would require a coordinate change in the deviation alternative. E12's colored point symbols would compete with the actual observations. Neither was used in the selected figure. The historical images were supplied for inspection. No reuse license was established and no source imagery appears in the output.

## Costs and preflight

The second row reduces the height available to the response. The smallest central intervals approach the width of a line, nearby observations can overlap, and the caption must travel with the figure. The lower traces allow a direct comparison of spread on steep sections of the cubic without a change of response coordinates.

Run `python3 draw.py` beside `data.json` with NumPy, Matplotlib and Arial available. The selected output is `options/two`. I inspected the raster drafts, moved the input label clear of the tick sequence and inspected the revised renders. The PDF MediaBox is 374 × 70 pt. The PNG is 1496 × 280 pixels at 288 dpi. PDF inspection with pypdf confirmed embedded TrueType subsets of ArialMT for compact tick labels and STIX General regular and italic for mathematical notation, with Unicode maps. The extracted text contains the minus signs and $3\sigma$, and I checked their appearance in the raster. The delivered PNG and PDF are byte-identical to the selected files. No physical print or independent reader test was performed.

## Prior recognition

Before seeing any supplied examples, the cubic with Gaussian noise and the configuration names reminded me of the deep ensembles illustration associated with Lakshminarayanan and colleagues. I did not look up that paper or its figure. The numerical checks here use only the supplied synthetic profiles.
