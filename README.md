# SciVisRecipe

Start with a scientific relationship the reader cannot see. Follow [SKILL.md](SKILL.md) from source inspection to a reviewed, editable figure.

## Motivation · why a pooled rate can hide misses

[![Two synthetic forecast errors linked to a shared residual disk and a count-weighted inset](examples/residual-shell/figure.png)](examples/residual-shell/figure.pdf)

**Constructed example.** Of 100 cases, 90 fall inside the unit disk. Only five of the ten cases assigned to the rare regime do. Each open diamond on a leader corresponds to the same error pair as its forecast trace. Enlarging the radius by 15% adds 32.25% area in this plane.

[Recipe and caption](examples/residual-shell/recipe.json) · [Editable source](examples/residual-shell/draw.py) · [PDF](examples/residual-shell/figure.pdf) · [SVG](examples/residual-shell/figure.svg) · [Review](examples/residual-shell/review.md)

## Mathematical mechanism · one component contracts

[![An operator maps the unit circle to an ellipse and preserves the projection onto u](examples/spectral-filter/figure.png)](examples/spectral-filter/figure.pdf)

A constructed operator leaves the first coefficient at 0.8 and takes the second from 0.6 to 0.15. Follow the highlighted diagonal entry to the bars and the projection on the ellipse.

[Recipe and caption](examples/spectral-filter/recipe.json) · [Editable source](examples/spectral-filter/draw.py) · [PDF](examples/spectral-filter/figure.pdf) · [SVG](examples/spectral-filter/figure.svg) · [Review](examples/spectral-filter/review.md)

## Architecture · one patch through a hard gate

[![A synthetic mountain image is split into patches, routed by mean intensity and reassembled](examples/patch-router/figure.png)](examples/patch-router/figure.pdf)

The highlighted patch has mean 0.5625. Its sixteen pixels go to the high branch and return to row 2, column 3. The entire example uses one synthetic image and deterministic operations.

[Recipe and caption](examples/patch-router/recipe.json) · [Editable source](examples/patch-router/draw.py) · [PDF](examples/patch-router/figure.pdf) · [SVG](examples/patch-router/figure.svg) · [Review](examples/patch-router/review.md)

## Reproduce and inspect

Run from the repository root. Retrieval and structural validation use the Python 3 standard library.

```sh
python3 scripts/find.py --position introduction --role expose_failure
python3 scripts/find.py --reference user-ref-11
python3 scripts/validate.py
```

Rendering and the numerical tests use NumPy and Matplotlib. The reviewed environment had Python 3.11.5, NumPy 1.26.1 and Matplotlib 3.9.2. No network, external artwork, TeX or separately installed agent skill is needed to rebuild the examples.

```sh
proofs=$(mktemp -d)
python3 scripts/render.py all --out "$proofs"
python3 -m unittest discover -s tests -v
```

Replace `all` with a directory name to rebuild one example. Omitting `--out` replaces the exports in the example directories. Edit labels and formulas in Python. The PDF embeds font subsets and the SVG uses outlines for reliable equation placement. See [the proof procedure](docs/review.md) for size checks, variants and provenance.

## Evidence and scope

The seven [seed recipes](knowledge/recipes.json) remain available alongside three locally reviewed constructions. [Search and portfolio guidance](docs/survey.md) connects them to [design profiles](docs/design.md), [reference observations](knowledge/references.json) and [feedback](knowledge/feedback.json). The fourteen audit observations are transcriptions. Four have additional public figure inspections. No third-party figures are bundled.

The seed was reconstructed from prior design work. These examples show how to draw three relationships. Owner acceptance and a controlled [effectiveness evaluation](evals/pilot.md) remain open. See [roadmap](ROADMAP.md).
