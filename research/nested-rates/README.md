# Does accepting more units deliver more defect-free units?

![Three protocols compared on synthetic optical, thermal and acoustic batches. Fast has the longest gray bar on every device. Its colored bar trails Dual on Optical, ties on Thermal and leads on Acoustic.](final/figure.png)

**Synthetic inspection example.** Three protocols examine the same units within each device batch. The gray length counts all accepted units. The narrower foreground counts accepted units that also pass an independent quality audit. Both start at zero and use the entire batch as denominator. Take the [caption](final/caption.txt) with the [PDF](final/figure.pdf) or [outlined SVG](final/figure.svg). Edit the [counts](data.csv), [brief](brief.json) and [renderer](../../scripts/nested_rates.py).

| Device | Fast, accepted | Dual, accepted | Fast, accepted and defect-free | Dual, accepted and defect-free |
| --- | ---: | ---: | ---: | ---: |
| Optical | 182/200 | 161/200 | 137/200 | 152/200 |
| Thermal | 216/250 | 188/250 | 168/250 | 168/250 |
| Acoustic | 377/400 | 325/400 | 313/400 | 298/400 |

The comparison reverses on Optical. Its joint percentage rises from 68.5% for Fast to 76% for Dual even though total acceptance falls. Thermal provides a tie. Acoustic preserves the inclusive leader. Strict accepts fewer units in each batch. The [complete table](final/table.csv) retains all nine method and device combinations, including zero cells. On Optical, 131 of the 132 units accepted by Strict are defect-free. The plotted rate is 131/200. Dividing by 132 answers a separate conditional question.

## Where the drawing came from

