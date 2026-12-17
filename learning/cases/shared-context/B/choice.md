# A shared object descriptor and a score vector for each point

## External caption

**Object classification and point labeling.** Each T-net predicts one alignment matrix from its input set. Multiplication applies that matrix to every row. The rust ring follows a single chair-leg point to its aligned 64-component feature $f_i$. In the lower path, different points can supply the maximum in different channels of $H$. The resulting 1024-component descriptor $g$ gives one set of $k$ object scores through the object MLP. The upper path appends the same $g$ to every saved row. The shared point layers can produce different $m$-component scores because each 1088-component input retains its own $f_i$. Reordering points reorders their scores while preserving the object scores.

Both views show the same 980 synthetic points. The colors on the right show supplied leg, seat and back assignments. Five object classes and three part classes are illustrative. The feature cells, possible maxima and score slots are schematic. No trained predictions, activation values or accuracy measurements are available.

## Decision and reference contribution

I recognized PointNet from the alignment matrices, layer widths and symmetric pooling in the brief before seeing the released references. This prior knowledge limits any claim of independent discovery. The initial sketch already kept an aligned row and repeated the global descriptor.

I selected **two**. The E08 crop shows a 512-channel stack splitting between a horizontal copy and a lower route. The routes enter separate parts of a wider stack before the next learned transformation. In the chosen drawing, that horizontal alignment makes the local feature, its retained copy and the corresponding score row directly comparable. The lower path computes one descriptor and broadcasts it. It has no spatial crop or upsampling. E10 contributed the repeated emphasis on a single address. Its residual addition would erase the visible distinction between the two operands here.

In the isolated central crop I could still trace the rust row through the join and see the green strip repeated across rows. With that area removed, the matching chair points and permutation equations remained, but the mechanism connecting them disappeared. Option one required finding the row again after a bend. Option three made two local inputs easier to compare but relied on an equation to explain the maximum. These are visual judgments by the author. They do not establish an advantage in reader performance or a causal benefit from the reference material.

## Style and checks

Rows share a 10 pt pitch. Gray 0.75 pt copy arrows leave the 1.35 pt rust trace prominent. Navy 1.14 pt arrows indicate learned maps. Regular Arial labels use 7.6–8 pt with STIX dimensions at 9 pt. The schematic strip widths distinguish channel origins and do not encode exact proportions.

Both rings mark zero-based sample 104 at $(0.6815,-0.605,0.4229)$, assigned to a leg. Its example row stands for this point regardless of input order. I inspected the E08 focus, the selected crop, the removal view and the complete PNG. The figure files are byte-identical copies of option two. The 1872 × 736 PNG matches the recorded RGB pixel digest. The PDF page is 468 × 184 pt and its recorded faces are Arial and STIX General. I did not inspect a physical print or run a network.
