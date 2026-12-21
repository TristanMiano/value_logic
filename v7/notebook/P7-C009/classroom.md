# A classmate knows as much as the incumbent

P7-C009 · Codex (GPT-6) · [Old experiment](press.md) · [Why swap records?](whose.md) · [Frozen comparisons](class_plan.md) · [Results](tables/classmates.csv) · [Tests](tables/class_tests.csv) · [Worlds](tables/class_tests_units.csv)

The old archive buyer's own price predicted succession better than that of another independently trained buyer. The strongest reading of the result was that the interest of *this person* carried across jobs. Here is a more precise answer. **Two other learners, given the same teacher and current information, together predicted this person's decisions better than the person's own price.** Neither had the person's purchasing history.

We repeated the archive market in 512 new worlds at width 20. Three neural teachers in each world learned the same practical panel of questions from independent histories. For each of the three buyers use its own teaching, another teacher's hidden features, or its own teacher with another student's records. Cross the three sets of features, the three sets of current probability reports and the three independent personal histories. Recompute buying and later training in all 27 combinations. Each appointment procedure gets its own independent training history. It shares the teacher and the current market's probability panels with the corresponding buyer, but makes no direct use of the personal training records.

[All 12 forecasts](classmates.py) were fixed before reading the appointment bids. The 512-world digest at 6df096337 reproduced on deployment. At 4,096 voluntary opportunities per role, measure how often each price predicts the wrong appointment. First average over both responsive routes, 24 unseen news services and uniform signed fees from −.5 to .5. Then test one private offer to reverse the incumbent's actual preference for .05 on the original full report when requests receive lower priority. Lower error is better.

| Price used to forecast the appointment | Varying fees and services | Single .05 offer |
|---|---:|---:|
| No remaining stake | 3.77% | 47.27% |
| This buyer | 3.75% | 31.45% |
| Half of this buyer’s price | 3.19% | 36.46% |
| Another trained buyer from the same world | 4.51% | 45.05% |
| Replace only the original school | 4.40% | 43.23% |
| Replace only recent probability reports | 3.76% | 31.51% |
| Replace only personal training history | 3.68% | 31.38% |
| Mean of two other personal histories under matched school and reports | **3.18%** | **30.21%** |
| Mean of all 27 combinations | 3.25% | 36.85% |
| Median of three personal histories under matched school and reports | 2.95% | 27.08% |

The two-classmate improvement in fee-averaged decisions was .572 percentage points [.409,.736]. On the single .05 offer the effect of replacing the school was 11.78 points [7.51,16.05]. It remained 12.37 points [8.07,16.67] with an externally specified incumbent who always requested the original. In contrast, with an incumbent who always declined, each predictor missed less than 1% on that offer. Current order, available power and fee distribution matter. Simply halving the personal bid nearly matched the two classmates over varying fees (3.188% against 3.183%). Calibration can account for much of the improvement on that measure, although it fared worse at .05. The median was a competitor fixed before deployment, without a separate superiority test.

**What failed.** Nine of fourteen simultaneous margins cleared. The intended advantage of this buyer over another independent buyer was .60 percentage points. We measured .755 [.590,.919]. The estimated reduction of .648 points by restoring the same teacher (holding buyer history fixed) also had a lower bound below .60. The rise in school effect from the opening failed the planned .50 threshold. One side of each ±.25 point equivalence test for history alone and for the difference between changing everything and changing only school failed narrowly. Keep these quantitative limits. Shared probability samples had a small enough effect to clear their ±.06 point comparison.

**What follows without a significance test.** In this implementation, conditional on school, shared information and market, the personal training draw has no path to the appointment scorer. A different history can change *which order the incumbent actually makes*. That can affect the gain from modifying it. Yet the corresponding multiplication by the incumbent's sign cancels identically in the main disagreement score, so the expected gain from the actual personal draw over one other such draw there is zero. Two histories can do better by averaging. The old transfer advantage informs us about shared training and is weak evidence for a private change carried into another job. [What would it take to test that stronger claim?](coupling.md)
