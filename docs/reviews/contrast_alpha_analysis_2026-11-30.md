# Contrast quality and the alpha sweep: analysis (2026-11-30)

Sources: results_contrast/ (34 contrast pairs, merged by scripts/merge_contrast_quality.py, rescored by
scripts/rescore_bruteforce.py, coverage by scripts/review_numbers.py) and results_alpha/ (70 pairs). Tables by
scripts/contrast_quality_summary.py and scripts/alpha_summary.py. The summary script reproduces the paper's
Table 3 for the 36 refinements exactly (0.62 / 0.72 / 0.88 / 0.75 / coverage 0.18), so the two sets compare
directly. Means over the runs of a pair, then over the pairs.

## 1. Contrasts at the defaults (eps = 1), next to the refinements

| | NonPrivPEEQ | PEEQ | SingleStage | Random | PEEQ / NonPrivPEEQ | attribute@k (chance) | coverage PEEQ | coverage NonPrivOpt |
|---|---|---|---|---|---|---|---|---|
| 34 contrasts | 0.80 | 0.73 | 0.93 | 0.20 | 0.91 | 0.76 (0.37) | 0.33 | 0.18 |
| 36 refinements | 0.72 | 0.62 | 0.92 | 0.08 | 0.88 | 0.75 (0.36) | 0.18 | 0.10 |

By dataset (contrasts): PEEQ 0.92 Adult, 0.68 ACSIncome, 0.81 Tax, 0.81 COMPAS, 0.66 Law, 0.62 MEPS.

The story of the paper holds for contrasts: privacy costs little (0.91 of the noise-free score), the view stage
costs score against NonPrivOpt (0.73) and almost doubles the coverage (0.33 against 0.18; ACSIncome 0.25 against
0.05), and the explained attributes agree with the optimum at twice the chance level.

## 2. Parameters (contrasts, mean over the 34 pairs)
- eps: 0.69 at eps = 0.1, 0.73 at 1, 0.75 at 20. The refinements fall to 0.36 at eps = 0.1. Consistent with the
  tighter calibration of Prop. 5.1 (Delta_Use = 2/N~, histogram L1 = 1) and with larger differences between groups
  (Random reaches 0.20 against 0.08), but no run isolates the two causes.
- gamma: 0.40 without smoothing, 0.73 at the default, best 0.77 at three times the default (refinements: same shape).
- tau: 0.66 at tau = 5, 0.73 at 15, 0.85 at 60, about 0.90 at 250 and above.
- lambda and the budget split: flat (0.72 to 0.75).

## 3. Weak contrasts
PEEQ is lowest on SX13 (age 40-50 against 30-40, 0.22), SX12 (federal against state government, 0.38), SX6, SX3
and LX3 (two law-school regions, 0.50). Their two groups are composed alike, so the best candidates score close to
the resolution of the exponential mechanism; on the ACSIncome ones NonPrivPEEQ is low too, so the loss is the
view stage, not the noise.

## 4. Problem: proxies of the group attribute
The grouping attribute is removed from the views and the explanation attributes, but attributes that determine
it, or that it determines, are not:
- TX2 (single against married): explained by the views MarriedExemp = 0 and SingleExemp = 0. The Tax generator
  derives the exemptions from MaritalStatus. TX3 (with children against without): views ChildExemp = 0, derived
  from HasChild. PEEQ 0.98 and 0.97.
- AX3 (married against never married, Adult): 10 of its 50 explanations are on relationship (Husband / Wife imply
  married). SX3 (married against never married, ACSIncome): 11 on RELP (spouse implies married). SX6 (spouse against
  householder) 11 on MAR; SX7 (spouse against unmarried partner) on views MAR = married.
These explanations restate the definition of the groups and inflate the scores.

Options:
- (a) Extend the rule: remove the grouping attribute and the attributes that the schema declares as determined by
  it or determining it (Tax exemptions; marital status and relationship in Adult and ACSIncome). This depends on
  the query and the schema alone, so it costs no privacy, as for the grouping attribute. Rerun the quality runs of
  the affected pairs (TX2, TX3, AX3, SX3, SX6, SX7, perhaps SX8 and SX9) locally, about an hour; the running time is
  barely affected (one or two attributes fewer).
- (b) Drop these pairs.
- (c) Keep them and say so in the text.

## 5. Alpha sweep (gamma_R = alpha N; PEEQ at eps = 1, 40 runs per pair and alpha)

| alpha | 0.001 | 0.003 | 0.01 (default) | 0.03 | 0.1 | 1 |
|---|---|---|---|---|---|---|
| refinements, ApproxRatio | 0.64 | 0.65 | 0.63 | 0.62 | 0.59 | 0.61 |
| refinements, ACSIncome only | 0.54 | 0.56 | 0.51 | 0.45 | 0.38 | 0.49 |
| refinements, coverage | 0.18 | 0.18 | 0.18 | 0.18 | 0.19 | 0.18 |
| refinements, Rep at the default alpha | 0.90 | 0.90 | 0.90 | 0.90 | 0.91 | 0.90 |
| contrasts, ApproxRatio | 0.74 | 0.73 | 0.73 | 0.74 | 0.74 | 0.74 |
| contrasts, coverage | 0.33 | 0.33 | 0.33 | 0.33 | 0.33 | 0.33 |