I inspected the full page, caption and enlarged crop of [Ouyang et al., Figure 6, PDF p. 13, arXiv v1](https://arxiv.org/pdf/2203.02155v1#page=13) on 2026-12-29, before drawing. The source PDF has SHA-256 `c1984bb50a5b90fddb895fdc3a0f72e5bc977148c9f63ef6040cbe7a3e1f0d98`. Two prompt contexts share a percentage scale. Each cluster contains gray bars behind narrower colored bars. The caption assigns the first to truthfulness and the second to truthfulness together with informativeness. Both endpoints have thin whiskers. The colored foreground can stay nearly level while the gray background grows. Artwork rights were unverified. Only the link and observation are retained.

The task description had already identified the source operation. Before opening the page I proposed separate lengths for the two rates. The revision keeps the common zero and a foreground subset, turns the comparison horizontally and labels each protocol and population size directly. It removes the prompt facets, source values and whiskers. There are no sampling intervals or repeated runs in the constructed counts. The [selection example](../../learning/cases/selection-scope/README.md) concerns a changing member at each ordered setting. Here every protocol stays fixed and device labels imply no order. A timed event comparison also lacks a corresponding event clock here.

## What the renderer checks

The [recipe](recipe.json) and [selected plan](final/selection.json) bind group membership by a declared batch ID and size. Each row supplies the total `N`, number qualified `Q`, number accepted `A` and intersection `J`. The four disjoint counts are `J`, `A − J`, `Q − J` and `N − A − Q + J`. All must be nonnegative integers. The same independent qualification margin applies to every method in a batch. Missing rows, duplicate rows, unrecognized columns, different denominators and infeasible intersections stop rendering. The [tests](../../tests/test_nested_rates.py) exercise these checks and the plot geometry.

The CSV consists of invented aggregate counts. Consistent identifiers cannot establish upstream unit membership, audit independence or which individual units changed decisions. There is no estimate of population performance or uncertainty. A study requiring intervals, eligibility filtering or different support needs its own definition and rendering contract.

## Local review on 2026-12-29

I wrote the renderer and knew the expected reading. I viewed the first and revised PNGs of all three options, PDF proofs in color at 144 dpi and gray at 96 dpi, and independent SVG rasterizations at 336 px. The [first overlay](first-overlaid.png) was 252 × 185 pt. The method names started at uneven distances from zero. The close rows made neighboring pairs run together in gray. The revision right-aligns names, changes row pitch from 13 to 12 pt, increases extra space between devices from 7 to 10 pt and darkens the inclusive fill. Background and foreground thicknesses fall from 9.6 and 5.4 pt to 8.4 and 4.6 pt.

| Same 252 × 182 pt placement | Visible reading and cost |
| --- | --- |
| [Separate lengths](previews/nested-rates.paired/figure.png) | Both endpoints stay clear. In gray, alternating stripes make the nine pairs harder to group. |
| [Overlaid lengths](previews/nested-rates.overlaid/figure.png) | One labeled row binds both outcomes. Thermal Strict retains both gray edges at equality. Removing the background loses the inclusive leader. Removing the foreground loses the reversal. |
| [Partitioned lengths](previews/nested-rates.partitioned/figure.png) | The light tail directly counts accepted units failing the audit. It vanishes at equality, and total acceptance must be read from the whole length. |

I selected the overlay for this comparison in the [decision](decision.json). The final PNG, PDF, SVG, caption, counts and resolved settings match the reviewed preview by hash. I reopened the final proofs. The PDF MediaBox and SVG viewBox measure 252 × 182 pt. The PNG is 1050 × 758 px at 300 dpi. [Resolved resources](final/resolved.json) show embedded ArialMT and outlined ArialMT glyphs, 8 pt minimum labels and 0.48 pt spines. There is one lightly framed key and no panel headline. Fast and Strict approach the same gray tone. The direct labels and fixed order are essential. The half-point Optical Strict gap becomes roughly one pixel in the gray proof, so verify near-equalities in the table.

This is an exposed practice case with an informed screen review. No independent first reading, printing, owner acceptance or efficacy comparison took place in this review.

## Selection and replay

At commit `e5be75543dafd0e371e7c0c72f89712aeabe34f6` the [same task deferred](before.json). The aligned dots could encode method identity and magnitude but lacked the two nested readings. [After the addition](after.json) there are three eligible proposals with no choice until review. The standalone comparison contract records the inspected source in `plan.precedent`. The brief contains no source, renderer or option name. Removing only the [denominator input](missing-denominators.json) produced deferral [before](negative-before.json) and [after](negative-after.json). The negative preview exited with status 1 without writing a folder. The [command receipt](receipt.json) records the checks. The [registered visual example](../../learning/cases/nested-rates/probe/figure.png) matches the selected PNG byte for byte.

Run at the repository root. The reviewed decision binds the archived previews next to it. Different fonts or export bytes require inspecting the new proofs and creating a fresh decision.

```sh
p=research/nested-rates
out=$(mktemp -d)
q='Does the inspection protocol accepting the most units also accept the most defect-free units on each device?'
python3 scripts/find.py --query "$q" --inspect nested-rates --json
python3 scripts/find.py --task "$p/brief.json" --json > "$out/after.json"
python3 scripts/body.py "$p/brief.json" "$p/data.csv" --preview-all --out "$out/previews"
python3 scripts/body.py "$p/brief.json" "$p/data.csv" --decision "$p/decision.json" --out "$out/final"
cmp "$p/final/proof.json" "$out/final/proof.json"
python3 scripts/find.py --task "$p/missing-denominators.json" --json > "$out/negative-after.json"
if python3 scripts/body.py "$p/missing-denominators.json" "$p/data.csv" --preview-all --out "$out/blocked"
then exit 1
fi
test ! -e "$out/blocked"
python3 -m unittest discover -s tests -p test_nested_rates.py -v
mkdir "$out/base"
git archive e5be75543dafd0e371e7c0c72f89712aeabe34f6 | tar -x -C "$out/base"
python3 "$out/base/scripts/find.py" --task "$p/brief.json" --json > "$out/before.json"
python3 "$out/base/scripts/find.py" --task "$p/missing-denominators.json" --json > "$out/negative-before.json"
cmp "$p/before.json" "$out/before.json"
cmp "$p/negative-before.json" "$out/negative-before.json"
```
