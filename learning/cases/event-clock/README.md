# What happens while nobody observes the state?

[Source, Fig. 1, PDF p. 1](https://arxiv.org/pdf/1907.03907v1#page=1) · [Paper roles](../../runs/2026-12-19-reading.md) · [Synthetic inputs](data.json) · [New application and commands](probe/README.md) · [Review receipts](study.json)

## Read first across time, then down an event

Rubanova, Chen and Duvenaud put four narrow examples beside their introduction. Dashed lines align uneven observation times. A single horizontal reference appears in the decay row. The caption identifies colors as coordinates of one hidden state and allows an undefined state between ordinary recurrent updates. The scheme alone cannot establish that an unobserved path exists. The paper uses model assumptions to supply it. Equation and algorithm details follow later.

The opening earns this space because two clocks coexist. A gap allows autonomous evolution. An observation can change what happens next at the same instant. Removing the longest gap conceals the former. Removing the shared timing cues conceals the latter. My first instinct was to distinguish every before and after value. The paper can make the distinction with far fewer marks. In a narrow opening where shape is sufficient I would keep the original. For a magnitude comparison use common limits and an explicit scale.

## What was actually drawn

The construction is deterministic. Over each interval use the fixed initial or reset vector in data.json. Hold it, decay it exponentially or advance it by the increment of the specified smooth function. For the uninterrupted flow always start at time zero. No fit, stochastic sampling or accuracy comparison took place.

| Stage | First | Second | Third |
| --- | --- | --- | --- |
| A | **Two pairs on common scales** | One stack with shorter jumps | Separate coordinates at the cost of narrow time axes |
| B | Pre-search stack | **Paired paths with separate limits** | A column per component and repeated event markers |
| C | **Four illustrative strips** | Aligned quantitative axes and explicit limits | Group by component and compare four overlapping models |

A's first stacked key covered part of a name. B's split coordinate ticks ran together. Both were repaired before selection. C's time label initially touched the bottom frame of the third alternative. C1 uses Times New Roman to approximate the Nimbus Roman type identified in the original figure. Its blue, orange and green are approximations. Row-local scales make C1 a shape comparison only. Relative timing and types of changes survive. Crossings in the new paths obscure some of the resets.

B requested E20 (translated digits) and E15 (matched predictive bands). Their visual releases support neighboring matched comparisons and repeated time anchors. Both used point symbols for other purposes. The hollow incoming and solid outgoing convention is a new proposal. E09 offered only the relation between observed and inferred views. E12 needs a scheduled exposure with a recovery interval. Neither led the composition. A independently made the same two pairs as B. B had already proposed a single stack. No evidence of unique layout discovery.

## Independent reading and correction

The unprimed reader saw B, A, C1 and the source in that order, and preferred A for tracing a coordinate across models. Vertical strokes can imply intermediate states. B helps when the reader needs the two limits but the endpoints can overlap. The reader retained A after the caption. The original’s rising and resetting example may look universal. That objection limits what deserves copying.

B's isolated lower pair preserves motion versus reset. Mask it and only hold versus decay remains. At 8.1 the second hybrid coordinate moves from about 1.07 to 0.72 while the uninterrupted solution stays near −0.455. The crop alone lacks the numerical scale. This check used the supplied function. A synthetic sensor can use the same timing principle only if there is evidence about the intervening state. [Remove that evidence](probe/missing.json) and leave the gap unconnected.

Status is a locally reviewed candidate. New binding and illustration tested on a tank simulator. No human review, print proof, causal effect of retrieval or general validation.
