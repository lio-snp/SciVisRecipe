# The reference and the best tested setting

## Reading

Hugo Touvron, Andrea Vedaldi, Matthijs Douze and Hervé Jégou, [Fixing the train-test resolution discrepancy, Fig. 5, p. 6](https://arxiv.org/pdf/1906.06423v4#page=6), [Table 5, p. 12](https://arxiv.org/pdf/1906.06423v4#page=12). Opened as pages and inspected the individual panels on 27 December 2026. Reproduction rights for the authors' artwork have not been established. The public preview below is our own synthetic example.

**Observation.** Two equally scaled plots put a standard protocol beside one with resolution adaptation. A color keeps the training size fixed in both. Each trace has its own black dot at the matched test size and red triangle at the best accuracy. The legend lives below the upper bundle. The external caption carries the left and right assignments. The left panel has many more observations than the table. The y window favors the top of the curves and clips the low ends.

**Interpretation.** Following one color answers two questions. Where would the default put us? How far away is the best setting we actually tried? Removing the dots leaves the first question to a lookup through the legend and ticks. Removing the triangles asks the reader to distinguish very similar heights. A pointwise winner across training sizes answers a different question. Two markers alone cannot show the cost of moving too far.

**Adaptation.** Keep the reference independent of the measured response. Compare its location with every extremum of the same series on an actual numeric axis. Keep each protocol distinct. Give an observation with both roles one compact symbol of its own. Match its size and stroke in the key. Inspect the tightest turn at print size before adding emphasis. A coincidence between series can obscure ownership even when both signs remain visible. Split by series when the assignment matters. Use a table for exact gaps. Decline the comparison if the reference is missing, interpolated, post hoc or incommensurate. Endpoints support a best sampled setting only.

## What the source supports

The local reconstructions use the four training sizes and seven test sizes reported under both protocols in Table 5. The best sampled test size exceeded the training size in all eight series on that common grid. The authors' denser standard curve has a different peak for the smallest model. The adapted protocol also includes test-time augmentation. Its comparison cannot isolate the effect of adaptation. At 224 test pixels, the two reported 77.1% values on the right are equal at the table's precision. One is the best setting for training at 128 and the other is the match for training at 224. This is a collision between different series. A ring can reveal the collision without identifying both owners.

## Try another domain

![Synthetic probe errors in pressure sweeps](probe/figure.png)

Synthetic optical displacement RMSE in nanometers, at 10 °C on the left and 35 °C on the right. An open circle locates each factory setting. A solid diamond locates each smallest observed error. A single open diamond replaces both marks where the two roles coincide. At 10 °C the dashed trace has two minima. At 35 °C its factory setting is also the minimum. See the [working input, counterexample and replay](../../../research/probe-pressure/README.md) and [checkpoint record](../../runs/2026-12-27-02.md). This exercise supports a scoped design choice. It provides no evidence of improved instrument performance or a general library advantage.
