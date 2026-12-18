# Opening and method scenes from unnamed briefs

The [line scanner](causal-path/README.md) extends these examples to a separate method question. Can the last output miss its neighbor even when it has a wide nominal span? Follow the three traces and try the missing-boundary control.

Each row below has a fixed [before and after search log](checks.json). In each folder, `before.json` came from the previous selector on the same `brief.json`. The names of the files and folders do not enter planning. No brief names a paper, recipe or composition. The three exercises are synthetic and were available during integration. Keep them out of future independent evaluations.

| Reader question | Prior proposal and missing alternative | Observable difference in the applied figure |
| --- | --- | --- |
| [Machine vibration](cycle-fold/brief.json) · Which readings accompany sample 52? | Indexed coupling. A sample gallery lacked sample IDs and representations. | [The selected view](cycle-fold/applied/figure.pdf) carries one point from a 96-sample trace onto three folds. Neighbor IDs and previous equal phases moved to the [caption](cycle-fold/applied/caption.txt). |
| [Museum](posed-views/brief.json) · Which orientations are missing? | Sample correspondence. The brief has no indexed value matrix. | [A single brass telescope](posed-views/applied/figure.pdf) appears in 64 thumbnails and two large views. The grid, frusta and target renders use the same coordinates. The [caption](posed-views/applied/caption.txt) gives angular distances instead of implying estimation. |
| [Land cover](crop-join/brief.json) · What survives the border loss? | Typed flow and scale expansion both qualified. Only typed flow supplied both operation and edge primitives. | [Stack heights and split widths](crop-join/applied/figure.pdf) now expose valid extents and concatenation at four levels, from a 444-square input to three scores at each of 260 × 260 positions. The [caption](crop-join/applied/caption.txt) distinguishes the internal crop from the outer margin. |

## Replay from the repository root

Replay preserves historical typography. Reuse the scientific relationship for new work and start the artwork with `python3 scripts/first_draw.py NEW_FOLDER`. Fresh replay receipts identify the historical style in `resolved.json`. The original receipts remain unchanged.

Use the repository rendering environment. The reviewed run used Python 3.11 with Matplotlib 3.9.2, NumPy, Pillow and fontTools on macOS. Only local fonts were used. A substitute face on another machine needs a fresh placement review. Use new output folders to preserve the reviewed proofs.

```sh
export MPLBACKEND=Agg SOURCE_DATE_EPOCH=0
out=$(mktemp -d)
for name in cycle-fold posed-views crop-join
do
    task=research/scene-transfer/$name
    python3 scripts/find.py --task "$task/brief.json" --json > "$out/$name.json"
    python3 scripts/scene.py --replay "$task/brief.json" "$task/data.json" --out "$out/$name"
    python3 learning/cases/$name/draw.py "$out/$name-study"
    python3 learning/cases/$name/draw.py "$out/$name-draft" --draft
done
python3 learning/cases/posed-views/draw.py "$out/plane-review" --reviewed
python3 scripts/find.py --query "Show spatial alignment of the encoder and decoder"
python3 scripts/find.py --layer L5 --query cycle-fold
```

`find.py --query` searches for a relationship and its limits. `find.py --task` ranks eligible general compositions before matching unranked views. `scene.py --replay` accepts a single eligible synthetic view, validates its data and calls the same editable renderer as the study. It writes the CLI decision in `selection.json`, derived coordinates in `resolved.json` and source and output digests in `proof.json`. The external caption is a companion file. The design review concerns the figures and the original `reviewed-caption.txt` of each task. The final captions add the reader's missing checks. The compositor has no general natural language parser or measurement path.

## Data, counterexamples and remaining losses

- **Trace.** For integers 0 through 95, use `0.55 sin(2πt/8) + 0.27 cos(2πt/16) + 0.13 sin(2πt/32) + 0.025 cos(1.6t)` rounded to eight decimals. Block lengths are supplied. There is no period fit. An aligned trace is better for auditing isolated lags. The three folds need equally spaced complete cycles and one phase origin.
- **Exhibit.** A deterministic mesh in [mesh.py](../../learning/cases/posed-views/mesh.py) supplies every view. Replacing the requested orientations with the same direction twice, including a 360° wrap, is rejected. Do not use this path to score a real renderer. A comparison of pose coordinates is still needed to prove the requested view is absent.
- **Map.** The input is an architecture specification. The adapter computes all tensor sizes for four exact halvings, two valid convolutions per level and center-cropped concatenation. Supplying an additive merge stops drawing. A general computation graph can still be appropriate.
- **Evidence.** Removing `time_index`, `target` or `extent` respectively leaves no specialized view, and the drawing command fails before creating a figure. Candidate scores and order were unchanged on all three complete inputs. This test exercises the actual selector, including cases where the view should disappear.
- **Vocabulary.** Each group of six queries tests case changes, a synonym, Chinese wording, a related negative and an intended paraphrase that still misses. Examples such as “Which readings line up at successive revolutions?” lack the explicit relationship terms. Keep these misses visible. Technical matching is separate from scientific relevance.

See the [day ledger](../../learning/runs/2026-12-15-01.md#same-day-extension) for original roles, independent review and use limits.
