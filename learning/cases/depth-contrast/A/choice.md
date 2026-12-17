# Depth and identity shortcuts

I selected **one**, the shared difference plot. Each point compares the two depths at the same iteration, with the same shortcut condition and data split. Subtracting the 18-layer error from the 34-layer error removes the large decline both depths share. One horizontal rule makes it possible to check the sign directly. All four curves use the same scale. There are no fitted trends, moving averages, or interpolated checkpoints. Straight segments join the supplied observations.

The warm pair represents the direct network and the blue pair represents the shortcut network. Stronger lines identify validation. Lighter, finer lines retain the training fluctuations. The endpoint labels name each trace without relying on color. A thin white stroke helps separate validation where the traces cross. It can hide a small part of the training line at close overlaps. Absolute errors and the overall learning curve are lost in this view.

**Two** keeps all eight raw errors in two absolute-scale plots and enlarges the interval from 300,000 updates onward. It preserves the shared schedule drops and error levels. The local separation between the direct curves is still difficult to compare across training and validation.

**Three** gives every checkpoint an individual stem from zero and separates the two splits vertically. It shows the sampling density and quieter validation traces well. Comparing the late separation requires mentally aligning two rows. The one negative direct training point shares a stem location with the shortcut series.

## External caption for the selected figure

**Error change when depth increases from 18 to 34 layers.** Each curve gives the 34-layer error minus the 18-layer error in percentage points (pp). Negative values favor 34 layers. Direct networks omit shortcuts. Shortcut networks add a parameter-free identity route, with other training conditions held fixed. Vertical dashes mark shared schedule changes at 150,000 and 300,000 updates. In these synthetic traces the deeper direct network has higher validation error throughout and higher training error except at 488,000 updates. With shortcuts, both differences stay negative. Late in training the shortcut gap is larger in training than in validation. Each configuration has one illustrative synthetic run. No model was fitted, and the example supports no uncertainty estimate or general performance claim.

## Recognition and scope

The 18- and 34-layer comparison with identity routes is recognizable as the classic ResNet optimization example. This is prior familiarity with the question. I did not retrieve its paper, figures, data, a reference package, or other designs. The only task inputs were the local brief and synthetic series. The recognition means this exercise cannot establish performance on an unfamiliar task.

## Reproduction and checks

Run `python3 draw.py` here. The script reads `data.json`, writes all three PDF and PNG alternatives under `options/`, and copies option one to `figure.pdf` and `figure.png`. It uses Matplotlib 3.9.2, NumPy and the bundled STIX General and STIX math fonts. Input SHA-256 is `08afce0179cd88cfae2cee22614f8d99a02d1e411fa5260a018523440ac79746`.

- Each PDF measures 468 × 184 pt. Each PNG measures 1872 × 736 px at 288 dpi. Embedded PDF font dictionaries use TrueType subsets. No ink touches a PNG edge. The selected files match the corresponding candidates byte for byte.
- The selected plot uses 9–10 pt text, 0.87 pt training and 1.52 pt validation lines. Its time and error axes span 0–55 ten-thousand updates and −8.6 to +4 pp. The last observation is at 54.8, before the final tick.
- I inspected each PNG, corrected cropped end labels in one, line and label collisions in two and the overlap order of stems in three, then inspected all three PDF rasterizations at 780 px wide. The selected PDF was also checked at 624 px, the 96 dpi equivalent of 6.5 inches. All names, tick labels, schedule dashes, the isolated zero crossing and the late shortcut separation are visible. These are screen checks, with no physical print or independent reader test.
- Independently counting all 138 supplied checkpoints per split gives 137 positive direct training differences and one negative value of −0.555 pp at 48.8. All 138 direct validation differences are positive. Both shortcut differences stay negative throughout. The check describes only the supplied arrays.
