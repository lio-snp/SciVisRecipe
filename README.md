# SciVisRecipe

**A visual memory for AI agents that draw scientific figures.**

[Visual Memory Atlas](docs/visual-memory.md) · [Agent instructions](SKILL.md) · [Learning journal](learning/README.md) · [Quick start](#try-it-on-two-questions)

[![An orange point follows a mountain as it separates into a surface, contours and samples.](docs/landscape.gif)](docs/visual-memory.md)

*Follow the orange point. The view changes three times. The location stays the same.* [Still image](docs/layers.png)

A researcher asks, “Which input caused this output?” An agent might find a dozen architecture diagrams. SciVisRecipe helps it decide **what to borrow**. If the operation preserves position, the reader should be able to follow one position through the whole calculation. If it mixes positions, that same layout could mislead.

Each recipe pairs an editable drawing with a question, its evidence, the visual choice that mattered and a case where the choice breaks down. The agent can revisit those decisions and the author's feedback on its next task.

## What did the agent learn?

In this synthetic example, the same gain multiplies four inputs. Find the **7.5** in the second output and trace it back to the product that produced it.

| Products in a row | Products at their input positions |
| --- | --- |
| ![The four products appear in reading order.](learning/cases/reading-contrasts/spatial/control.png) | ![Each product occupies the same position as its input and output.](learning/cases/reading-contrasts/spatial/contrast.png) |

Both drawings contain the same arithmetic. On the right, you can stay at the lower left to follow **R**. This was the only one of [eight trial problems](learning/runs/2026-12-29-05.md) to pass the full composition check in that study. The other seven help define when to leave a precedent alone.

[Inspect the matched pair](learning/cases/reading-contrasts/README.md#carry-an-address-through-the-operation) · [Edit the renderer](learning/cases/reading-contrasts/spatial/contrast.py) · [Read the inputs](learning/cases/reading-contrasts/spatial/data.json)

## Visual Memory Atlas

| Figure role | Question | Lesson |
| --- | --- | --- |
| [Motivation](docs/visual-memory.md#motivation) | Why does moving eight pixels sometimes change almost everything? | Link a photograph to a cost surface through the same two displacements. |
| [Architecture](docs/visual-memory.md#architecture) | Can a wide receptive field skip the nearest input? | Draw the paths that reach the output. |
| [Results](docs/visual-memory.md#results) | Which estimates meet the target? | Give every method the same reference line and show dispersion separately. |

[See all three drawings](docs/visual-memory.md) · [Browse the paper references](docs/atlas.md) · [Check reuse limits](docs/reuse.md)

## Try it on two questions

Clone the full history for learning and replay. The following commands use only Python 3.11 and the standard library.

```sh
git clone https://github.com/lio-snp/SciVisRecipe.git
cd SciVisRecipe
python3 scripts/find.py --task scenes/rim/brief.json
python3 scripts/find.py --task evals/tasks/sensor-lag.json
```

The first brief returns `PROPOSE`. It supplies a photograph, a patch and two measured shifts. The second returns `DEFER`. A claim about time lag needs a shared clock and ordered readings. **Knowing when to ask for evidence is part of choosing a figure.**

To draw with an agent, start with [SKILL.md](SKILL.md). Give it a shareable claim, the available measurements and the intended paper width. The agent interprets the question, inspects sources, proposes alternatives and reviews the rendered figure. The command line tools check the supplied evidence and reproduce supported drawings. [Rendering setup and tests](#reproduce-and-inspect)

## How learning works

1. **Draw independently.** A designer works from the scientific brief. A second designer gets the same brief and access to screened prior cases. Both finish before seeing the target paper's figure.
2. **Read the source.** Open the original figure in context. Reconstruct its logic with shareable data and separate the artwork from the paper's caption.
3. **Test the idea.** Carry one choice into a new question. Remove that choice while holding the evidence fixed, then compare the drawings at paper size. Record failures and author corrections alongside successful transfers.

The memory lives in versioned files. Each new research task can change what an agent retrieves and how it draws without training model weights. [Study protocol](learning/three-stages.md) · [First-drawing defaults](docs/first-draw.md) · [How feedback changes reuse](docs/reuse.md)

`main` is the reviewed snapshot. New studies accumulate on [`learning/visual-taste`](https://github.com/lio-snp/SciVisRecipe/tree/learning/visual-taste). [Replay an archived study](docs/visual-memory.md#replay-an-archived-study) with its recorded inputs. Cloning the library does not schedule any tasks.

<details>
<summary><b>Design guides, worked examples and the offline Stylebook</b></summary>


See [which earlier decisions still apply](docs/reuse.md). The [current examples](stylebook/index.html#current) show how to keep a scientific comparison while replacing a dated treatment.

Use [the skill](SKILL.md) to find a relationship missing from a paper, choose how a reader can verify it and produce an editable figure. A section supplies a question. The available objects and evidence determine what can be shown.

Start a new drawing with [the shared paper style](docs/first-draw.md). New studies give the same resolved type, palette and strokes to each designer before the first candidate. Historical examples retain their original versions.

Use [agent-led search](docs/selection.md#find-a-precedent-by-the-readers-question) to compare prior work across fields. The agent requests images by the relationship it needs to explain. The [learning workflow](learning/three-stages.md) locks that inference before exposing candidates. For older scripts that expect keyword results, add `--lexical` to standalone `--query`.

## Open the working edition

Download or clone the checkout and open the [offline Stylebook](stylebook/index.html) in a browser. Switch the four habitat proofs in place, inspect the [typography evidence](docs/typography.md), or browse [objects](stylebook/primitives/index.html), [local relationships](stylebook/micro/index.html), [whole compositions](stylebook/compositions/index.html) and [adaptive recipes](stylebook/recipes/index.html).

### Decide what a body figure should preserve

[Trace one winner grid through two different decisions](evals/comparisons/decisions.md) and [compare paper-level precedents](docs/paper-roles.md). Use the [body comparison guide](docs/body.md) to test a candidate against required readings, then [replay a published-data example](research/coverage-spread/README.md).

[Compare two rendered proposals for one optimization problem](research/optimization-path/README.md). Follow a method through a reversal, then look up the exact endpoint effect. A named review binds the choice to the inspected files.

[Follow a visual lesson into a new task](research/transit-forecast/README.md). A simulated stellar transit needs a view of individual misses and a separate view of their local cost. Run both from the same observations without naming a paper or layout. Inspect the [selection and rendering contract](docs/body.md#apply-a-lesson-to-a-new-comparison).

![Reported marginal coverage against one target](research/coverage-spread/full/figure.png)

### Choose the first thing a reader should see

[Switch between the photograph, surface, coordinate check and ideal illustration](stylebook/index.html#scenes). Compare [open, nested and single-boundary equations](stylebook/index.html#groups) on the same synthetic loss. See [published paired runs](scenes/paired-runs/review.md) for a single-column opener with no filled modules. The [scene guide](docs/scenes.md) connects the choices to evidence and placement.

![Two equal shifts on a photographed rim](scenes/rim/photo/figure.png)

```sh
python3 scripts/find.py --task scenes/rim/brief.json --json
python3 scripts/find.py --layer L2 --query text-group
python3 scripts/find.py --layer atlas --query policy-1
python3 scenes/rim/draw.py --out proofs/rim
python3 scenes/readout/draw.py --out proofs/readout
python3 scenes/paired-runs/draw.py --out proofs/paired-runs
```

### Follow a mark into a paper

[Open the case studies](stylebook/studies/index.html) to see the base symbols, a 252 pt scientific use, the original sketch and a 504 pt application. Each case includes source code, the question, an alternative, a reference reading, placement evidence and downloads. Use the [60-entry review](stylebook/studies/audit.html) to see what still needs work.

| Reader question | What to trace |
| --- | --- |
| [Why do two errors of length 5 mm receive different decisions?](studies/error-geometry/recipe.json) | Signed gaps in two sensor records, their points and two directions of a tolerance ellipse. |
| [What disappears when two frames are subtracted?](studies/channel-sum/recipe.json) | A stationary stripe and a moving peak through the same tensor slice and weight vector. |
| [Can two paths have the same energy at every time?](studies/drainage-ridge/recipe.json) | A shared time across the field, the signed coordinate and the energy curve. |
| [Which features survive removal of an auxiliary head?](studies/dual-head-loss/recipe.json) | A patch count, two aligned weight columns and the operands of each training loss. |

The [optical registration exercise](research/spot-registration/README.md) tests reuse on a different question. Two complementary candidates yield one compact figure. Its review adds a coordinate check for image offsets.

[Scope, maturity and gaps](docs/progress.md) · [114 figure readings](docs/atlas.md) · [Ten agent decisions](golden/README.md) · [Research use on published data](research/seed-sensitivity/README.md)

![New habitat paper trial](stylebook/auto/habitat-links/figure.png)

The map shows 24 synthetic patches at 140 m. The curve varies the link range. All patches have a neighbor while two components remain separate until 240 m. The owner liked the earlier palette and graphics. Review of this lettering remains open.

## Follow one question from a table to a revised figure

[Can every patch have a neighbor while the landscape is disconnected?](examples/habitat-links/README.md) Follow the decision to add a figure, compare two rendered options and inspect the change after review. The case uses a synthetic spatial network.

## Start with a paper or a single claim

Read the [short draft](portfolio/draft.md), compare the [claim inventory](portfolio/paper.json) with the [decisions](portfolio/decisions.md), then try a different brief. These commands run offline from the repository root with Python 3.11.

```sh
python3 scripts/portfolio.py portfolio/paper.json
python3 scripts/find.py --task evals/tasks/shadow-boundary.json
python3 scripts/find.py --task evals/tasks/sensor-lag.json --json
python3 scripts/find.py --task research/spot-registration/brief.json
python3 scripts/find.py --layer studies --query "principal directions"
python3 scripts/lineage.py error-geometry@2

python3 scripts/find.py --coverage
python3 scripts/find.py --layer L4 --perspective matrix_tensor
python3 scripts/find.py --layer atlas --query "attention map"
```

For the roof sequence, the classifier's rule can explain a change in label. Registered frames can show what changed in the image. They answer different questions about the same roof. For the storm, daily maxima cannot establish which station peaked first. The planner withholds a timing comparison.

An agent reads the paper and explicitly records claims, evidence and reader assumptions. The scripts check those declarations. They do not interpret a manuscript, inspect data or lay out a new drawing automatically.

| Need | Entry point |
| --- | --- |
| Discover gaps across a manuscript | [Paper guide](docs/survey.md) and [portfolio example](portfolio/decisions.md) |
| Select, compose and compare alternatives | [Selection contract](docs/selection.md), [patterns](knowledge/patterns.json) and [components](knowledge/components.json) |
| Inspect a reference and check its limits | [Resolver guide](docs/references.md), [observations](knowledge/references.json) and [adaptations](knowledge/adaptations.json) |
| Choose a publication size, marks and style | [Design guide](docs/design.md) and [resolved specification](examples/patch-router/resolved.json) |
| Trace revisions and scoped preferences | [Version graph](knowledge/lineage.json) and [feedback](knowledge/feedback.json) |
| Check what changed on new tasks | [Retrieval run](evals/report.md), [limitations by task](evals/review.md) and [evaluation protocol](evals/pilot.md) |

## Worked constructions

The seven [original seeds](knowledge/recipes.json) remain available. These synthetic constructions exercise the renderer and numerical checks. These links preserve legacy typography for comparison. The [new trials](stylebook/index.html#transfer) use task-specific labels. Follow each recipe to its sources, caption and review.

| Scientific check | Editable source | Proofs |
| --- | --- | --- |
| [Find the last link between two components](examples/habitat-links/recipe.json) | [Python](examples/habitat-links/draw.py) | [PNG](examples/habitat-links/figure.png) · [PDF](examples/habitat-links/figure.pdf) · [SVG](examples/habitat-links/figure.svg) · [Review](examples/habitat-links/review.md) |
| [Recover subgroup misses from a pooled rate](examples/residual-shell/recipe.json) | [Python](examples/residual-shell/draw.py) | [PNG](examples/residual-shell/figure.png) · [PDF](examples/residual-shell/figure.pdf) · [SVG](examples/residual-shell/figure.svg) · [Review](examples/residual-shell/review.md) |
| [Trace a contraction through an operator](examples/spectral-filter/recipe.json) | [Python](examples/spectral-filter/draw.py) | [PNG](examples/spectral-filter/figure.png) · [PDF](examples/spectral-filter/figure.pdf) · [SVG](examples/spectral-filter/figure.svg) · [Review](examples/spectral-filter/review.md) |
| [Recover a patch after dispatch](examples/patch-router/recipe.json) | [Python](examples/patch-router/draw.py) | [PNG](examples/patch-router/figure.png) · [PDF](examples/patch-router/figure.pdf) · [SVG](examples/patch-router/figure.svg) · [Review](examples/patch-router/review.md) |

</details>

## Reproduce and inspect

Retrieval and structural validation use the standard library. Rendering and the full test suite use NumPy and Matplotlib. The reviewed environment used Python 3.11.5, NumPy 1.26.1 and Matplotlib 3.9.2. No network, external artwork or TeX installation is required.

```sh
python3 scripts/validate.py
python3 scripts/evaluate.py
python3 -m unittest discover -s tests -v
proofs=$(mktemp -d)
python3 scripts/render.py all --out "$proofs/auto"
python3 scripts/render.py all --style legacy --out "$proofs/legacy"
python3 scripts/stylebook.py --out "$proofs/book"
for case in error-geometry channel-sum drainage-ridge dual-head-loss
do
  python3 "studies/$case/draw.py" --out "$proofs/$case"
done
python3 research/spot-registration/draw.py --out "$proofs/spots"

python3 scripts/golden.py all --out "$proofs/golden"
python3 scripts/render.py all --style editorial --out "$proofs/editorial"
```

Replace `all` with an example ID for a single bundle. Omitting `--out` writes to the ignored proofs directory. Use explicit `--style legacy` for archived exports. SVG text uses outlines and PDF embeds font subsets. Edit labels and equations in the source. Follow [the proof procedure](docs/review.md) before recording a review.

The fourteen audit observations are inherited. The [new atlas crosswalk](docs/atlas.md) distinguishes observed publication figures from tentative or unavailable matches. Reference artwork stays outside the repository. The [one licensed sample](scenes/rim/reference.md) is a CC0 photograph. [Open work](ROADMAP.md) includes independent transfer, preference and placement checks.

## License and attribution

Project-authored code is available under the [MIT License](LICENSE). Published figures, data and other third-party materials retain their own terms. The [coffee photograph](scenes/rim/reference.md) is by Rachel Michetti, courtesy of Pikolo Espresso Bar, and was dedicated to the public domain under CC0. Cite the original papers when using their results.
