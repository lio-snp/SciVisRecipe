# Does a run change the ranking?

[Open the paired observations](figure.pdf) · [SVG](figure.svg) · [Data](data.csv) · [Drawing](draw.py) · [Resolved faces](resolved.json)

![Matched loss points, storage and forward cost for four paired configurations](figure.png)

## A secondary analysis of published research

On 2026-12-12 the agent inspected Chu, Pai and Ma, [Nested Sparsity for Scalable Pretraining and Continual Learning, v1, Table 4, p. 24](https://arxiv.org/pdf/2610.31818v1#page=24) as an image, checked the surrounding ablation description on p. 22 and [Figure 2 on p. 6](https://arxiv.org/pdf/2610.31818v1#page=6). The source PDF had SHA-256 `bbcf944c6a1d010a89336e78fee1dc7eaea2e928ed0190e4efca170a198f4651`. Only numerical facts were transcribed. No source artwork or reuse permission is included.

**Paper caption.** Held-out loss for the four 200M active parameter configurations with both seeds reported in Table 4. Rows 2–4 and 7 report a single run. Row 5 uses the single-column NESTOR experts at baseline width. Row 6 ties experts across columns with an earlier active-column schedule. Stored counts include inactive parameters. Forward FLOPs per token are relative to the dense model at sequence length 4096. Each connector joins the same configuration at two seeds. Differences use published precision. Two seeds cannot establish uncertainty or a causal effect of routing.

## Decision and recipe

The [brief](brief.json) asks a different question from Figure 2's scaling fits. Table 4 suffices for a single value. A supplemental sensitivity note needs cross-row alignment and the sign of each within-row change. Use the [returned candidates](selection.json) to compare a quality versus cost frontier with a metric profile. A frontier could show the storage tradeoff, but it would obscure seed correspondence. Select the latter and keep costs in their own columns. Preserve the resource mismatch.

Transfer the aligned read/write rows of [Figure 5, p. 9](https://arxiv.org/pdf/2610.31818v1#page=9) to matched endpoints, and the redundant marker shapes of Figure 2 to seed identity. Transfer neither the original predictor semantics nor a fitted curve. Use L2 dotplot, L3 contrast and paired-subjects, L4 metric-profile. An unheaded segment means identity. Keep order fixed by table row. Only the same evaluation, token count and active size can share these axes. For many seeds replace pairs with distributions and disclose sample sizes. If only one seed survives, return to a lookup table.

## Evidence and review

* Scientific fidelity and argument. Row 6 has 0.001 lower loss than row 1 on seed 42, then 0.011 higher on seed 43. Rows 1 and 5 tie at 3.113 on seed 43 at printed precision. These are descriptive observations on existing training runs.
* View and compression. Four pairs preserve sign, relative movement and costs. Storing the detailed schedules in the caption frees space for values. The raw table remains necessary for single runs.
* Text and formula. Use regular Times New Roman for table navigation with STIX MathText for the signed difference. The first proof made 0.001 hard to resolve. Place the exact values on the outer sides of each pair. Use this repair when order changes near the display resolution.
* Placement. The author opened the 504 × 167 pt PDF at 144 dpi, grayscale at 96 dpi, SVG and PNG at 672 px. No clipping or marker collisions were visible. A second agent checked the source table, eight values, resource columns, deltas, signs, tie and marker identities on color and gray proofs. No physical print check.
* Preference. Direct labels avoid repeating the paper caption. The owner has not rated this design. This independent screen check provides no blind comparison, author approval, replication of model training or private manuscript acceptance.

Run from the repository root with `python3 scripts/find.py --task research/seed-sensitivity/brief.json --json` and `python3 research/seed-sensitivity/draw.py`. The latter regenerates the adjacent files. Review any change of face or metric before use.
