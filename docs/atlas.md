# Reference atlas

Start with a relationship the reader needs to see. Follow the figure link to the publication page. The corresponding ID in [the readings](../knowledge/inspections.json) gives the exact version, PDF page, figure number and SHA-256 of the file inspected. Check the version and caption again before adapting a figure. Some PDF viewers ignore page fragments.

## From inspection to a visible decision

Read each source observation alongside the interpretation, the loss from removing detail and the scope of transfer. The publication links remain the source of visual evidence. The [new studies](../stylebook/studies/index.html) contain only original artwork. Use `python3 scripts/find.py --layer atlas --query "signed bars"` to find the applications through what happens in the new drawing.

| Publication figures | What the application borrows and changes |
| --- | --- |
| [Prompt blending 1 and Bi-Bridge 2](../studies/error-geometry/reference.md) | Keyed records replace example images. The expanded quantities become signed gaps that locate points on a common plane. |
| [NESTOR 1 and NeRF 2](../studies/channel-sum/reference.md) | Two source rows meet in an indexed matrix. The computed strip returns to its exact position in the signed map. |
| [Neural ODE 1 and 8](../studies/drainage-ridge/reference.md) | Separate the time coordinate from the state plane. A common cursor exposes the scalar readout that merges two different states. |
| [ViT 1 and NESTOR 1](../studies/dual-head-loss/reference.md) | One crop and the highlighted column anchor a shared vector. A bracket locates every input consumed by the classification loss. |

### Policy representations and competing text scopes

