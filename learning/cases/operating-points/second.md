# Second reading after disclosure

I would keep **1** for the supplied synthetic results paragraph. I would pair it with the proposed caption and leave exact lookups to the table. My first read recovered the direction, largest gap in A and ties correctly. In B the range was 0.19–0.29 percentage points, with the largest gap at 95% coverage. The advantage does not grow steadily with coverage. In A it narrows from 0.48 points at 90% to 0.39 at 95%, then disappears at full acceptance while both risks rise.

## Numerical checks

Coverage divides accepted inputs by all inputs. Selective risk divides errors on accepted inputs by the number accepted, expressed as a percentage. At fixed coverage the methods can accept different inputs. The bars subtract two risks in percentage points. They cannot identify which individual errors changed.

- **Synthetic views 1 and 2.** In the CSV, A at 90% gives Score minus Joint = 2.96% − 2.48% = 0.48 percentage points. This is the tall bar just below 0.5 in 1. In 2 the red circle is above the blue square by that amount. The label mapping is now clear, but these are constructed values. Both views tie at 6.82% in A and 3.56% in B at full coverage.
- **Published view 3.** Table 2 on PDF page 5 gives CIFAR-10 at 90% as SR minus SelectiveNet = 2.89% − 2.43% = 0.46 percentage points. The reported 16.14% improvement uses SR risk as the denominator. Dividing the displayed rounded difference by 2.89 gives about 15.9%, so I cannot reproduce that last column exactly from the printed means. Table 4 on page 6 gives Cats vs. Dogs at 95% as 1.91% − 1.62% = 0.29 percentage points. The published full-coverage ties are 6.79% and 3.58%, respectively. Neither matches the synthetic endpoint.

The direction holds at all plotted settings below full coverage in the two published panels. Extending it to all datasets would be wrong. Table 3 on page 6 gives SVHN at 95% as 1.40% for SelectiveNet and 1.39% for SR. The accompanying text calls the methods statistically indistinguishable there. The synthetic summaries provide no significance evidence. Neither set of connecting lines establishes what happens between points.

## Page and marks

Figure 2 on PDF page 7 sits below Tables 5 and 6 and above two columns of text. The page supplies “(a) Cifar-10” and “(b) Cats vs. dogs” beneath the axes and repeats the identities in the caption. My initial concern about missing panel names applies to the isolated crop of 3. The page resolves it. The results discussion on page 6 points to this figure. The two tables immediately above it address other comparisons.

The published blue squares and red circles track the methods clearly, but the overlaid endpoints conceal a mark and the separate axis ranges change the apparent gaps. View 2 preserves those cues closely enough that I could not distinguish the datasets on first exposure. Its method names risk suggesting empirical results even with the caption. Its recipe specifies 440 × 143 pt, wider than the requested 390 pt. Fitting the width would reduce the stated 6.45 pt type to about 5.7 pt.

View 1 keeps the neutral names, makes the ties explicit with diamonds, and gives the small differences their own readable scale at the requested 390 × 140 pt according to its design note. I still needed a second glance at the subtraction order. I would add “Positive bars favor Joint” to the caption. This is a preference for this particular paragraph after seeing all three images in order and then reading the supplied materials. I did not independently measure the files or inspect printouts.
