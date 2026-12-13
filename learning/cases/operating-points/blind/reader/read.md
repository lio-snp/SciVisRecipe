# Independent reading

I read only `packet/problem.md` and `packet/synthetic.csv`. I saw 12 synthetic summaries for two methods, seven coverage levels in A and five in B. I saw no candidate artwork.

**Use a figure.** Readers need to follow risk as coverage grows and compare the methods at each observed coverage. A neighboring table can supply exact values. Prose alone would hide how the gap changes.

In both populations, errors among accepted inputs rise for both methods, most sharply in the last five percentage points of coverage. Joint has lower reported risk at every sampled coverage below 100%. The gap varies. In A it peaks at 0.48 percentage points at 90% coverage. In B it narrows from 0.28 points at 80% to 0.19 at 90%, then widens to 0.29 at 95%. At full acceptance the reported risks coincide within each population, at 6.82% in A and 3.56% in B.

**Prioritize the within-population comparison.** In the available width, place A and B side by side. Plot selective risk (%) against coverage (%) with markers at measured levels and thin connecting lines. Keep scales consistent and leave B blank below 80%. Make the small vertical separations legible at print size and explicitly label each shared endpoint so one marker cannot hide the tie. If the gaps are hard to resolve, put the largest observed gap in each population in the caption.

Equal coverage can select different inputs. These summaries cannot establish a benefit on the same cases, identical predictions at full acceptance, statistical significance, or behavior between sampled levels. The observations describe this synthetic example only.
