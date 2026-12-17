# Predictive spread beyond observed inputs

## External caption

**Synthetic cubic regression.** From left to right, MSE-5 estimates spread across five squared-error predictors, NLL-1 uses one Gaussian negative log likelihood predictor for the mean and variance, NLL-AT-1 adds adversarial training, and NLL-AT-5 combines five such predictors. Each upper plot shows the same 20 observations (dots) from $y=x^3+\\epsilon$, with independent $\\epsilon\\sim\\mathcal{N}(0,3^2)$, and the noiseless cubic (dashed). The colored line and band show the predictive mean and its range of $\\pm3\\sigma$. Each lower curve shows the corresponding half-width $3\\sigma$ at the same dimensionless input. The fourth band widens sharply on both sides even as its mean departs from the cubic. All profiles and observations are illustrative. No model was trained, and the example establishes neither coverage nor a performance ranking.

## Reading the figure

I selected **two**. The dark dots extend from $x=-3.88$ to $3.91$. Beyond them, the separation between dashed and solid curves is particularly clear on the left. In the fourth column the violet half-width rises from about 7 at zero to 156 at the left edge and 172 at the right edge.

At $x=6$, follow the violet upper curve to its endpoint at 182, below the dashed cubic at 216. The supplied predictive standard deviation is approximately 57.33. Multiplication by three puts the lower endpoint of the half-width trace at a height of 172 on its own scale. Adding and subtracting this value gives the upper panel's interval of approximately [10, 354]. At that same input the neighboring teal estimate is 195 with half-width 17. Thus its center is closer to 216 even though its interval falls short of 216. These are constructed coordinates. The two rows share inputs and response units, with a distinct vertical scale for half-width starting at zero.

## Visual evidence and limits of borrowing

I checked the full E17 image and the specified crop. In the Wind example, the orange EnbPI coverage curve drops from near 1 around index 700 to roughly 0.83 by 710. Follow the same orange series to the right-hand width plot at those indices. **The width stays nearly level around 6.4.** This corrects the preliminary reading of rising orange width in the locked plan. The paired view makes that difference in behavior visible. In the new illustration each configuration gets one column. Readers follow a matching color vertically at a fixed input to compare the raw response with the half-width. No source values, coverage target, rolling statistic or trend were transferred.

The unaided proposal already repeated the sample, dashed truth, mean and range in four aligned panels. E16 informed the dark foreground dots, which remain visible over differently colored fills. The five supplied historical images were consulted as references. The selected drawing uses no source pixels. Their publication provenance and redistribution rights were not independently verified.

The isolated teal and violet pairs retain the contrast between a shifted center and a broad interval. Removing the pair leaves no comparable two-sided widening. The extra row costs response height, and the caption supplies the configuration names. Nearby training dots overlap, and subtle changes in the smallest half-widths are hard to resolve. The full-height alternative makes individual means easier to inspect. The residual alternative depends on a separate panel to restore the original cubic.

## Preflight and prior recognition

The selected PNG and PDF are byte-for-byte copies of the second option. The PDF MediaBox is 374 by 70 points with embedded STIXGeneral Regular and Italic TrueType subsets. The 288 dpi PNG measures 1496 by 280 pixels. I inspected the tick signs, italic variables, sigma, margins, paired traces and six cropped or masked checks on screen. No physical print or independent reader test was performed.

Before viewing the supplied examples I recognized a resemblance to the noisy cubic demonstration from Deep Ensembles by Lakshminarayanan and colleagues. I did not consult that paper or verify any attribution. The data and all drawn marks here come from the supplied synthetic case.
