# Equal energy, different basins

Local screen review on 12 December 2026. The figure is an original analytic illustration. Owner preference for this variant, print quality, color-vision accessibility and comparative effectiveness remain open.

[Editable source](draw.py) · [Recipe and captions](recipe.json) · [Reference analysis](reference.md) · [Original L4](../../stylebook/compositions/field-location.svg) · [Original L5](../../stylebook/recipes/drainage-ridge.svg)

## Why show the state plane?

The [one-dimensional sketch](../../stylebook/recipes/drainage-ridge.svg) suffices to explain descent on a profile. An observer who sees only a decreasing scalar trace could still believe it determines which basin a release enters. The new construction shows a counterexample. The release crop isolates one local question, and the complete figure answers the global one.

[Single-column crop](context/figure.pdf) · [PNG](context/figure.png) · [SVG](context/figure.svg) · [Font record](context/resolved.json)

The pale field and its contours encode a single potential. The two horizontal arrows isolate the initial x component of velocity. The curved trajectories encode both components. A and B start at the same height and potential. Their x velocities are −0.768 and +0.768. At time 0.4 the paths end at x ≈ ±0.711 and y ≈ 0.449. This view has a shorter time horizon than the complete figure.

[Double-column figure](full/figure.pdf) · [PNG](full/figure.png) · [SVG](full/figure.svg) · [Font record](full/resolved.json)

Here the x = 0 trajectory R shows why there are two basins. A and B retain their respective circle and diamond across the state map and signed readout. R retains its square. The three crosses denote limiting states. Thin arrows give the normalized direction of the field. The filled marks indicate time 0.5. The aligned guide shows how two different values of x map to one value of V. The shared energy trace has its own neutral marker and both names. A dashed R curve remains distinct in grayscale.

The left map uses the same scale on both axes. The sequential bands encode V in steps of 0.25 on a shared 0–3 key. The darker tints are higher values. They imply no categorical separation. The $V=1$ contour through the saddle and the vertical basin divider are different geometric objects.

## Arithmetic and interpretation

For the dimensionless potential $V(x,y)=(x^2-1)^2+y^2$, negative gradient flow gives $\dot x=4x(1-x^2)$ and $\dot y=-2y$. With $x(0)=a$ and $y(0)=1$,

$$
x(t)=\frac{a}{\sqrt{a^2+(1-a^2)e^{-8t}}},\qquad y(t)=e^{-2t}.
$$

The sign of x persists. At zero initial x the trajectory still moves in y. The Hessian at the origin has diagonal entries −4 and 2, so the origin is a saddle. At both outer stationary points the entries are 8 and 2. The original one-dimensional potential is the section at y = 0. Evenness in x proves the energy coincidence. The numerical checks in [draw.py](draw.py) sample 1,001 times through time 4 and test the initial states, derivatives, monotone decrease, symmetry, divider and approach to the three limits. The map stops at time 4, within 0.00034 of the limiting states. The time graphs end at 1 for legibility.

| At t = 0.5 | x | y | V |
| --- | ---: | ---: | ---: |
| A | −0.833456 | 0.367879 | 0.228574 |
| R | 0 | 0.367879 | 1.135335 |
| B | +0.833456 | 0.367879 | 0.228574 |

## What changed after viewing the exports?

1. The first crop hid its horizontal arrows under the labels. In the complete map a dashed line cut through R and round equilibrium dots resembled finite samples. The revision moved the labels above the arrows, cleared space in the background field and used crosses at the limiting positions.
2. The signed curves separated visibly, but the amount lost in the scalar readout required estimation. Labels beside the shared time guide now give the signed coordinates and the two potential values. At the selected instant R remains above the other energy trace.
3. The initial joint energy label used italic IDs where the rest of the figure used upright labels. The final joint ID matches the other endpoints. A neutral marker on the shared trace avoids privileging either release.

## Placed proof and font evidence

| View | PDF MediaBox and SVG in pt | PNG at 300 dpi | Color PDF at 144 dpi | Grayscale PDF, PNG and SVG at 96 dpi |
| --- | --- | --- | --- | --- |
| Release | 252 × 183 | 1050 × 762 px | 504 px wide | 336 px wide |
| Complete | 504 × 235 | 2100 × 979 px | 1008 px wide | 672 px wide |

Both variants use the orchard identities and the serif profile. The requested ordinary families were STIXGeneral, Times New Roman and DejaVu Serif in order. STIXGeneral resolved first. MathText used STIX. Both final PDFs embed STIXGeneral-Regular and STIXGeneral-Italic. The SVGs use outlines of these same faces. Some on-field lettering has a narrow outline to keep contour lines clear. Edit the strings in the Python source. All ordinary text roles used here have weight 400. Tick and key text are 8 pt in the crop and 7.5 pt in the full view. Formula roles are 10.5 and 11 pt respectively. Symbols are 8.5 pt in both.

At 144 dpi the velocity dots and initial subscripts clear the arrow shafts. The italic variables and upright numbers share a baseline, and the superscript on the squared term remains distinct from the second power inside it. In the 96 dpi views the negative sign at A and positive sign at B remain visible with a common zero. The light field arrows and quarter-unit bands are the least prominent detail. The path shape, direct identifiers and limiting positions carry the inference even where the bands look close in gray. Use the release crop for a single-column placement. Shrinking the complete figure would crowd the onset labels and the guide values.

## Reproduction

Run from the repository root with the [project environment](../../docs/review.md).

```sh
python3 studies/drainage-ridge/draw.py --out /tmp/drainage-ridge
```

Compare both directories against the checked-in proofs. Use the placement procedure in the review guide with 336 px for the crop and 672 px for the complete SVG and PNG. The PDF checks use Ghostscript at 144 dpi in color and 96 dpi in grayscale. Both original PNGs, downsampled PNGs, rasterized PDF views and independent librsvg renders were opened. A second render reproduced the eight artifacts byte for byte on the review host.
