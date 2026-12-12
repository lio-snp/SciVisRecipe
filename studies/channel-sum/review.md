# Screen review of channel-sum v2

Reviewed locally on 2026-12-12. The earlier [two-plane sketch](../../stylebook/recipes/channel-sum.svg) and [composition](../../stylebook/compositions/tensor-slice.svg) suffice for the unit sum at one address. They leave open what negative weights do to a static structure across many addresses. This variant changes the data and weights to answer that question. Keep the original for an introduction to summation.

## Read the evidence

The [reference notes](reference.md) separate the source views from the transfer. The [single-column context](context/figure.pdf) establishes channel order with a column vector. The [double-column application](full/figure.pdf) keeps the whole scene visible around that pair. These are alternative placements. A manuscript introducing the filter once can use the application alone.

1. Find the dark vertical stripe in the two frames. Its center reads 5 twice. The matrix at row 3 shows those values at column 4. Follow the zero below them to the white middle column of the signed map.
2. Follow the small outlined square at column 6 through both exposures. The pair 1 and 7 becomes +6. The earlier center at column 2 gives −6. Those signs distinguish the lobes even in gray. The white background of the output denotes zero, including the cells with no number.
3. Independently subtract the two planes. All 63 entries match the channel contraction. Every cell in column 4 vanishes. Each lobe contains 12 nonzero entries. This is arithmetic on a known construction. The result cannot identify a moving object from real images on its own.

## What changed on inspection

The first proof ran the input guides into the signed multipliers. The output terms were too close to their frame and looked like one long expression. Shorter guides, smaller signed numerals, individual fills and a matching row outline now connect the arithmetic to actual output cells. The first pair of equations floated underneath. Short leaders now start at the two evaluated addresses. A second proof made the tensor shape appear to belong to the first frame alone. It now sits with the shared input symbol above both planes. Dark ink on lighter intermediate fills improves the ±4 signs in gray. On the last pass the small vector gained explicit channel indices, so a reader can recover the order independently of the captions.

## Placed type and export checks

| View | PDF MediaBox and SVG extent | 300 dpi PNG | Text roles in pt |
| --- | --- | --- | --- |
| [Context](context/resolved.json) | 252 × 114 pt | 1050 × 475 px | Object 9, legend/source/symbol 8, formula 10 |
| [Full](full/resolved.json) | 504 × 236 pt | 2100 × 983 px | Module/object 8.5, condition 9.5, annotation/legend/tick/source 7.5, symbol 8, formula 10.5 |

The scientific profile requested Arial, Helvetica, Libre Franklin and DejaVu Sans in order. Arial resolved first on this host. Each ordinary role used weight 400. MathText used the profile's STIX setting. The PDF fonts and SVG outlines in both outputs report ArialMT, STIXGeneral-Regular and STIXGeneral-Italic. There was no skipped body candidate. The linked reports store requests and export names separately. Edit [draw.py](draw.py) to change text. The SVG glyphs are paths.

I inspected both PDF pages in color at 144 dpi and grayscale at 96 dpi, then the PNG and independently rendered SVG at 336 and 672 px wide respectively for the two placements. The subscripts under X and Y and both summation bounds clear their neighbors. The small X entries inside the outlined cells and the ±1 signs are the limiting details. At screen size the weakest fills nearly disappear, so keep the printed nonzero values. A serif version at the same dimensions placed slightly larger formulas and more prominent source numerals beside the small frames. I kept the scientific face for a clearer separation between the source labels and the mathematical entries. Hiding all text and comparing canvas pixels across the four active profiles gave identical underlying marks at each placement. Only the scientific version received the full export inspection. The serif comparison used color PDF proofs. There was no physical print, independent reader test, color-vision test or owner approval.

## Reproduce

Run from the repository root. Compare against the checked-in proofs on a host with the same installed fonts. The second command changes only typography. The [proof procedure](../../docs/review.md) gives the PDF and SVG rasterization tools.

```sh
python3 studies/channel-sum/draw.py --out /tmp/channel-study
python3 studies/channel-sum/draw.py --typography serif --out /tmp/channel-serif
```
