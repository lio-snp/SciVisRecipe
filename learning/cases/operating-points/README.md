# Follow a pair through the last tested setting

[Geifman & El-Yaniv, ICML 2019, Fig. 2, PDF p. 7](https://proceedings.mlr.press/v97/geifman19a/geifman19a.pdf#page=7) · PMLR 97, pp. 2151–2159 · inspected 14 December 2026. See the [recipe and digest](recipe.json). The publisher pages were opened locally. No authorization to redistribute their artwork was established. The local comparison report contains the complete source pair beside this study. This repository contains only original constructions and source links.

![Illustration with constructed operating points, A then B](full/figure.png)

**Synthetic illustration.** A on the left and B on the right. The source names identify roles only. A blue square denotes the joint learner and a red circle denotes score thresholding. Both risks are equal in the constructed full-coverage rows. Neither values nor performance were obtained by fitting or testing models.

## Reading

**Observation.** The authors put a blue square and a red circle at each common coverage. Thin lighter curves rise behind saturated marks. Both upper left corners have space for the same key. The gap varies before the symbols coincide. The two equal-width plots spend seven and five measured settings on different domains. The left ordinate runs up to 7%, the right to about 3.5%. A grid carries a vertical comparison. The plots have no headline. The PDF places two raster objects first, then the dataset subcaptions and the figure caption as separate text.

**What the authors state.** Section 7.1 on [p. 6](https://proceedings.mlr.press/v97/geifman19a/geifman19a.pdf#page=6) uses these two datasets and SR to demonstrate a consistent advantage. Selective risk is error among the accepted inputs. Coverage is the fraction accepted. Equal acceptance fractions do not identify identical accepted inputs. Tables 2 and 4 give the full-coverage ties. Table 3 shows a limit to the story. At 95% coverage on SVHN, SR has 1.39% to SelectiveNet's 1.40%, which the authors describe as indistinguishable. This dataset and MC-dropout are absent from Fig. 2.

**Interpretation.** Starting at a common x lets the reader compare heights before following a color up the curve. At 90% on CIFAR-10, [Table 2](https://proceedings.mlr.press/v97/geifman19a/geifman19a.pdf#page=5) gives 2.89% and 2.43%. Their printed difference is 0.46 percentage points. Rounded means alone do not reproduce the printed relative improvement precisely. Dropping the points would make untested coverages look measured. Dropping the table would hide both uncertainty and the exception. Local scales enlarge within-population gaps at the cost of comparable pixel lengths. No inference of significance or optimality follows from smooth ink.

## Freeze and reveal

The coordinator inspected every page and built [the packet](blind/packet/problem.md). A fresh reader and a separate designer saw only that task and [its data](blind/packet/synthetic.csv). Both worked without retrieval. Model prior exposure cannot be excluded. The [reader](blind/reader/read.md) wanted a common frame with an explicit tie. The [designer](blind/design/choice.md) chose linked difference bars over paired-dot rows, kept the spacing per coverage unit and gave B less width. The [frozen drawing](blind/design/figure.png), its [code](blind/design/draw.py) and decisions were hashed [before comparison](blind/frozen.sha256). Neither contributor saw the source. Their assignment was about a fixed pair, with a nominal 390 × 140 pt budget. It did not include all experimental methods.

Our initial design allocated a second quantitative row to every difference. The authors used the available height to let the risk paths separate, and the results tables already supply precise comparisons. The narrow second panel in the blind draft and the common y range compress B. The original gives B its own full panel and a smaller vertical range. **Correction:** first decide whether a reader needs the amount saved at every point. For the original paragraph I would keep the published arrangement. For a paragraph about a nonmonotone gain the extra row earns its space. Retain an explicit subtraction order and its direction.

[Draft](draft/figure.pdf) → [reconstruction](full/figure.pdf). The draft's heavy marks crowded A at the left. Its straight segments made the last rise in B angular. I reduced the symbol size from 3.65 to 2.75 pt and stroke from 0.95 to 0.68 pt, spaced out the key and drew a monotone cubic guide through the constructed samples. This is a visual approximation. The authors' interpolation and typeface are unknown. The last two symbols still occlude one another and the gray miniature is difficult near ties. I preserved this limitation here. The [new application](../../../research/sensor-budget/README.md) nests symbols at equal values and uses straight segments. Do not interpret a guide as a measurement.

### Independent reading and decision

A fresh reviewer saw three same-width anonymous rasters in a seeded permutation (84731), preserving each aspect ratio. 1 was the frozen design, 2 the reconstruction and 3 the publisher's plot pair without the TeX subcaptions. Scientific text remained visible, so method recognition was possible. Priorities, source, caption, code and numerical answers were withheld. [First read](first.md), frozen SHA-256 `8b4d0b8cd39637a8c4a4b541350ffa352a100c90f6712ffbab333e2abb965dfa`. The reader preferred 1 for gap magnitude and ties, initially could not distinguish 2 from 3, and noted sequential priming. [After disclosure](second.md), the same reader saw the source page, Tables 2–4, task, data, design note and recipe. They kept 1 for the synthetic paragraph. The source page resolved panel naming. The measurements differ across published and synthetic views. This qualitative comparison does not isolate style, prove a better design or record human approval.

## Reproduce and reuse

The CSV is the deterministic construction. Choose two short grids at 0.05 intervals, specify increasing joint risks with a steep final segment, and add offsets of [0.15, 0.16, 0.20, 0.37, 0.48, 0.39, 0] and [0.28, 0.24, 0.19, 0.29, 0] percentage points to obtain Score. No randomness. The last entries coincide by construction. The source methods and panel ordering are borrowed for comparison. No original numeric trace or experimental result is claimed.

```sh
c=learning/cases/operating-points
(cd "$c/blind" && shasum -a 256 -c frozen.sha256)
python3 "$c/draw.py" /tmp/sampled-draft --draft
python3 "$c/draw.py" /tmp/sampled-study
python3 scripts/find.py --query "How does selective risk vary with coverage?" --json
```

The [editable study](draw.py) uses Matplotlib and NumPy. The PDF source matrices place two 2212 × 1442 rasters at about 218.7 × 142.6 pt each. The combined reconstruction is 440 × 143 pt. The chosen 6.45 pt DejaVu Sans is a local optical approximation with PDF embedding and SVG outlines checked. The 390 × 140 pt blind PDF embeds regular and bold DejaVu Sans. The analysis report shows both at native width. At 390 pt the reconstruction's text would shrink to 5.7 pt. Inspect the caption and panels together before adopting any reduced size.

`sampled-pair@1` is a candidate. Hold one setting and cohort fixed, vary method, then move to the next pair. Use measured marks, keep both identities at ties and never turn a changing winner into a named method. For a fixed setting alone, a keyed table can suffice. For different comparators, censoring, uncertain coverage or unpaired samples, stop and establish the supported question. See [the dated portfolio](../../runs/2026-12-14-01.md) and [working handoff](../../../docs/body.md#compare-methods-at-tested-settings).
