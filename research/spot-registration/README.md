# Do equally distant detections pass the same tolerance?

A synthetic optical alignment exercise, 12 December 2026. The [brief](brief.json) names no pattern, recipe, lineage or expected decision. It supplies the reader's question, an identified pair of images, common target, field rule and two-dimensional offsets. A scalar error table would show a tie and a label table would show different decisions. Neither would show the direction responsible. One single-column illustration belongs in analysis. A second diagram is redundant.

```sh
python3 scripts/find.py --task research/spot-registration/brief.json --json
python3 research/spot-registration/draw.py --out /tmp/spot-proof
```

## What the selector returned

The [recorded selection](selection.json) ranks [field location](../../stylebook/compositions/field-location.svg) first. Both the field and the set match. The locations and field definition are focal inputs. Its contour and shared sample ID are useful here. Its generic drainage example requires dynamics to transfer the path device, and these static frames have no ordered states. The more specific field study is withheld. The second option, [error geometry](../../stylebook/compositions/error-geometry.svg), matches the set and supplies [a worked lesson](../../studies/error-geometry/recipe.json) through paired errors, membership and the ID map. The operator lacks named ports and term bindings. A filtration lacks connectivity and ordered states. No study changed a score or candidate order.

I inspected both miniatures, the [sample](../../stylebook/primitives/sample.svg), [mapping](../../stylebook/micro/mapping.svg) and error-plane proofs. The [reference notes](../../studies/error-geometry/reference.md) record the two publication images opened in this session. From Lee et al. Figure 1 the narrow image strip identifies locations in a larger plane. Here grayscale squares are actual constructed detector values. Guides end at corresponding crops without implying motion. From Hua et al. Figure 2 the changed terms stay near their operands. The targets and measured centers appear together in the original pixels. The score uses both spatial components. Retaining a time trace or copying the original rotated basis would obscure the pixel convention. The shared contour explains the rule while the linked cases explain the exceptions.

## Construction and caption

![Two registered spots](figure.png)

Each original 11 × 11 crop contains one translated outer product of [1, 4, 6, 4, 1] with itself. Both kernels sum to 256 counts. The common display maps 0 through 36 linearly to gray, with a dark background. Each white cross is the target at zero-based row and column (5, 5). The center of mass is taken before overlaying markers. B at (3, 6) gives (1, 2) and A at (6, 7) gives (2, −1) after converting rows to an upward coordinate. All offsets are in pixels. The chosen contour has semiaxes 3 and √3 px and includes equality.

**Caption.** Both synthetic detections lie √5 px from target. The vertical component receives triple weight in the squared score. B lies outside at 13/9. A remains inside at 7/9. No alignment performance or fitted uncertainty is inferred.

## Local review and return to the library

On the first export A sat so near the boundary that the stroke covered its margin. A browser rasterization also drew pale seams in a uniform background. I changed the illustrative vertical semiaxis from 1.5 to √3 px, recomputed the scores and placed a continuous background behind the cells. Never change a supplied tolerance for visual separation. Use an enlargement or print the margin instead. The second pass still put the leftmost tick against the ellipse. On the third pass the end labels sit outside the contour and both centroids match their outlined symbols.

[PDF](figure.pdf) at 144 dpi, grayscale at 96 dpi, [outlined SVG](figure.svg) and PNG at 336 px retain the crosses, minus sign, open diamond and circle. At 252 × 195 pt the regular Arial ticks and legend are 8 pt. The STIX equation is 10 pt. The [export record](resolved.json) gives requests and actual faces. The spatial sign check is stored as scoped feedback in [the feedback register](../../knowledge/feedback.json) under form `image-row-direction`. No ranking bonus, owner rating, print assessment or independent transfer result is attached to this exercise.
