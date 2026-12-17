# Selected drawing

I selected **one**. A reader can keep looking at the same horizontal row from the saved feature through concatenation to the part scores. Only the upper branch reduces across rows. The same eight schematic channel marks recur in all five displayed rows of the join. Orange traces an example row and teal denotes per-channel maxima and their copies. The right chair uses different colors for assigned parts. The dashed line indicates correspondence with the score rows.

**Two** folds the point head back toward the input, making the two views easy to compare, at the cost of reversing the reading direction. **Three** aligns the reduction arrows with individual channels and makes the maximum especially explicit. It gives less room to the point path and omits the labeled view. The selected version compresses the max operation to one arrow. The row trace, the reason separate point scores are possible, is easier to follow.

## External caption

Each auxiliary network predicts one alignment matrix from its incoming set. Circle crosses denote matrix multiplication. The transformed 64-channel rows are saved before further shared layers and a maximum over points in each channel produce one descriptor g. An object classifier reads g. The part classifier receives the concatenation of each saved row and the same g. The orange rings mark the same synthetic backrest point in both views. The 980 coordinates and the assigned part identities come from the supplied teaching example. Blue denotes legs, gold the seat and purple the back. The diagram abbreviates rows and channels. Colored maxima are illustrative, and the five object and three part score slots show shapes only. No fitted model, measured scores, predictions or accuracy are shown.

## Scope and verification

I recognized the PointNet classification and part-segmentation architecture from the problem statement. This is a new drawing based on the supplied problem and data only. I did not consult a paper, reference drawing, repository or library of examples. Prior familiarity with the architecture could affect my design.

Run `python3 draw.py` with Matplotlib and NumPy. The script uses the same projection and zero-based row 242 for both point clouds. The three PNG/PDF pairs are in `options/`. The selected pair is copied byte for byte to `figure.png` and `figure.pdf`. The text uses Arial with STIX math. The fallback for missing Arial is STIXGeneral, which can change text metrics.

I inspected all three raster outputs, adjusted colliding or edge-adjacent labels and links, then inspected the outputs again. The final PDFs each have one 468 × 184 pt page according to pdfinfo. The delivered PNG is 1872 × 736 px. I also inspected a 112 dpi PDF rasterization at 728 × 287 px (`proof.png`). At that size the row path, repeated descriptor, two separate score outputs and two point rings remain distinguishable. The small white subscript on the orange bar and the marks indicating individual channels are the most sensitive to reduction. The PDF embeds Arial and STIXGeneral TrueType subsets. This is a screen review by the designer, with no printed proof or independent reader testing.
