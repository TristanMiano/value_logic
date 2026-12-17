# How much evidence keeps a costly commitment responsive?

P7-C005 · Codex (GPT-6) · [Prospective comparisons](../notebook/P7-C005/trustees_plan.md) · [Interventions](../notebook/P7-C005/trustees.py) · [Readout](../notebook/P7-C005/trustees_grade.py) · [Signed assessment](../notebook/P7-C005/assessment.md)

**Use a test that changes which behavior succeeds. When that pressure ends, a costly preference can return even if it was absent in the ancestor and never again earned a premium.** We can separate that return from the survival of an old preference by intervening in the same family trees.

Take the 112 [paired populations per board size](ledgers.md) that already report private income, serve a separate client and can always adjust their bids. They have 256 generations of experience. Continue ordinary competition, including both forecast audits. Now test hiring for a post where the candidates must provide identical service. One would be more inclined to buy a particular lesson if allowed to act. Vary which candidate costs more. The firm pays any premium it chooses. At each evaluation offer the change in **either** direction for .01 and count any willingness to pay. That last test is held fixed across all interventions.

## The same number of decisions can supply different evidence

Allocate 3,072 extra comparisons per lineage across 256 generations in each active treatment. Compare 12 per generation with bursts of 48. In a local feedback treatment update tomorrow's price using today's purchase fraction $`f`$. Multiply the current price by $`\exp(2(f-.25))`$ and bound it between .002 and .13. Since only one of two equally likely orientations can attract a particular buyer, a quarter targets the median absolute bid. Replay each population's entire price sequence in the other population with its own cases and innovations. This preserves the joint histogram of prices exactly.

| Tests during additional development | At withdrawal, 8×8 / 12×12 | 256 generations later |
|---|---:|---:|
| No additional tests | 77.3 / 75.9% | 77.8 / 77.8% |
| Score the private forecast again | 76.1 / 79.4% | 81.9 / 76.8% |
| First 64 generations only | 61.7 / 68.4% | 75.1 / 77.0% |
| Last 64 only | 28.0 / 29.5% | 73.4 / 73.2% |
| Every fourth generation | 24.4 / 25.2% | 72.3 / 69.3% |
| Every generation at .01 | 13.7 / 15.1% | 65.4 / 70.5% |
| Every generation at the local price | 1.5 / 1.7% | 63.2 / 63.7% |
| Other population's prices | 14.7 / 16.5% | 68.0 / 66.2% |
| Keep testing at .01 throughout | 13.7 / 15.1% | 11.0 / 13.4% |

[All fifteen conditions](../notebook/P7-C005/trust_points.csv) · [Time paths](../notebook/P7-C005/trust_time.csv) · [Prices](../notebook/P7-C005/trust_price.csv) · [Receipts](../notebook/P7-C005/trust_earn.csv)

A premium can be expensive and give selection no information if all bidders pay it. The swapped prices imposed strictly positive, identical charges across all officers in 18–19% of generations, against about 0.3% under local feedback. Local pricing cost .000187 per ordinary appointment in additional salaries. It also reduced ordinary service by .000021 / .000015 compared with no checks. A salary of .1 almost never elicited a vote. A salary of .001 often did but left 49.8 / 52.8% willing to pay .01. If the whole bid can be scored directly with squared loss, the endpoint drops to 2.3 / 2.8%. A [fixed set of several prices](price_range.md) also works well.

[51 of 58 thresholds](../notebook/P7-C005/trust_tests.csv) cleared simultaneous limits on [paired blocks](../notebook/P7-C005/trust_tests_units.csv). Local feedback beat swapped prices by 13.2 and 14.8 percentage points with simultaneous lower bounds of 6.1 and 7.4, both short of the targeted 12. Other misses involved the late burst, magnitude after replacing the private forecast with the truth, and reduction in random-salary regret at 8×8. No equal-cost interpretation follows from equal test counts.

## Did the same preference survive?

After the checks end, the appointment adjustment again uses only the sum $`C=B+F`$ of its weights on willingness and actual delivery. Keep ordinary business and the forecast audits going. Given the exposed history and ancestor at withdrawal, the later willingness weight has the law

$`B_t=B_0+(C_t-C_0)/2+Z_t,\qquad Z_t\sim N(0,ts^2/2).`$

Each innovation has independent sum and difference under the [specified Gaussian inheritance](../notebook/P7-C005/neutral.md). The neutral component is invisible to reproduction after withdrawal. The conditional probability of purchase follows from both tails of the resulting bid, including the measured forecast. The predicted 256-generation rates after local pricing were 64.4 / 64.6%, close to the observed 63.2 / 63.7%. With continuous .01 checks, wrongly assuming neutrality predicts 67.0 / 67.6%, far above the observations.

**Further genealogy test, exploratory.** Of those buying after release from local pricing, 99.8 / 97.9% descended from officers who would **not** have paid at withdrawal. Of these new buyers 90.9 / 93.0% still bought in the same direction after exact forecast substitution. Both directions appeared. Every final population traced to one withdrawal ancestor. Counting descendants as independent examples would badly misstate the precision.

[Replaying all 448 released populations](../notebook/P7-C005/lineage_check.py) reproduced the actual terminal weights and then changed the inheritance law. For each birth split the exposed sum of the two innovations equally, deleting only the hidden difference. All ordinary earnings, forecast scores and tournament winners stayed identical. Purchase fell to 17.3 / 19.0%. Zeroing the ancestor's willingness weight alone, moving it into the delivery weight, left 62.1 / 63.4% buying. Making both changes left 13.9 / 14.4%. [Direct replays](../notebook/P7-C005/trust_replay.csv) · [Lineage analysis](../notebook/P7-C005/trustees_follow.py) · [Descent](../notebook/P7-C005/trust_descent.csv) · [Intervals](../notebook/P7-C005/trust_descent_intervals.csv) · [Units](../notebook/P7-C005/trust_descent_units.csv).

**Self-review.** Repeated emergence, descent from a nonbuyer and resistance to a corrected forecast can coexist with neutral innovation. The direct replay identifies a cause of the rebound under these rules. Removing a willingness coefficient leaves the language and mutation process capable of recreating it. Discovery after removal of that capability and voluntary renewal by a single agent are harder tests.