[Chi et al., Fig. 1, PDF p. 1](https://arxiv.org/pdf/2303.04137v5#page=1) · `policy-1`. Follow the dark inner boundary, pale operation and blue alternatives separately in [the visual reading](../scenes/rim/reference.md). Compare the [transferred function](../scenes/readout/review.md) and the [surface key](../scenes/rim/relief.md). The supplied crop was unavailable for comparison. The publication page was inspected directly.

## Choose by question

| Reader question | Compare these approaches | What must stay fixed |
| --- | --- | --- |
| What is the motivating failure? | [Training versus test curves](#resnet) expose a gap. [Alternative endpoints](#bi-bridge) clarify a formulation. [A conceptual landscape](#aapb) connects examples to an intuition. | Separate observations from proposed explanations. |
| Which object survives a change of representation? | [Image patches](#vit) retain their order. [A ship detail](#nerf) retains its physical position. [A digit](#ph) enters two filtrations. | Preserve the correct identity, which can be a token index, physical point or source sample. |
| What does this equation do? | [Adjoint jumps](#ode), [a cumulative cutoff](#conformal) and [matrix sharing](#nestor) bind different terms to events, thresholds or groups. | Locate the exact operator, sign, threshold convention and index set. |
| Which links are real? | [Partially oriented graphs](#backdoor) encode assumptions, [node embeddings](#gcn) show proximity and [attention](#transformer) shows weights. | A common way to draw a link does not give those links the same semantics. |
| What changes across training and deployment? | [A paired score matrix becoming one row](#clip), [parameter transfer](#bert) and [dropout](#dropout) change different objects. | Name what is learned, reused, sampled or recomputed. |
| Where is the trade-off? | [Scaling laws](#kaplan) show fit domains, [EfficientNet](#efficientnet) changes cost measures and [ViT](#vit) adds device constraints. | Keep training cost, deployment speed and memory limits distinct. |
| What is hidden by an aggregate? | [Overlapping data](#clip), [uneven group coverage](#conformal) and [router loads](#nestor) need different denominators. | Show the group weights, evaluation population and source of variation. |

## How to read an entry

The index covers **114 numbered figures in 26 publications** inspected on 12 December 2026. One numbered figure counts once across panels, crops, revisits and applications. The four earlier publication views count inside this total. The 14 records in [the audit register](../knowledge/references.json) remain a separate transcription. Neither a survey mention nor an audit description alone qualifies a figure for this index.

The original 25 linked PDFs were fetched again on the inspection date. The added policy paper matched both the current and versioned PDF downloads. Each file matched its recorded SHA-256. This check verifies document identity only. For a local spot check, run the following from the repository root, replacing `nerf-3` with the required ID. The command reads the public PDF in memory and prints its page link after checking the digest.

```sh
python3 - nerf-3 <<'PY'
import hashlib, json, pathlib, subprocess, sys

entry = json.loads(pathlib.Path("knowledge/inspections.json").read_text())[sys.argv[1]]
pdf = subprocess.check_output(["curl", "-fsSL", "--proto", "=https", "--max-time", "60", entry["source"]])
digest = hashlib.sha256(pdf).hexdigest()
if digest != entry["pdf_sha256"]:
    raise SystemExit("PDF changed. Check its version before reusing this observation.")
print(entry["locator"], entry["source"] + "#page=" + str(entry["pdf_page"]))
PY
```

* **Observed in the publication** — `composition`, `local_detail` and `text` describe the visible arrangement, marks and lettering roles, read with the caption. All entries use actual page renders or figure regions. Font families and point sizes were not measured.
* **Interpretation for a new task** — `role`, `relationship`, `inputs`, `transfer` and `limit` explain a possible use and a boundary. The short transfer notes below are recommendations. They carry no claim that the source authors tested those recommendations.
* **Provenance** — `survey_seed` identifies a specific figure also named in the original survey. Other figures include adjacent results and new publications. `audit_reference` is a crosswalk to an audit description. Raster identity was never established. See [the resolver guide](references.md) for the earlier records and [the adaptation ledger](../knowledge/adaptations.json) for actual recipe decisions.
* **Rights and maturity** — Link only. Third-party artwork is excluded and reuse permission remains unverified. Source inspection establishes neither replication of the underlying science, independent review of a new rendering, owner acceptance nor a measured benefit.

## Audit crosswalk

| Earlier record | Inspected publication figure | Scope |
| --- | --- | --- |
| user-ref-01 | [NESTOR Fig. 4](#nestor) | Candidate only. Later figures also use broken scales, model-size panels and purple stars. Do not claim an exact match. |
| user-ref-02 and user-ref-04 | [NESTOR Figs. 5 and 1](#nestor) | Reopened both recorded figures, including the grouped read operators and the nested column view. |
| user-ref-03 | [NESTOR Fig. 2](#nestor) | The figure number, equations, secondary size labels and equal-loss guides agree with the description. |
| user-ref-05 | [Bi-Bridge Fig. 2](#bi-bridge) | Reopened the forward sequence and reverse network. |
| user-ref-11 | [AAPB Fig. 1](#aapb) | Reopened the example images and conceptual surface. |
| user-ref-06 through 10 and 12 through 14 | No inspected match in this index | Keep the descriptions separate until a publication match or authorized original is inspected. |

## Publication index

Each section contains a direct link to the numbered figure’s PDF page and one transfer decision. Check the full reading for necessary inputs and contraindications. Figure numbers with a decimal retain the original section numbering.

<a id="nestor"></a>

### NESTOR

| Figure and PDF page | Reading ID | Relationship | Transfer to consider |
| --- | --- | --- | --- |
| [Fig. 1, p. 2](https://arxiv.org/pdf/2610.31818v1#page=2) | `nestor-1` | How a selected route becomes a particular attention map | Give the chosen child a stable color and index at each magnification. Keep context branches visible at lower contrast. |
| [Fig. 2, p. 6](https://arxiv.org/pdf/2610.31818v1#page=6) | `nestor-2` | How much compute different fits need at one loss | Make the comparison at constant response and distinguish measured, interpolated and projected coordinates. |
| [Fig. 3, p. 7](https://arxiv.org/pdf/2610.31818v1#page=7) | `nestor-3` | Which domains gain while old performance degrades | Use a common zero within each row and preserve method and replay identity across complementary outcomes. |
| [Fig. 4, p. 8](https://arxiv.org/pdf/2610.31818v1#page=8) | `nestor-4` | How relative loss changes with sequence length at fixed model scale | Identify the shared starting run before comparing diverging training policies. Keep all scale breaks synchronized and visible. |
| [Fig. 5, p. 9](https://arxiv.org/pdf/2610.31818v1#page=9) | `nestor-5` | Which read operators collapse into a shared subspace | Align the outputs and change only the allocation of shared operators. Place each symbolic cost beneath its owner. |
| [Fig. 6, p. 21](https://arxiv.org/pdf/2610.31818v1#page=21) | `nestor-6` | Whether schedules with the same constituents behave differently when reordered | Use a general sweep for orientation and a second view restricted to genuinely matched alternatives. |
| [Fig. 10, p. 28](https://arxiv.org/pdf/2610.31818v1#page=28) | `nestor-10` | Why absolute costs can rise while relative costs fall | Pair a magnitude with its normalized form and mark the boundary between supported lengths and projections. |
| [Fig. 14, p. 33](https://arxiv.org/pdf/2610.31818v1#page=33) | `nestor-14` | How aggregate routing balance can hide individual choices | Line up complementary diagnostics by layer, distinguishing a pooled distribution from per-token summaries. |

<a id="bi-bridge"></a>

### Bi-Bridge

| Figure and PDF page | Reading ID | Relationship | Transfer to consider |
| --- | --- | --- | --- |
| [Fig. 1, p. 1](https://openaccess.thecvf.com/content/CVPR2026/papers/Hua_Bi-Bridge_Bidirectional_Diffusion_Bridges_for_Low-Light_Image_Enhancement_CVPR_2026_paper.pdf#page=1) | `bi-bridge-1` | How the choice of endpoint changes the restoration problem | Hold the example fixed and let a changed endpoint reveal what the method must recover. |
| [Fig. 2, p. 3](https://openaccess.thecvf.com/content/CVPR2026/papers/Hua_Bi-Bridge_Bidirectional_Diffusion_Bridges_for_Low-Light_Image_Enhancement_CVPR_2026_paper.pdf#page=3) | `bi-bridge-2` | How the same scene participates in two stochastic directions | Pair a term with the exact operation it changes. Use a shared state sequence to preserve the identity of the example. |
| [Fig. 4, p. 6](https://openaccess.thecvf.com/content/CVPR2026/papers/Hua_Bi-Bridge_Bidirectional_Diffusion_Bridges_for_Low-Light_Image_Enhancement_CVPR_2026_paper.pdf#page=6) | `bi-bridge-4` | How an enhancement looks across several unpaired datasets | Bind method names locally when the comparator set changes. Preserve the aspect ratio of each group. |
| [Fig. 5, p. 6](https://openaccess.thecvf.com/content/CVPR2026/papers/Hua_Bi-Bridge_Bidirectional_Diffusion_Bridges_for_Low-Light_Image_Enhancement_CVPR_2026_paper.pdf#page=6) | `bi-bridge-5` | How competing metrics respond to a larger sampling budget | Compare methods at the same horizontal coordinate and check whether the two metrics agree before collapsing them. |

<a id="aapb"></a>

### Adaptive Auxiliary Prompt Blending for Target-Faithful Diffusion Generation

| Figure and PDF page | Reading ID | Relationship | Transfer to consider |
| --- | --- | --- | --- |
| [Fig. 1, p. 1](https://arxiv.org/pdf/2603.19158v1#page=1) | `aapb-1` | Why a rare composite concept can be missed between familiar alternatives | Anchor unfamiliar latent locations to concrete examples. Use visually distinct connectors for labels and dynamics. |

<a id="ode"></a>

### Neural Ordinary Differential Equations

| Figure and PDF page | Reading ID | Relationship | Transfer to consider |
| --- | --- | --- | --- |
| [Fig. 1, p. 1](https://arxiv.org/pdf/1806.07366v6#page=1) | `ode-1` | Discrete steps versus continuous depth | Overlay sampled positions on the underlying dynamics while fixing both axes. |
| [Fig. 2, p. 2](https://arxiv.org/pdf/1806.07366v6#page=2) | `ode-2` | Where observations change the backward sensitivity | Align event times across traces and place each gradient at its intervention point. |
| [Fig. 3, p. 4](https://arxiv.org/pdf/1806.07366v6#page=4) | `ode-3` | How evaluation counts relate to accuracy and cost | Hold color meaning fixed across trade-offs and give training history a distinct trace. |
| [Fig. 4, p. 5](https://arxiv.org/pdf/1806.07366v6#page=5) | `ode-4` | How two forms of capacity recover the same target density | Match the shape example to its numeric residual in the same row. |
| [Fig. 5, p. 6](https://arxiv.org/pdf/1806.07366v6#page=6) | `ode-5` | How a distribution changes between noise and a target | Keep samples and analytic density distinct while synchronizing transformation progress. |
| [Fig. 6, p. 7](https://arxiv.org/pdf/1806.07366v6#page=7) | `ode-6` | How irregular observations enter latent prediction | Mirror the time coordinates before and after inference and mark the data cutoff. |
| [Fig. 7, p. 7](https://arxiv.org/pdf/1806.07366v6#page=7) | `ode-7` | How event timing relates to a learned intensity | Place a rug of events under the rate curve so sparse intervals remain visible. |
| [Fig. 8, p. 8](https://arxiv.org/pdf/1806.07366v6#page=8) | `ode-8` | Which extrapolated paths follow the spiral | Use overlapping paths for error and a separate view for the latent explanation. |
| [Fig. 9, p. 8](https://arxiv.org/pdf/1806.07366v6#page=8) | `ode-9` | How orientation changes along one latent coordinate | Reserve one channel for time and another for the parameter sweep. |
| [Fig. 10, p. 19](https://arxiv.org/pdf/1806.07366v6#page=19) | `ode-10` | What denser observations change in reconstruction | Repeat the same symbolic grammar for both orientations and expose the conditioning density. |

<a id="nerf"></a>

### NeRF

| Figure and PDF page | Reading ID | Relationship | Transfer to consider |
| --- | --- | --- | --- |
| [Fig. 1, p. 2](https://arxiv.org/pdf/2003.08934v2#page=2) | `nerf-1` | Predicting new views from many small inputs | Give the test result enough area for viewpoint comparison while compressing acquisition. |
| [Fig. 2, p. 5](https://arxiv.org/pdf/2003.08934v2#page=5) | `nerf-2` | Tracing an individual ray into a loss | Keep ray ID fixed through the change from space to distance to residual. |
| [Fig. 3, p. 6](https://arxiv.org/pdf/2003.08934v2#page=6) | `nerf-3` | How two viewing directions affect color at a fixed surface point | Use independent channels for physical point and direction and repeat both on the field. |
| [Fig. 4, p. 7](https://arxiv.org/pdf/2003.08934v2#page=7) | `nerf-4` | Which details depend on specific representation choices | Select a crop that contains both a high-frequency pattern and a directional highlight. |
| [Fig. 5, p. 11](https://arxiv.org/pdf/2003.08934v2#page=11) | `nerf-5` | How fine geometry and materials survive reconstruction | Choose two distinct stressors within one object and keep the method order fixed. |
| [Fig. 6, p. 12](https://arxiv.org/pdf/2003.08934v2#page=12) | `nerf-6` | How occlusion and thin structures appear in novel images | Pair boundary detail with partially visible background to check both sides of an occlusion. |
| [Fig. 7, p. 18](https://arxiv.org/pdf/2003.08934v2#page=18) | `nerf-7` | Where positional and directional encodings enter | Expose the input dependency of each output by placing branches at their actual layer. |
| [Fig. 8, p. 22](https://arxiv.org/pdf/2003.08934v2#page=22) | `nerf-8` | What near-matching renderings still miss | Use legible scene text as a probe for shear and duplication when textures seem similar. |

<a id="resnet"></a>

### Deep Residual Learning for Image Recognition

| Figure and PDF page | Reading ID | Relationship | Transfer to consider |
| --- | --- | --- | --- |
| [Fig. 1, p. 1](https://arxiv.org/pdf/1512.03385v1#page=1) | `resnet-1` | Where additional depth already hurts training | Show the training split first when distinguishing optimization difficulty from generalization. |
| [Fig. 2, p. 2](https://arxiv.org/pdf/1512.03385v1#page=2) | `resnet-2` | How an unchanged input bypasses two transformations | Place the algebra at the merge and draw the bypass outside the main path. |
| [Fig. 3, p. 4](https://arxiv.org/pdf/1512.03385v1#page=4) | `resnet-3` | What changes between a plain and a residual network | Align resolutions across alternatives and reserve an outside lane for skips. |
| [Fig. 4, p. 5](https://arxiv.org/pdf/1512.03385v1#page=5) | `resnet-4` | Whether the depth ordering depends on shortcuts | Track the reversal for one color pair across both panels. |
| [Fig. 5, p. 6](https://arxiv.org/pdf/1512.03385v1#page=6) | `resnet-5` | How a bottleneck restores dimensionality | Show the changed internal widths inside an unchanged shortcut grammar. |
| [Fig. 6, p. 8](https://arxiv.org/pdf/1512.03385v1#page=8) | `resnet-6` | How training and testing diverge at extreme depth | Reserve a focused comparison for extremes and disclose out-of-range cases. |
| [Fig. 7, p. 8](https://arxiv.org/pdf/1512.03385v1#page=8) | `resnet-7` | Whether weak responses are localized or widespread | Show a permutation alongside the original to separate spikes from distribution shape. |

<a id="gcn"></a>

### Semi-Supervised Classification with Graph Convolutional Networks

| Figure and PDF page | Reading ID | Relationship | Transfer to consider |
| --- | --- | --- | --- |
| [Fig. 1, p. 4](https://arxiv.org/pdf/1609.02907v4#page=4) | `gcn-1` | How features change on a persistent graph | Keep adjacency fixed across layers and isolate the population embedding. |
| [Fig. 2, p. 8](https://arxiv.org/pdf/1609.02907v4#page=8) | `gcn-2` | Where device scaling runs out of memory | Give unavailable measurements a visible reason at their attempted budget. |
| [Fig. 3, p. 12](https://arxiv.org/pdf/1609.02907v4#page=12) | `gcn-3` | What community structure appears before training | Preserve class colors but remove edges when asking what proximity alone reveals. |
| [Fig. 4, p. 13](https://arxiv.org/pdf/1609.02907v4#page=13) | `gcn-4` | How nodes move away from a central band | Keep limits fixed and distinguish supervised nodes from neighbors throughout training. |
| [Fig. 5, p. 14](https://arxiv.org/pdf/1609.02907v4#page=14) | `gcn-5` | How uncertainty changes near a depth failure | Align depth across panels and inspect widening errors alongside the means. |

<a id="transformer"></a>

### Attention Is All You Need

| Figure and PDF page | Reading ID | Relationship | Transfer to consider |
| --- | --- | --- | --- |
| [Fig. 1, p. 3](https://arxiv.org/pdf/1706.03762v7#page=3) | `transformer-1` | Where encoder information crosses into decoding | Reuse colors for recurring operations and give the unique cross-stack path a clear lane. |
| [Fig. 2, p. 4](https://arxiv.org/pdf/1706.03762v7#page=4) | `transformer-2` | How a single attention operator becomes a bank | Match ports by symbol rather than horizontal location when collapsing the operator. |
| [Fig. 3, p. 13](https://arxiv.org/pdf/1706.03762v7#page=13) | `transformer-3` | How one token attends across a clause | Expose only the selected query while retaining intermediate tokens for distance context. |
| [Fig. 4, p. 14](https://arxiv.org/pdf/1706.03762v7#page=14) | `transformer-4` | How a particular pronoun distributes attention | Repeat the sentence geometry and explicitly identify the changed head set in the detail. |
| [Fig. 5, p. 15](https://arxiv.org/pdf/1706.03762v7#page=15) | `transformer-5` | How full attention patterns differ across heads | Compare complete relation patterns under a common intensity scale without superimposing edges. |

<a id="efficientnet"></a>

### EfficientNet

| Figure and PDF page | Reading ID | Relationship | Transfer to consider |
| --- | --- | --- | --- |
| [Fig. 1, p. 1](https://arxiv.org/pdf/1905.11946v5#page=1) | `efficientnet-1` | Where a model family sits among different parameter budgets | Show individually identified competitors alongside a scaled family, retaining exact numbers in a table when readable. |
| [Fig. 2, p. 2](https://arxiv.org/pdf/1905.11946v5#page=2) | `efficientnet-2` | Which tensor dimension each scaling rule changes | Vary one physical feature at a time and retain stage colors in the combined case. |
| [Fig. 3, p. 4](https://arxiv.org/pdf/1905.11946v5#page=4) | `efficientnet-3` | When one-dimensional scaling has diminishing returns | Write the control variable on the curve when the horizontal axis measures its cost. |
| [Fig. 4, p. 4](https://arxiv.org/pdf/1905.11946v5#page=4) | `efficientnet-4` | How the starting architecture changes the return to width | Encode fixed combinations in the legend and reserve the axis for realized cost. |
| [Fig. 5, p. 6](https://arxiv.org/pdf/1905.11946v5#page=6) | `efficientnet-5` | What happens to the comparison under operation budgets | Pair cost views by model ID and update embedded numbers and comparison membership. |
| [Fig. 6, p. 7](https://arxiv.org/pdf/1905.11946v5#page=7) | `efficientnet-6` | Whether a resource advantage recurs across datasets | Keep irregularities in the focal series and make competitors traceable across tasks. |
| [Fig. 7, p. 8](https://arxiv.org/pdf/1905.11946v5#page=8) | `efficientnet-7` | Where variant activation maps concentrate | Include the untouched input before comparing spatial support. |
| [Fig. 8, p. 8](https://arxiv.org/pdf/1905.11946v5#page=8) | `efficientnet-8` | How compound scaling differs from single-axis controls | Show strategy-level trade-offs and keep individual evaluated points visible. |

<a id="vit"></a>

### An Image is Worth 16x16 Words

| Figure and PDF page | Reading ID | Relationship | Transfer to consider |
| --- | --- | --- | --- |
| [Fig. 1, p. 3](https://arxiv.org/pdf/2010.11929v2#page=3) | `vit-1` | How an image becomes an ordered token sequence | Repeat actual patches and index them so a reader can check the reshape. Mark added tokens separately. |
| [Fig. 3, p. 7](https://arxiv.org/pdf/2010.11929v2#page=7) | `vit-3` | Which model variants fall inside a comparison range | Contrast individual settings with a clearly defined envelope of competing configurations. |
| [Fig. 4, p. 7](https://arxiv.org/pdf/2010.11929v2#page=7) | `vit-4` | Where gains flatten as the pretraining sample count grows | Use a within-source sweep to distinguish sample quantity from the categorical source comparison. |
| [Fig. 5, p. 7](https://arxiv.org/pdf/2010.11929v2#page=7) | `vit-5` | Whether family placement persists under another evaluation target | Keep identical marks while changing only the score definition, making disappearance of gaps visible. |
| [Fig. 6, p. 8](https://arxiv.org/pdf/2010.11929v2#page=8) | `vit-6` | Which regions receive attention from the output token | Use darkness for a derived mask only when the unmodified image remains adjacent. |
| [Fig. 7, p. 9](https://arxiv.org/pdf/2010.11929v2#page=9) | `vit-7` | How filters, position and attention range differ as probes | Give different representations different geometries and put the model variant on each. |
| [Fig. 9, p. 17](https://arxiv.org/pdf/2010.11929v2#page=17) | `vit-9` | How a tuning choice changes an apparent head comparison | Place a retuned control beside the original pairing to expose sensitivity to a nuisance factor. |
| [Fig. 10, p. 18](https://arxiv.org/pdf/2010.11929v2#page=18) | `vit-10` | Which position patterns survive training changes | Align query locations between runs and keep the signed scale fixed. |
| [Fig. 11, p. 18](https://arxiv.org/pdf/2010.11929v2#page=18) | `vit-11` | Where attention distances vary most across heads | Show dispersion across heads before summarizing across depth. |
| [Fig. 12, p. 19](https://arxiv.org/pdf/2010.11929v2#page=19) | `vit-12` | How raising input size affects throughput and memory feasibility | Report realized speed adjacent to a capacity constraint at the same resolutions. |
| [Fig. 13, p. 20](https://arxiv.org/pdf/2010.11929v2#page=20) | `vit-13` | Why operation count and device speed rank models differently | Link directly labeled points across changed cost coordinates and mark which direction is preferable. |
| [Fig. 14, p. 21](https://arxiv.org/pdf/2010.11929v2#page=21) | `vit-14` | Whether highlighted regions recur outside a few selected images | Provide an addressable contact sheet for checking selection breadth, with separate larger examples for detail. |

<a id="clip"></a>

### Learning Transferable Visual Models From Natural Language Supervision

| Figure and PDF page | Reading ID | Relationship | Transfer to consider |
| --- | --- | --- | --- |
| [Fig. 1, p. 2](https://arxiv.org/pdf/2103.00020v1#page=2) | `clip-1` | How training pairs turn into a classifier | Use matrix geometry to expose what changes when a paired batch becomes one query against a vocabulary. |
| [Fig. 5, p. 8](https://arxiv.org/pdf/2103.00020v1#page=8) | `clip-5` | Which datasets reverse the average advantage | Sort differences while preserving names and both signs. Let the largest failures stay visible. |
| [Fig. 7, p. 10](https://arxiv.org/pdf/2103.00020v1#page=10) | `clip-7` | How many labeled examples approximate a reference score | Show both mean and median beside the full skewed distribution and flag unsupported budgets. |
| [Fig. 8, p. 10](https://arxiv.org/pdf/2103.00020v1#page=10) | `clip-8` | How correlation can coexist with a systematic gap | Draw the identity line independently of the fitted trend so the gap has a visible reference. |
| [Fig. 17, p. 19](https://arxiv.org/pdf/2103.00020v1#page=19) | `clip-17` | Why a subgroup difference may have little aggregate impact | Pair subgroup contrast with its weighted effect on the full evaluation and keep the denominators visible. |

<a id="kaplan"></a>

### Scaling Laws for Neural Language Models

| Figure and PDF page | Reading ID | Relationship | Transfer to consider |
| --- | --- | --- | --- |
| [Fig. 1, p. 3](https://arxiv.org/pdf/2001.08361v1#page=3) | `kaplan-1` | How one loss relates to three resource measures | Show the raw family behind a frontier and keep the definition of each resource visible. |

<a id="ph"></a>

### Noise robustness of persistent homology on greyscale images, across filtrations and signatures

| Figure and PDF page | Reading ID | Relationship | Transfer to consider |
| --- | --- | --- | --- |
| [Fig. 1, p. 2](https://arxiv.org/pdf/2108.07008v2#page=2) | `ph-1` | How one digit can produce different persistence signatures | Retain a recognizable sample while explicitly separating construction of the filtration from compression of its diagram. |
| [Fig. 2, p. 4](https://arxiv.org/pdf/2108.07008v2#page=4) | `ph-2` | When an enclosed cell appears and fills | Derive every mask from the same grid and track an interior feature through birth and death. |

<a id="backdoor"></a>

### A generalized back-door criterion

| Figure and PDF page | Reading ID | Relationship | Transfer to consider |
| --- | --- | --- | --- |
| [Fig. 1, p. 7](https://arxiv.org/pdf/1307.5636v3#page=7) | `backdoor-1` | Which surrounding paths support a visible directed edge | Hold the target edge fixed while varying the surrounding witness. Give arrowheads sufficient separation from node outlines. |
| [Fig. 2, p. 13](https://arxiv.org/pdf/1307.5636v3#page=13) | `backdoor-2` | How a branch differs from an additional route into the outcome | Keep common roles in common positions and label changed nodes explicitly. |
| [Fig. 3, p. 14](https://arxiv.org/pdf/1307.5636v3#page=14) | `backdoor-3` | How a changed middle path alters a graph comparison | Preserve all unchanged positions and widen only the path requiring an additional vertex. |
| [Fig. 4, p. 16](https://arxiv.org/pdf/1307.5636v3#page=16) | `backdoor-4` | How to distinguish a hidden cause from observed vertices | Use one deliberate departure from the node shape convention and explain its meaning where the figure is read. |
| [Fig. 5, p. 17](https://arxiv.org/pdf/1307.5636v3#page=17) | `backdoor-5` | Which orientations are resolved in a possible member graph | Hold positions and unaffected bends fixed so changes in endpoints carry the inference. |

<a id="conformal"></a>

### A Gentle Introduction to Conformal Prediction and Distribution-Free Uncertainty Quantification

| Figure and PDF page | Reading ID | Relationship | Transfer to consider |
| --- | --- | --- | --- |
| [Fig. 1, p. 4](https://arxiv.org/pdf/2107.07511v6#page=4) | `conformal-1` | How the predicted label set changes with ambiguity | Keep truth identity distinct from predicted rank and show the full set for each example. |
| [Fig. 2, p. 4](https://arxiv.org/pdf/2107.07511v6#page=4) | `conformal-2` | How holdout scores become a prediction set | Match each visual operation to its implementation and explicitly transform the threshold between spaces. |
| [Fig. 4, p. 7](https://arxiv.org/pdf/2107.07511v6#page=7) | `conformal-4` | Where a cumulative score crosses a cutoff | Trace one category across both forms and explicitly show whether the crossing item is included. |
| [Fig. 6, p. 8](https://arxiv.org/pdf/2107.07511v6#page=8) | `conformal-6` | How a scalar correction changes both ends of an interval | Draw the correction along the response axis at fixed x, matching its sign at each end. |
| [Fig. 10, p. 13](https://arxiv.org/pdf/2107.07511v6#page=13) | `conformal-10` | What a marginal average hides about errors | Link local misses to the aggregate using explicit weights and allow group and continuous views to answer different questions. |
| [Fig. 11, p. 15](https://arxiv.org/pdf/2107.07511v6#page=15) | `conformal-11` | Why nominal coverage can coexist with spread over calibration samples | Put the nominal value on the same axis as repeated-sample variability and name the changing sample size. |
| [Fig. 15, p. 24](https://arxiv.org/pdf/2107.07511v6#page=24) | `conformal-15` | How a long coverage trace relates to short-term interval behavior | Pair a drift diagnostic with a specified slice of the actual output and identify which method generated it. |
| [Fig. 25, p. 49](https://arxiv.org/pdf/2107.07511v6#page=49) | `conformal-25` | How validation size adds sampling variation | Make the fixed and varied denominators explicit when adapting a preceding distribution figure. |

<a id="gan"></a>

### Generative Adversarial Nets

| Figure and PDF page | Reading ID | Relationship | Transfer to consider |
| --- | --- | --- | --- |
| [Fig. 1, p. 3](https://arxiv.org/pdf/1406.2661v1#page=3) | `gan-1` | How changing a discriminator differs from moving generated mass toward the target | Freeze the untouched quantity across adjacent views. Show the underlying map under the density so the reader can see why mass shifts. |
| [Fig. 2, p. 6](https://arxiv.org/pdf/1406.2661v1#page=6) | `gan-2` | How a generated case compares with its retrieved training neighbor | Reserve a bounded reference column and identify its query explicitly. Keep small tiles aligned and use a consistent crop within each comparison. |

<a id="unet"></a>

### U-Net: Convolutional Networks for Biomedical Image Segmentation

| Figure and PDF page | Reading ID | Relationship | Transfer to consider |
| --- | --- | --- | --- |
| [Fig. 1, p. 2](https://arxiv.org/pdf/1505.04597v1#page=2) | `unet-1` | How details from an encoder reach the decoder after spatial contraction | Align paired scale levels to expose the skip paths. Separate spatial extent from channel count and give copied features their own visual treatment at concatenation. |
| [Fig. 2, p. 3](https://arxiv.org/pdf/1505.04597v1#page=3) | `unet-2` | Which surrounding context is required to predict a valid output tile | Repeat nested extents on both sides of a transformation. Label which area contributes context and which is retained as output. |
| [Fig. 3, p. 5](https://arxiv.org/pdf/1505.04597v1#page=5) | `unet-3` | Why the narrow spaces between neighboring instances receive distinct training weight | Use the same field of view to follow one contact boundary across categorical and scalar maps. Give only the continuous quantity a scale bar. |

<a id="dcgan"></a>

### Unsupervised Representation Learning with Deep Convolutional Generative Adversarial Networks

| Figure and PDF page | Reading ID | Relationship | Transfer to consider |
| --- | --- | --- | --- |
| [Fig. 1, p. 4](https://arxiv.org/pdf/1511.06434v2#page=4) | `dcgan-1` | How a latent vector becomes a spatial output while depth decreases | Use separate spatial axes and channel brackets so the reader can trace expansion and contraction at the same time. |
| [Fig. 5, p. 9](https://arxiv.org/pdf/1511.06434v2#page=9) | `dcgan-5` | How local response visualizations differ between random and trained filters | Place the random control next to learned responses and keep the extraction pipeline identical. Show enough patches to expose within-condition variation. |
| [Fig. 6, p. 9](https://arxiv.org/pdf/1511.06434v2#page=9) | `dcgan-6` | Which image details change after removing a selected filter group | Lock the sampled input per column and keep enough background to detect changes beyond the target object. |

<a id="ddpm"></a>

### Denoising Diffusion Probabilistic Models

| Figure and PDF page | Reading ID | Relationship | Transfer to consider |
| --- | --- | --- | --- |
| [Fig. 2, p. 2](https://arxiv.org/pdf/2006.11239v2#page=2) | `ddpm-2` | How two opposing conditional transitions connect one adjacent pair of noisy states | Expand only one adjacent step. Bind each law to its own arrow and use endpoint samples to explain the direction of time. |
| [Fig. 10, p. 16](https://arxiv.org/pdf/2006.11239v2#page=16) | `ddpm-10` | When two sample-quality metrics change most rapidly during reverse sampling | Align progress coordinates across metrics with different units. Mark evaluation points so a reader can compare the timing of rapid change. |

<a id="dropout"></a>

### Dropout: A Simple Way to Prevent Neural Networks from Overfitting

| Figure and PDF page | Reading ID | Relationship | Transfer to consider |
| --- | --- | --- | --- |
| [Fig. 1, p. 2](https://jmlr.org/papers/volume15/srivastava14a/srivastava14a.pdf#page=2) | `dropout-1` | Which directed connections disappear when a subset of units is omitted | Hold the layout fixed when a mask changes. Leave a visible mark at every excluded position so the reader can distinguish removal from relayout. |
| [Fig. 2, p. 3](https://jmlr.org/papers/volume15/srivastava14a/srivastava14a.pdf#page=3) | `dropout-2` | How a probability of unit retention translates into an outgoing weight factor at test time | Distinguish a node condition from an edge coefficient. Repeat the local neighborhood unchanged so that the rescaling is the only algebraic difference. |

<a id="bert"></a>

### BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding

| Figure and PDF page | Reading ID | Relationship | Transfer to consider |
| --- | --- | --- | --- |
| [Fig. 1, p. 3](https://arxiv.org/pdf/1810.04805v2#page=3) | `bert-1` | Which parts survive transfer to downstream tasks | Reserve separate directions for parameter transfer and within-model computation. Expose one downstream case in full. |
| [Fig. 2, p. 5](https://arxiv.org/pdf/1810.04805v2#page=5) | `bert-2` | Which terms sum into the representation at one token | Repeat a local operator at each aligned position so a reader can reconstruct one column without a legend. |
| [Fig. 3, p. 13](https://arxiv.org/pdf/1810.04805v2#page=13) | `bert-3` | Where future and past context enter the representation | Keep a short common sequence and change the legal paths. Allocate extra width to genuinely distinct branches. |
| [Fig. 4, p. 15](https://arxiv.org/pdf/1810.04805v2#page=15) | `bert-4` | How input grouping and prediction granularity vary with a shared architecture | Hold the interior constant and compare both boundaries to expose how an interface changes. |
| [Fig. 5, p. 16](https://arxiv.org/pdf/1810.04805v2#page=16) | `bert-5` | How downstream accuracy changes with pretraining progress for two objectives | Mark the sampled checkpoints with shape and position a shared key away from both paths. |

<a id="word2vec"></a>

### Efficient Estimation of Word Representations in Vector Space

| Figure and PDF page | Reading ID | Relationship | Transfer to consider |
| --- | --- | --- | --- |
| [Fig. 1, p. 5](https://arxiv.org/pdf/1301.3781v3#page=5) | `word2vec-1` | Which word is supplied and which positions are predicted | Reverse the relation while keeping port order and the central token aligned. Give the aggregation operation its own label. |

<a id="sbert"></a>

### Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks

| Figure and PDF page | Reading ID | Relationship | Transfer to consider |
| --- | --- | --- | --- |
| [Fig. 1, p. 3](https://arxiv.org/pdf/1908.10084v1#page=3) | `sbert-1` | How two sentence vectors form a classification input | Keep the pooled operands legible up to the merge. State parameter tying separately from equality of the branch layouts. |
| [Fig. 2, p. 3](https://arxiv.org/pdf/1908.10084v1#page=3) | `sbert-2` | Where a scalar score replaces a classification head | Use an aligned neighboring figure when the same intermediate vectors feed a different terminal calculation. |

<a id="t5"></a>

### Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer

| Figure and PDF page | Reading ID | Relationship | Transfer to consider |
| --- | --- | --- | --- |
| [Fig. 2, p. 13](https://arxiv.org/pdf/1910.10683v4#page=13) | `t5-2` | How removed spans become reconstruction targets | Preserve a complete example through the edit. Let shared symbols recover correspondence after the text reflows. |
| [Fig. 3, p. 16](https://arxiv.org/pdf/1910.10683v4#page=16) | `t5-3` | Which input positions an output may access under each rule | Keep a shared array orientation and compare the same row across conditions. Explicitly state which fill means permitted. |

<a id="gpt3"></a>

### Language Models are Few-Shot Learners

| Figure and PDF page | Reading ID | Relationship | Transfer to consider |
| --- | --- | --- | --- |
| [Fig. 2.1, p. 7](https://arxiv.org/pdf/2005.14165v4#page=7) | `gpt3-2-1` | Where examples enter a prompt or a parameter update | Reuse the final query across conditions and reserve a separate visual operation for persistent parameter changes. |
| [Fig. 3.4, p. 15](https://arxiv.org/pdf/2005.14165v4#page=15) | `gpt3-3-4` | How translation direction and language pair interact with model size | Assign one channel to each comparison dimension and order the legend in paired rows. Keep actual model sizes at their true scale. |