- The explained views do not change with alpha: their coverage and their representativeness at the default
  smoothing stay flat on both kinds of pairs. Rep at the run's own alpha shrinks from 0.91 to 0.60 at alpha = 1, as
  Proposition A.1 predicts (smoothing costs fidelity).
- The ApproxRatio is flat from 0.001 to 0.03. Above that it falls only on the ACSIncome refinements (0.51 to 0.38
  at alpha = 0.1), where gamma_R = alpha N is large: smoothing compresses the usefulness of all views into a
  narrow range, and the view stage, whose noise does not change, separates them less well.
- The default alpha = 0.01 sits in the flat range, so the results do not hinge on it.

## 6. Update after excluding the proxies (user's option (a), 16:35 UTC)
The 10 contrasts whose grouping attribute has declared proxies (AX1, AX3, SX3, SX6-SX10, TX2, TX3) were rerun without
them (quality and alpha sweep); the reference NonPrivOpt changes with them, since it uses the same attributes.

| pair | PEEQ before -> after | NonPrivPEEQ before -> after |
|---|---|---|
| TX2 (single vs married) | 0.98 -> 0.50 | 0.98 -> 0.61 |
| TX3 (children vs none) | 0.97 -> 0.45 | 0.97 -> 0.61 |
| SX6 (spouse vs householder) | 0.42 -> 0.66 | 0.44 -> 0.69 |
| SX7 (spouse vs unmarried partner) | 0.97 -> 0.83 | 0.99 -> 0.88 |
| SX9 | 0.75 -> 0.86 | 0.77 -> 0.88 |
| AX1, AX3, SX3, SX8, SX10 | within 0.01 | within 0.01 |

All 34 contrasts at the defaults now: PEEQ 0.71 (was 0.73), NonPrivPEEQ 0.78 (0.80), cost of privacy 0.90 (0.91),
attribute@k 0.75 (chance 0.38), coverage 0.32 against 0.15 for NonPrivOpt. The Tax contrasts fall to 0.47 (cost of
privacy 0.79): without the exemptions, the synthetic Tax groups differ little in the remaining attributes, and the
candidates score close to the resolution of the mechanism. At eps = 0.1 the contrasts keep 0.66 (refinements 0.36).
Alpha sweep, contrasts: 0.71 at every alpha (flat), coverage 0.32; refinements unchanged.

## 7. Alpha sweep, final (70 pairs, after the proxy reruns)
Paired differences of the ApproxRatio of PEEQ against the default alpha = 0.01 (mean over pairs, standard error):

| alpha | 0.001 | 0.003 | 0.03 | 0.1 | 1 |
|---|---|---|---|---|---|
| refinements (36) | +0.012 (0.006) | +0.015 (0.010) | -0.014 (0.008) | -0.039 (0.014) | -0.024 (0.009) |
| contrasts (34) | +0.001 (0.002) | -0.002 (0.001) | +0.001 (0.002) | +0.007 (0.004) | +0.002 (0.004) |

- Contrasts: flat. Refinements: flat on five datasets; the whole effect is on ACSIncome, and there on five of the ten
  pairs (Q3C4-Q4C8), e.g. Q3C4 0.93 at the default, 0.84 at 0.03, 0.57 at 0.1 and 0.94 again at 1.
- The explained views do not change in kind: their coverage (0.18 refinements, 0.32 contrasts) and their
  representativeness measured at the default smoothing (0.90, 0.92) are flat in alpha.
- The non-monotone pattern on ACSIncome suggests that as gamma_R = alpha N grows, usefulness moves from a ranking
  by representativeness to a ranking by coverage alone; in between, the representativeness differences between
  views shrink to the scale of the view stage's noise (fixed at 4/N~), so the stage separates the views less well.
  This is an interpretation; no run isolates it.

## 8. Running time of the contrasts (all 36 cloud shards done, 18:29 UTC)
Merged by scripts/merge_contrast_runtime.py into results_contrast_runtime/ (34 contrast pairs, without IPUMS-CPS):
2,002 jobs, none missing, no duplicate; 7,368 points, each with 10 runs or 3 runs stopped at 30 minutes.
- Default point (median of runs, mean over pairs, seconds; refinements in brackets): Adult 0.45 (0.59),
  ACSIncome 19.2 (26.8), Tax 3.6 (3.6), COMPAS 0.11 (0.10), Law 0.13 (0.14), MEPS 0.28 (0.30). The contrasts are
  a little faster because the grouping attribute and its proxies leave the views and the attributes.
- Privacy costs no time: PEEQ / NonPrivPEEQ between 0.996 and 1.006 on every pair. BatchPEEQ is 5 to 9 times
  faster than PEEQ (the paper says about eight for the refinements).
- Linear in N and |P| (time at the full size over time at half: 2.0 on ACSIncome and Tax, less on the small
  datasets, where fixed costs weigh), flat in k (0.97 to 1.12 from k = 1 to 10).
- Exhaustive searches stop at 30 minutes from k = 8 (ExhTopK), 6 (ExhPEEQ) and 3 (ExhAll) on most datasets,
  as for the refinements; on Law Students from 10, 7 and 4, on COMPAS ExhAll from 4.
