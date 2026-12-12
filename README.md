# SciVisRecipe

Use [the skill](SKILL.md) to find a relationship missing from a paper, choose how a reader can verify it and produce an editable figure. A section supplies a question. The available objects and evidence determine what can be shown.

## Follow one question from a table to a revised figure

[Can every patch have a neighbor while the landscape is disconnected?](examples/habitat-links/README.md) Follow the decision to add a figure, compare two rendered options and inspect the change after review. The case uses a synthetic spatial network.

## Start with a paper or a single claim

Read the [short draft](portfolio/draft.md), compare the [claim inventory](portfolio/paper.json) with the [decisions](portfolio/decisions.md), then try a different brief. These commands run offline from the repository root with Python 3.11.

```sh
python3 scripts/portfolio.py portfolio/paper.json
python3 scripts/find.py --task evals/tasks/shadow-boundary.json
python3 scripts/find.py --task evals/tasks/sensor-lag.json --json
python3 scripts/find.py --coverage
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

The seven [original seeds](knowledge/recipes.json) remain available. These synthetic constructions exercise the renderer and numerical checks. The original three still have an open style preference issue. Follow each recipe to its sources, caption and review.

| Scientific check | Editable source | Proofs |
| --- | --- | --- |
| [Find the last link between two components](examples/habitat-links/recipe.json) | [Python](examples/habitat-links/draw.py) | [PNG](examples/habitat-links/figure.png) · [PDF](examples/habitat-links/figure.pdf) · [SVG](examples/habitat-links/figure.svg) · [Review](examples/habitat-links/review.md) |
| [Recover subgroup misses from a pooled rate](examples/residual-shell/recipe.json) | [Python](examples/residual-shell/draw.py) | [PNG](examples/residual-shell/figure.png) · [PDF](examples/residual-shell/figure.pdf) · [SVG](examples/residual-shell/figure.svg) · [Review](examples/residual-shell/review.md) |
| [Trace a contraction through an operator](examples/spectral-filter/recipe.json) | [Python](examples/spectral-filter/draw.py) | [PNG](examples/spectral-filter/figure.png) · [PDF](examples/spectral-filter/figure.pdf) · [SVG](examples/spectral-filter/figure.svg) · [Review](examples/spectral-filter/review.md) |
| [Recover a patch after dispatch](examples/patch-router/recipe.json) | [Python](examples/patch-router/draw.py) | [PNG](examples/patch-router/figure.png) · [PDF](examples/patch-router/figure.pdf) · [SVG](examples/patch-router/figure.svg) · [Review](examples/patch-router/review.md) |

## Reproduce and inspect

Retrieval and structural validation use the standard library. Rendering and the full test suite use NumPy and Matplotlib. The reviewed environment used Python 3.11.5, NumPy 1.26.1 and Matplotlib 3.9.2. No network, external artwork or TeX installation is required.

```sh
python3 scripts/validate.py
python3 scripts/evaluate.py
python3 -m unittest discover -s tests -v
proofs=$(mktemp -d)
python3 scripts/render.py all --out "$proofs/legacy"
python3 scripts/render.py all --style editorial --out "$proofs/editorial"
```

Replace `all` with an example ID for a single bundle. Omitting `--out` replaces the legacy exports in place. SVG text uses outlines and PDF embeds font subsets. Edit labels and equations in the source. Follow [the proof procedure](docs/review.md) before recording a review.

The fourteen audit observations are inherited. Four have additional public figure inspections. Third-party artwork stays outside the repository. [Open work](ROADMAP.md) includes independent transfer, preference and placement checks.
