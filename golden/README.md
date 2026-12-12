# Ten figure decisions

On 12 December 2026 a Codex agent read nine authored research prompts, encoded the evidence, ran the project selector for each, chose a response and reviewed the result. Five needed new diagrams. Two already had sufficient tables and two lacked essential evidence. The [tenth case](../research/seed-sensitivity/README.md) uses published measurements and has its own source, execution and review record.

Each local brief includes the original problem under `material.excerpt` and the available data under `material.source`. These nine exercises use constructed material. The CLI validates declared evidence and returns candidates. The agent supplied the scientific interpretation, chose a perspective, wrote the editable artwork where warranted and inspected the proofs. A scripted replay does not generate new agent judgments.

## Five drawings

The previews use 336 CSS pixels for a nominal 252 pt column. Open a review for the caption, alternatives, eight assessment dimensions, revision notes and links to editable Python, PDF, SVG, PNG and resolved font settings.

| Question and proof | Evidence trail |
|---|---|
| <img width="336" alt="Budget cap through D at 85 correct" src="budget/figure.png"> | **Experiment** · Which decoder fits? [Brief](budget/brief.json) · [Retrieval](budget/selection.json) · [Review](budget/review.md) |
| <img width="336" alt="Channel B has an outage before the second ring" src="clock/figure.png"> | **Limitation** · Can detection times establish delay? [Brief](clock/brief.json) · [Retrieval](clock/selection.json) · [Review](clock/review.md) |
| <img width="336" alt="The matrix cell in row A and column C maps to an incoming message" src="pointer/figure.png"> | **Architecture** · Which way does the message go? [Brief](pointer/brief.json) · [Retrieval](pointer/selection.json) · [Review](pointer/review.md) |
| <img width="336" alt="Q falls inside the box and outside the disk" src="feasible/figure.png"> | **Theory** · Does checking each coordinate suffice? [Brief](feasible/brief.json) · [Retrieval](feasible/selection.json) · [Review](feasible/review.md) |
| <img width="336" alt="A direct dependency survives the gate intervention" src="clamp/figure.png"> | **Problem setup** · Does the input still matter? [Brief](clamp/brief.json) · [Retrieval](clamp/selection.json) · [Review](clamp/review.md) |

## Four decisions to omit a figure

| Task | Decision | Evidence trail |
|---|---|---|
| Disposition accounting | Keep Table S1. Both stage totals reconcile. | [Brief](counts/brief.json) · [Retrieval](counts/selection.json) · [Review](counts/review.md) |
| Reproduction settings | Keep Table M2. The two values give the exact ratio. | [Brief](lookup/brief.json) · [Retrieval](lookup/selection.json) · [Review](lookup/review.md) |
| Fine-detail preservation | Defer until matched images and a selection rule exist. | [Brief](crops/brief.json) · [Retrieval](crops/selection.json) · [Review](crops/review.md) |
| Policy effect | Defer. Material and policy changed together. | [Brief](shift/brief.json) · [Retrieval](shift/selection.json) · [Review](shift/review.md) |

## Inspected references

The drawing agent opened the following publication images before composing the exercises. On 12 December 2026 the three cached PDFs matched the SHA-256 values in the [publication register](../knowledge/references.json). The views were two figure crops with captions and two full publication pages. Original audit uploads were unavailable. Source fonts were not measured. Permission to redistribute artwork is unverified. Only original exercise artwork is included.

| ID and publication | What was visible | Transfer boundary |
|---|---|---|
| [02 · NESTOR v1, Fig. 5, p. 9](https://arxiv.org/pdf/2610.31818#page=9) | A sample calculation at left precedes two predictors. Short read/write labels align repeated rows across the pair. | Preserve matching operations across conditions. The diagram supplies no causal or cost evidence. |
| [04 · NESTOR v1, Fig. 1, p. 2](https://arxiv.org/pdf/2610.31818#page=2) | A selected block expands into a router. Numbered column colors recur in small sparse maps at right. | Reuse stable identifiers across representations. Recalculate the new row and column mapping. |
| [05 · Bi-Bridge, CVPR 2026, Fig. 2, PDF p. 3](https://openaccess.thecvf.com/content/CVPR2026/papers/Hua_Bi-Bridge_Bidirectional_Diffusion_Bridges_for_Low-Light_Image_Enhancement_CVPR_2026_paper.pdf#page=3) | Repeated mountain imagery anchors a sequence between endpoints. Colored expansions sit beside specific equation terms. | Preserve the frame and local binding. Do not infer missing states from a continuous model. |
| [11 · Lee et al. v1, Fig. 1, p. 1](https://arxiv.org/pdf/2603.19158#page=1) | Short noun labels and thumbnails locate three concepts on a shared landscape. Paths converge near a central target. | Transfer the location-to-case link. The original heights are conceptual. |

## Rehearse and assess

From the repository root, inspect one decision directly or replay the nine local briefs with [the authored choices](runs.json). Use a fresh destination and the same rendering environment as the examples.

```sh
python3 scripts/find.py --task golden/pointer/brief.json --json
proofs=$(mktemp -d)
python3 scripts/golden.py all --out "$proofs"
```

- **Execution.** The stored JSON is actual selector output. “Planning only” describes the CLI stage. The five downstream drawings use the selected profile and layout with the case's explicit appearance. Their sources implement the specific brief, including its units, sample IDs and label positions.
- **Arithmetic.** The replay checks the stated decisions and five expected calculations. An alternative construction can pass scientific review if it preserves the relationships, quantities, omissions and limits in the individual reviews. Pixel matching is unnecessary.
- **Export.** Each page was checked with pdfinfo. All five were 252 pt wide. The agent opened the 300 dpi PNG, 144 dpi color and 96 dpi gray Ghostscript PDF proofs, and 336 px librsvg proofs in each of two iterations. The [review commands](../docs/review.md) apply with SVG width 336. These are screen checks. Physical print quality remains unverified.
- **Separate screen check.** A second Codex agent inspected the five revised 504 px color PDF proofs. It identified the budget ring on the boundary, both retained direct paths, the recording gap, P and Q, and the C-to-A contribution of 12. It requested explicit nonnegative coordinates for both sets, now stated in the feasible-set caption. This check did not cover physical printing or independent human evaluation.
- **Acceptance.** The owner has not rated these exercises. No controlled with-package versus without-package comparison was run. These records demonstrate execution and provide local feedback. They establish no quality advantage or release acceptance.
