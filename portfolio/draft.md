# Sparse pooling on a sensor network

This is a fictional methods note for testing figure planning. There is no deployment or measured performance claim.

## Problem

A single reading can influence more than one pooled value. In our constructed network, three sensors feed two regions. A reader who sees only the regional averages cannot tell which sensors the regions share.

## Method

Let x = (2, 4, 8)ᵀ. Let the two rows of B be (1/2, 1/2, 0) and (0, 1/2, 1/2). The output is y = Bx = (3, 6)ᵀ. Sensor 2 feeds both regions. For any perturbation δ at sensor 2, the output change is δ times the second column of B. Each row sums to one. The implementation has a single fixed operator and no trainable weights.

## Results and questions

Figure A in the draft already shows the two outputs as labeled points at 3 and 6 on a common axis. The discussion repeats the request for a diagram of the shared sensor. A collaborator asks whether removing a shared edge improves robustness under outages. No interventions, outage traces or comparison runs exist.
