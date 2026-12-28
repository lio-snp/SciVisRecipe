# Choose an opening and its text hierarchy

[Compare the proofs](../stylebook/index.html#scenes) · [Machine-readable views](../knowledge/views.json) · [Group tokens](../knowledge/groups.json)

## Which relationship earns the space?

An opening can introduce an unfamiliar coordinate system, show the task's missing observation, or do neither. A method overview can use the first figure number too. Base the decision on the reader's question. These [exposed exercises](../research/scene-transfer/README.md) are candidates for wide synthetic figures.

| Hold fixed | What changes | Declare in `presentation.observables` | Choice and limit |
| --- | --- | --- | --- |
| One ordered sample stream | Cycle length and same-phase membership | `period_lengths`, `phase_origin` | [Follow a point into the fold](../learning/cases/cycle-fold/review.md). Keep an aligned trace for exact lag lookup. |
| Geometry, appearance and coordinate frame | Supplied and requested directions | `source_orientations`, `requested_orientations` | [Enlarge two requests](../learning/cases/posed-views/review.md). A method explanation may instead follow one ray. |
| Saved and returned feature identities | Spatial support and channel count | `spatial_extents`, `skip_connections`, `channel_counts` | [Compare the retained strip with the decoder stack](../learning/cases/crop-join/review.md). Put per-edge arithmetic in a caption or ledger. Addition requires another representation. |
| A terminal address and the acquisition order | Which positions can reach it, and which route preserves the input | `tap_offsets`, `boundary_rule`, `residual_addition`, `channel_counts` | [Trace a sparse support and a separate worked sum](../research/scene-transfer/causal-path/README.md). Show the repeated module if implementation matters. For a path lookup label individual addresses. |

These declarations describe available quantities. The existing inputs, material, role, placement, evidence and component checks still apply. Free-text search supplies precedents only. The drawing command accepts a single supported view and its matching data. Use a separate output directory. Check the rendering, application limits and external caption before use. Document substitutions for small type, irregular time samples, a changing scene or a different network. Do not carry over a method label that implies training when only a target was simulated.

## Bind a new synthetic example

Start with the reading, then inspect the available evidence. Use `find.py --query` to compare questions before requesting an example. A question alone cannot supply a trajectory or a missing signal. Pass the measured or simulated quantities through the normal task selection process. The following renderers support explicit synthetic constructions only.

| Reader question | Required evidence in the brief | What earns space |
| --- | --- | --- |
| Do equal reports imply equal behavior in silence? | [Matched records](../learning/cases/event-clock/probe/brief.json) with irregular report times, both limits, interior samples and a piecewise linear rule. | Keep a shared clock and scale. Compare an explicit hold with a moving estimate. Leave gaps in a log of isolated values. |
| Can the receiver recover the original amplitude? | [Retained channel](../learning/cases/reverse-coupling/probe/brief.json), both settings as functions of it and the applied order. | Show the branch from the available input twice. Reverse the operation order and check the round trip. A changed pilot invalidates this explanation. |
| Can a saturated response hide a tail? | [Input levels, marginal quantiles and logistic link](../learning/cases/linked-quantiles/probe/brief.json). | Register the levels. Map both tails as well as the median. Samples at one input do not define a path. |
| Does inference invert a sensor? | [Independent observations and shared parameters](../learning/cases/shared-latent/probe/brief.json) for the prior, likelihood and approximate estimator. | Put shared settings outside the repeated pair. Read the dashed path separately. A fixed prior needs different edges. |
| Does a common mixture force identical outcomes? | [Two repeat scopes](../learning/cases/nested-draws/probe/brief.json), counts, one mixture per group, independent assignments given that mixture and one global emission matrix. | Trace the mixture between the boundaries. Only the assignment and observation repeat inside. A group-level assignment changes the model. Keep distribution details in the surrounding text when the question concerns scope. |
| Do the two decision criteria agree? | [Design selections and held-out measurements](../learning/cases/decision-window/probe/brief.json) on the same grid. | Shade the interval on two aligned scales and retain both endpoints. Do not select on evaluation extrema. |

Use a fresh output folder. The example IDs occur in the catalog, never as choices in the input. The same commands work with each brief. Compare the returned composition with the evidence-bound view and read its limits. The bindings use structured fields and explicit arithmetic. They cannot infer missing assumptions from prose.

```sh
p=learning/cases/event-clock/probe
python3 scripts/find.py --task "$p/brief.json" --json
python3 scripts/transfer.py "$p/brief.json" --out "$(mktemp -d)/proof"
python3 scripts/find.py --task "$p/missing.json" --json
```

Inspect the three exports, resolved values and separate caption at single-column width. Check for overlapping event marks, crowding at extreme times or unreadable operands. The state label defaults to Level and can be set with `presentation.samples.state_label`. If there is no supported view, keep the generic plan for reasoning. Do not convert a selection score into permission to draw. See the [timing study](../learning/cases/event-clock/README.md) and [inverse study](../learning/cases/reverse-coupling/README.md) for failed transfers.

## Decide whether the opening earns space

Read the inventory first. A table can answer a lookup. A diagram that already reveals the missing relation can be cited. If the photograph or paired observation is absent, ask what can still be defended. Use a separate conceptual brief for a limiting case. Never turn an illustrative value into a result.

For an eligible claim, make six decisions before drawing.

| Decision | One worked choice | What could change it |
| --- | --- | --- |
| Entry | Locate the front edge of the cup. | Readers familiar with the image may need the trough first. |
| Tension and basis | Equal pixel shifts produce unequal differences in a selected window. Both translations are constructed. | No paired pixels means no measured difference. |
| Main scene | Enlarge the center shifts beside a dominant natural-color sample. | For a neighborhood question, give the surface most of the width. |
| Materials | Use the original RGB crop, a vector magnifier, two residual maps and direct numbers. | A uniform ideal edge needs a diagram. A two-run reversal needs only vector marks. |
| Expansion and compression | Show the pixel consequence. Keep the mean formula in the caption. | For analysis, show both sections with coordinates and units. |
| Transfer | Preserve the connection between object and field, open space around the key and local ownership of readouts. | Record the loss of spatial depth or texture when substituting materials. |

Run `python3 scripts/find.py --task scenes/rim/brief.json --json`. The [brief](../scenes/rim/brief.json) supplies no pattern, version or recipe. Its optional `presentation` describes entry, tension, evidence basis and available material. Specify the local text background (plain or textured), competing density (sparse or dense), semantic ownership and single or double placement. `known` carries familiar details to compress. These declarations come from reading the actual materials.

The selector preserves keep, defer and eligible ranking. For proposals it intersects each precedent with section, width, materials, any evidence restriction, required inputs and the components of **one** eligible candidate. A link to a sketch only describes a device worth inspecting. The source of eligibility is `via`. Returned views are unranked. A matching example cannot authorize sample use. An empty list leaves the base proposal intact. Portfolio planning uses the same function and drops redundant proposals on reuse. Earlier briefs without this opt-in retain their behavior.

The [rim entry point](../scenes/rim/draw.py) dispatches the compatible artists for this case. Compare `--section introduction` with `--section analysis`. The latter reuses the observation in one column with open labels and equal axes. `--section problem_setup` uses the separate [idealization](../scenes/rim/ideal-brief.json). A new paper requires its own data, renderer and review. No story or plate is inferred from a filename.

## Match boundaries to the reading job

| Owner | When to use a boundary | When to leave it open |
| --- | --- | --- |
| Module | Ports terminate at an operation. The name and local rule share a panel. | A short operation between well-separated arrows can stand alone. |
| Formula | A local function needs separation from an enclosing procedure. | A single short fraction in its own module rarely needs a second stroke. |
| Explanation | A bracket gathers several cases or conditions. Keep it off the computational path. | Repeated alignment can already group a list. |
| Emphasis | A side rule signals which readout matters. | A lone finding in clear space may need only weight. |
| Object callout | A tinted patch protects text over texture. A leader ends on one object. | Use proximity where the referent is unique. |
| Variable or state | Use the [node](../stylebook/primitives/node.svg) and incident edges of the graph. | A variable already inside a formula needs no extra node. |

Axis spines delimit coordinates. A crop boundary declares support. Arrowheads, loops and iteration counts belong to the scientific operation. Do not read a dashed stroke as a single universal role. Check [the policy reference](../scenes/rim/reference.md) and the [controlled comparison](../scenes/readout/review.md). Keep page keywords and manuscript captions outside the figure.

## Use the five layers

1. **L1.** Resolve the publication profile, type, math, palette and marks with [style.py](../scripts/style.py). [Spacing](../knowledge/groups.json) is in points. Reserve the external clearance before fixing ports. The full-width default here allows 4 pt on each side of a group. A single column allows 3 pt. Verify actual PDF subsets and SVG outlines in each resolved record.
2. **L2.** [Window](../scripts/windows.py) transforms source pixel centers and extents. [Relief](../scripts/relief.py) projects each sample and checks triangle orientation. [Group](../scripts/groups.py) measures actual text artists with the page font, weight, baseline metrics and math. Choose open, outline, tint, panel, dashed, side or bracket separately from meaning. Its returned bounds locate ports. Group padding stays present in the open control.
3. **L3.** Search `--layer L3 --query embedded-formula`, `condition-bracket`, `texture-callout` or `window-center`. Keep signs and units with the operand. Break a long expression after a named subexpression, e.g. the normalized residual in the [one-column detail](../scenes/readout/detail/figure.pdf). Supply one row per complete mathematical phrase. Measure fractions and scripts again after wrapping. Avoid shrinking to fit.
4. **L4.** Open `--layer L4 --query gallery-pairs` or `field-location`. Follow the applications and check the unchanged object at every location. Color may encode quantity, while highlights in a drawing may simply describe form. Name which is which.
5. **L5.** Search `--layer L5 --query rim@1`, `readout@1` or `seed-crossing@1`. Recipes record the claim, editorial role and limits. The search supplements the historical inventory. Treat old sketches, applications and the new placed proofs as distinct stages of work.

For example, after resolving a page, pass rows with their own text roles. The [working call sites](../scenes/readout/draw.py) also place leaders and compare identical label coordinates.

```python
from scripts.groups import group
from scripts.presentation import lettering

styles = lettering(brief["presentation"])
bounds = group(page, 154, 116, [("Training loss", "panel_title"),
               (r"$L(u)=C+\left(\frac{u-d}{1\,\mathrm{m}}\right)^2$", "formula")],
               meaning="module", appearance=styles["module"],
               formula_appearance=styles["formula"], max_width=115)
```

## Inspect before promotion

Read a placed image before its formula. Identify the object, conflict, dominant scene and secondary evidence. Check whether the material combination preserves the chosen reference's hierarchy. Then trace each value, sample, connector and text owner. Look for a note that resembles an operation, a frame that interrupts a fraction or an unnecessary second border. Compare with open text on the same data. Inspect actual faces and the final width in color and gray. Record whether the style fits the intended reader, what remains a preference and who saw the answer.

The [photo](../scenes/rim/review.md), [objective](../scenes/readout/review.md) and [published pair](../scenes/paired-runs/review.md) have different evidence classes. Their reviews distinguish portable decisions, conditional guidance and local repairs. The [feedback records](../knowledge/feedback.json) add checks without changing scores. The original pilot, these local readings and deterministic replay cannot establish an improvement in reader performance.

## Follow the parent object or the two outputs

When window preprocessing can erase a distinction, keep the parent signal visible. A fixed query can test exact coincidence. Use [the optical detector exercise](../research/scene-transfer/window-collapse/README.md) to compare both readings. Supply the actual windows, statistics and weights before allocating space to an array.

For multiresolution extension, keep the subtraction on the observed grid separate from the sum on the extrapolation grid. [The surface exercise](../research/scene-transfer/nested-forecast/README.md) shows how the component curves sit beside the two enlargements. If the reader needs to reconstruct the final number, compare the [worked example](../learning/cases/nested-forecast/blind/A/figure.pdf). Neither arrangement characterizes every forecasting method.

## Match the scope of the evidence

- When readers need to check whether an estimate recovers **given** observations, [repeat those same observations](../learning/cases/known-sites/README.md) with stable symbols. A marker that changes from filled to open can suggest the input changed. For a shallow strip, compare side by side before trading height for registration. Keep unseen targets out of the comparison.
- When the direction of an edge differs from the direction of an update, [distinguish incidence from computation](../learning/cases/group-update/README.md). Start at the updated object and count each contribution once. If membership alone is known, omit directed topology. Preserve the position of the nonlinearity.

Both records include a fresh synthetic brief, a negative input and a replay through the selection and rendering commands. Their bounds apply to these views only.

### Crossing paths and simultaneous positions

Start with the [encounter](../learning/cases/joint-futures/README.md). For possible directions, place the actors and the fan of paths in one scene. For joint possibilities, keep each supplied pair together and compare alternatives at equal scale. When the reader needs simultaneity, mark the two sampled positions on a common clock. Remove just those marks to check whether timing survives. A shared origin alone supplies neither future observations nor the pairing of two marginal forecasts. The synthetic transfer supports two movers, two or three paired alternatives and an interior sample. Use a separate analysis for closest approach between samples.

### Keep local evidence at the point of use

When a reader asks whether similar activity implies a direct link, keep a short history inside each site. Use one clock and amplitude mapping. Draw only the supplied edges. Without either the trace or the edge, the question changes. For exact time lookup consider aligned rows. The [station example](../learning/cases/site-histories/README.md) binds `local_histories`, `common_clock` and `directed_links` for a five-site junction.

When one quantity controls another, follow an output sample backwards. Does a global statistic supply a coefficient or replace the sample? Keep the retained sample on the direct path and put the controller above the product. The [audio example](../learning/cases/track-gains/README.md) binds `local_waveforms`, `mean_square`, `joint_gains` and `same_track_product`. A shared controller need not use every input for every gain. For waveform mixing, show the actual weighted sum instead.

Both examples require a synthetic, single-column vector brief, the dependence relation, a mechanism explanation and explicit edge types, identities and values. Each extends the eligible typed flow without changing its score. A free-text question supports inspection. Rendering requires a structured brief with enough evidence.

### A moving criterion or a changing support

Ask what stays fixed before borrowing a picture. The two examples below share an eligible operator map. Their evidence contracts differ. They do not change rankings or the academic profile.

- [Fixed bearings](../learning/cases/bearing-gap/README.md). Keep the same directions in view when a minimum advantage changes. Supply unit references, bearings and a cosine lead. A training margin alone does not establish movement or a rejection policy.
- [Survey footprint](../learning/cases/tile-support/README.md). Follow one site through three disjoint reductions. Spatial size and channel count can move in opposite directions. An overlapping kernel changes the footprint. A shape list alone cannot establish it.

Use each linked synthetic brief with `scripts/find.py --task` before `scripts/transfer.py`. Free questions expose unranked precedents for inspection. Only the structured evidence supports the drawings. Preserve the distinction between a retrieved idea and a design that was already in the unaided plan.

### What must stay registered?

For a change of position, keep a reference at each original site only when the alternatives actually have paired coordinates in common units. For a change of membership, keep the queried item and axes fixed. A repeated cell earns space when it identifies a real contributor or exclusion. A link can mean adjacency or displacement. Reserve the arrowhead for the latter and keep alternatives out of a time sequence.

Try [independent perturbations of one star field](../learning/cases/site-offsets/README.md) and [equal counts from different sensor sets](../learning/cases/pooled-support/README.md). These are synthetic single-column applications of an eligible operator map. The first takes two alternative lists of paired offsets. The second takes three corner-anchored rectangular subsets with every repeat included. Use the explicit sample contracts in the linked briefs. A natural-language question opens a collection for inspection. It does not parse coordinates or decide the scientific mapping.

### Follow a site through a change of evidence

Start with the operation a reader could check on the page. These synthetic single-column examples use the existing operator map. The two field examples require both field and vector material. Keep the manuscript caption in the separate text file.

- [Which soil type is nearest?](../learning/cases/two-origins/probe/brief.json) Keep the query, metric and units fixed. Compare replicate means with calibrated descriptors. Check equal axis scales before judging distances. Ties need a separate encoding.
- [Where does a detector read?](../learning/cases/inverse-address/probe/brief.json) Follow the target back to the source by subtracting the forward translation. Then follow the intensity towards the target. This integer example leaves missing reads blank. Fractional sites need an interpolation rule.
- [Which load triggers the alarm?](../learning/cases/registered-fields/probe/brief.json) Keep the plate, holes and pressure scale fixed. Compare the material means with one threshold. A local contour answers a different question.
- [Which references stay separate as nearby sites are combined?](../learning/cases/fixed-references/probe/brief.json) Keep one row per reference and the full site extent. Average the pairwise scores only within adjacent site blocks. If both sets change, [decline the drawing](../learning/cases/fixed-references/probe/missing.json). See the [source and limits](../learning/cases/fixed-references/README.md).

Use the commands above with each linked brief. Each adjacent `selection.json` records the unchanged composition score and the response to a missing input. These are exposed exercises. They provide no estimate of reader performance.
