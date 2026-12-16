# Paired ablation on a synthetic hourly record

## First reading

Both predictions follow the sharp rise and return within the marked event. Look to the right of that interval. The ablated prediction runs high across several cycles. Later, the full prediction runs low while the ablated prediction follows the reference more closely. The differences extend beyond the event and the closer prediction changes.

## Composition and evidence

In the first and third panels of E13, the black observation at the crest just after index 700 appears above each one-step band. Following that same point through the two panels makes the change in forecast behavior legible. Here the repeated object is the observation at hour 180, with value 5.783491. The upper prediction is 5.715785 and the middle prediction is 5.581189. Subtracting that same observation gives the aligned blue and orange points at −0.067706 and −0.202302 below. The zero rule makes smaller differences visible. At hour 252 the ablated error is +0.668466, while at 325 the full error is −0.488580. The index is preserved through subtraction, as in E16. All three rows include hour 399.

## Alternative and tradeoffs

One overlay of all three trajectories would give the raw values more height. Where all three agree, the last curve drawn would hide much of the other two. Repeating the observations separates the two prediction curves. The raw rows give up some vertical resolution, so the lower axis shows signed deviations in the original units at a larger scale. The two callouts identify individual hours within sustained departures, without assigning formal boundaries to those stretches.

## External caption

Synthetic hourly predictions at the same one-epoch checkpoint with the time-specific decoder (top) and with it omitted (middle). Dots repeat the same reference. The shaded Type A intervention multiplies the unperturbed reference by 3.05 over hours 168–191 inclusive. The bottom row shows each prediction minus the reference. Both curves follow the event peak. Later, the ablated prediction overshoots near hour 252 and the full prediction undershoots near hour 325. This single constructed example provides no uncertainty estimates or evidence about learning speed, causation or general model quality.

## First-render inspection

Rendered once with the Agg backend. The PDF page measures 312 × 194 points. The 216 dpi PNG is 935 × 582 pixels, one pixel narrower than the nominal 936 due to raster sizing. At the inspected raster size the repeated peaks align, both highlighted departures are visible, and the zero line is readable. The orange callout starts close to the shaded interval. Small errors overlap near zero and individual dots are dense along matching cycles. No revisions, print test or independent reader assessment were made.
