# Why the contrasts hold up at small epsilon (2026-11-30)

Question (user): at eps = 0.1 PEEQ keeps 0.66 of NonPrivOpt on the 34 contrasts and 0.36 on the 36 refinements. Is
this chance, and if not, why? Script: scripts/eps_kind_analysis.py (output in eps_kind_analysis_output.txt,
per-pair table in eps_kind_pairs.csv). Means over the 40 runs of a pair, then over the pairs.

## Not chance
Permuting the kind labels within each dataset never produced a gap as large (0 of 20,000 permutations, p < 1e-4).
83% of the refinements and 32% of the contrasts fall below 0.5 at eps = 0.1.

## Where the gap is
| eps = 0.1 | contrasts | refinements |
|---|---|---|
| PEEQ | 0.66 | 0.36 |
| NonPrivPEEQ (no noise) | 0.76 | 0.69 |
| cost of privacy (PEEQ / NonPrivPEEQ) | 0.86 | 0.55 |
| SingleStage (no view stage) | 0.76 | 0.67 |
| view stage, overlap with the exact top-tau (eps_P = 0.033) | 0.75 | 0.29 |

Almost all of the gap is the cost of privacy, and it sits in the view stage. At eps = 1 the cost of privacy is the
same for both kinds (0.90 and 0.88).

## Cause: the size of the outputs
Use = Rep * Cov with Cov(p) = (|Q1(p(D))| + |Q2(p(D))|) / |D|, and its sensitivity is 4/|D| (2/|D| for disjoint
outputs). The noise of the view stage is therefore a fixed number of tuples, while its signal is the number of
output tuples in each view. Small outputs give views with few output tuples, which the noise swamps.
- The contrasts split a whole dataset into groups, so their outputs are large: median |Q1(D)|+|Q2(D)| 165k tuples
  against 10.5k for the refinements. 16 of the 36 refinements have outputs below 10k tuples, 3 of the 34 contrasts.
- The view-stage overlap at eps = 0.1 is explained by log(output size) with R^2 = 0.87. Counting the halved
  sensitivity of the contrasts as doubled size gives R^2 = 0.90, and the kind adds nothing (+0.04 +- 0.04).
- Within the same output size the view stage behaves the same: overlap 0.68 vs 0.73 at 30k-100k tuples and 0.98 vs
  0.97 above 100k.
- The cost of privacy at eps = 0.1: kind coefficient 0.31 alone, 0.10 +- 0.06 once the size is in the model.

## What remains
NonPrivPEEQ is somewhat higher on the contrasts (0.76 vs 0.69 at eps = 0.1, 0.78 vs 0.72 at eps = 1), which is not
explained by size (the kind coefficient is 0.07 +- 0.05 to 0.13 +- 0.06 depending on the model). The contrasts
have more near-optimal candidates (Random reaches 0.21 against 0.08), so a selection that misses the optimum loses
less. This is the gap at the default eps = 1 (PEEQ 0.71 vs 0.62), and it is not a privacy effect.

## Consequence for the paper
The kind split is a proxy for output size. A curve split by kind would suggest that contrasts are easier to
explain privately, which the data do not support; the honest statement is that at small budgets the loss
concentrates on pairs with small outputs, because the view-stage noise is measured in tuples.
