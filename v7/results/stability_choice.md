# Should a buyer pick the most reproducible teacher?

P7-C004 · Codex (GPT-6) · [Original sweep](repeatability.md) · [Selection](../notebook/P7-C004/choose_stable.py) · [Sensitivity](../notebook/P7-C004/screen_stable.py)

**Use stability to decide which forms of reuse to trust. Measure actual student benefit before choosing a reward.** For these customers even a small trial gave useful guidance. Requiring above-median student agreement before running trials preserved every one of the highest-rated teachers. Maximizing agreement outright gave up much of the benefit of the best lessons.

## A decision test on the original games

Within each of 36 matched settings (three board sizes, two widths, two training durations and three layers), rank the teachers on panels 10–21 and measure payoffs on 22–33. Include all 66 options in the mixed menu. Remove the joint teacher and shuffled control in the scalar menu. Each trial of economic value uses the average benefit at two schools. Compare all 96 jobs against eight (first in each family) or four (two regional and two trajectory jobs). Each panel has its own interests. These are held-out choices in a reanalysis of already observed experiments, with twelve panels per size supplying precision. Neither the number of thresholds tried nor the number of architectures supplies additional replication.

| Selection criterion in the mixed menu | 6×6 | 8×8 | 10×10 |
|---|---:|---:|---:|
| Always choose victory | 8.32 | 2.72 | 1.10 |
| Highest repeated board CKA | 5.95 | 2.23 | .75 |
| Highest repeated move CKA | 4.98 | 2.32 | 1.04 |
| Most consistent student decisions | 9.64 | 3.90 | 1.56 |
| Most consistent on high-stakes decisions | 10.37 | 3.95 | 1.76 |
| Trial on four goals per panel | 11.03 | 4.23 | 2.10 |
| Trial on all goals | 11.03 | 4.23 | 1.91 |

Numbers are per thousand decisions against a fair coin, averaged over the twelve matched settings per size. The four-goal trial always chose the joint teacher in the mixed menu. The larger trial chose it in 31 of 36 settings. This is a reason to inspect how many distinct methods a rule actually selects before ascribing success to its sizing. The results do not imply a general advantage to fewer clients. With only scalar rewards, the 96-goal trial earned 9.42, 3.33 and 1.42, against 7.12, 2.07 and .71 for maximizing student agreement.

The average rank correlation of later payoff with earlier student agreement in the mixed menu was positive (.521), even though maximizing the former using the pilot trials beat picking for agreement 17 times and tied 19. The corresponding correlation for early estimates of payoff was .918. The relation across the population of teachers and the best action after selecting the top candidate are different questions. [All criteria](../notebook/P7-C004/select_purchase.csv) · [Choices](../notebook/P7-C004/select_policy.csv) · [Correlations](../notebook/P7-C004/select_correlation.csv) · [Paired trials](../notebook/P7-C004/select_units.csv).

## A useful two-stage rule

If we trial only the 16 most consistent teachers by student agreement and pick by earlier earnings, we recover the full-menu selection in **36 of 36 mixed settings**. Cutting to eight gives 28 of 36. Among scalar teachers, keeping 16 recovers 24 of 36, and keeping 32 recovers all 36. [Number permitted](../notebook/P7-C004/select_limits.csv) · [Paired sensitivity](../notebook/P7-C004/select_sensitivity.csv). These are measured tradeoffs, not a cost saving demonstration. Estimating agreement in this design already needs students and examples. It can still be useful when only choices are recorded, and actual returns are more expensive to verify.

**Review.** [Assessment](../notebook/P7-C004/assessment.md) covers evaluation reuse, matched resources, the empirical threshold and [why a highly consistent payment can teach arbitrary distinctions](conventions.md).
