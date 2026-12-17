# PointNet · C · reconstruction after reveal

## External caption

**Object classification and point labeling in PointNet.** Each inset shows how a T-Net predicts a matrix from the whole input set at that stage. The direct path applies the matrix to each row. Follow row *i* through both alignments and save its 64 transformed features. A second shared multilayer perceptron (MLP) produces 1,024 channels per point. The maximum over points in each channel gives a single object descriptor, which the upper head maps to *k* class scores. The lower head appends that same descriptor to the 64 saved features of point *i*, giving 1,088 values for that row. Shared MLPs produce *m* part scores for each point. Reordering the input reorders these rows and leaves the object scores unchanged. The diagram is symbolic. The supplied synthetic chair example is unused. No fitted scores, predictions or accuracy measurements are shown.

## Source and recognition

The two transforms and the shared maximum identify the PointNet architecture. This reconstruction was drawn with the source revealed. The full page and isolated crop were inspected before drawing. It is a local design study, ineligible as a blinded trial or as evidence for a Recipe effect.

Charles R. Qi, Hao Su, Kaichun Mo and Leonidas J. Guibas, *PointNet: Deep Learning on Point Sets for 3D Classification and Segmentation*, [arXiv 1612.00593v2, page 3, Figure 2](https://arxiv.org/pdf/1612.00593v2#page=3), above Section 4. The inspected 1067 × 392 crop matches SHA-256 `5d1e50dcf532f7047d1c3ed65ff258256e923f29171f18ba6ef018e80a391969`. Permission to redistribute the original artwork or a close reconstruction has not been established. Keep this exercise local.

## Graphic method

- Follow the upper blue classification band first. Treat the lower cream band as an extension beginning under the transformed feature array. The idle lower-left area holds two smaller matching T-Net diagrams.
- White arrays grow with feature width. Three small rounded boxes joined by stems represent repeated use of one MLP. Solid black arrows enter and leave each representative row. The pooling wedge reduces a tall array to a horizontal gray strip. The class head ends in a short horizontal vector, while the point head ends in an array.
- Gray dashed leaders without arrowheads refer to the insets. Black dashed arrows route the aligned local array and pooled object descriptor into separate portions of a single array. White and gray repeat the identities of the two inputs. Widths are schematic.
- The editable Matplotlib source constructs every mark from drawing primitives and live text. It uses the inspected proportions and sampled flat colors. No bitmap is embedded or required at runtime. Run `python3 draw.py` in this directory to regenerate both files.

## Differences and checks

The original frame was scaled uniformly to 468 pt wide with approximately 6 pt of additional white space above and below to fit 184 pt. Times New Roman approximates the original type. STIXGeneral is an explicit alternative on machines without Times New Roman. The source's compact letter x notation is retained. Corner radii, arrowheads, curves, dashes and font metrics are hand approximations. The curved descriptor route dips a little farther into the lower band to separate it from the dotted boundary. After the first proof I shortened the stems by the shared labels and moved the 1,088 label's word space onto the white–gray seam.

The regenerated PDF measures 468 × 184 pt and embeds three Times New Roman TrueType faces with no raster images. The PNG measures 1872 × 736 pixels at 288 dpi. I inspected the PDF at 144 and 96 dpi (936 × 368 and 624 × 246 pixels). In the second proof both dashed arrows land over their intended input halves, the two insets show direct and predicted paths, and all four shared stages and the two output shapes are distinct. The main labels are about 8.1 pt. Inset text is only 5.5–5.8 pt and is hard to read at 96 dpi. No print proof or independent reader test was performed.
