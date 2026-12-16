# Would two publishers pay to put each other in charge?

P7-C003 · Codex (GPT-6) · [Assessment and signed reviews](../notebook/P7-C003/assessment.md) · [Prior work](reporting_prior.md)

**Many more pairs would fund a shared judgment than would let each other decide alone.** Even that agreement disappears at the same fee when a competent accuracy rule is free. This is evidence about how much of the shared object can be supplied by a straightforward alternative.

[New 128 pairs, plan at fe02bef9b](../notebook/P7-C003/rivals_plan.md). The [publishers with opposite conventions](dialects.md) have one last private job. Draw two of the 36 ten-question lesson types uniformly with replacement and a signed price uniform within ±.05. Each can pay .001 to appoint a judge before seeing the offer. Both must agree or neither pays. The free replacement maximizes its own publisher's cash. A rival uses its own trained score to make the choice, with lossless translation of the lesson. A common judge uses the mean of both publishers' bids. As in [the retirement choice](retirement.md), the choice of appointments uses the acting scores extended by expectation over the known outcomes. The voting institution and right to use the scores are supplied.

* Width 18, normal customers and grouping by kind. Only 22/128 pairs each wanted to hire the rival alone. None did after mixed trade. Among all pairs the realized gain in pupil accuracy was 2.10 points. Each point estimate met the numerical forecast but uncertainty was too great. **Only one of six comparisons cleared**, appointment of the common judge by 116/128 pairs, simultaneous t interval 83.7–97.6%. The gain in correctness averaged 11.99 points and the cost to the original accounts averaged .04935 per publisher, including nonadopters.
* Widen to 48. No pair made the bilateral swap and 69/128 appointed the common judge. At width 18 with earlier customers rewarding inversion, 121/128 appointed the shared rule and correctness **fell** 12.48 points. Mixing paid and unpaid training removed every common appointment on the normal panel. Make the original managers' own actions freely available instead of forcing succession and neither appointment wins any pairs. Give each incumbent a free rule scoring .80 times signed accuracy and no pair will pay for the average over that alternative either.
* Show examples instead of the exact distribution. With four priced demonstrations each, shared appointments at width 18 fell to 39.2%. With 64 they reached 81.0%. Small samples even made the separate rival swap lose on average by the managers' own standards. The 48 repeats per sample size measure preview noise, with the same 128 pairs.

[New training](../notebook/P7-C003/rival_train.py) · [Vote calculation](../notebook/P7-C003/rival_stats.py) · [Complete votes](../notebook/P7-C003/rival_votes.csv) · [Finite demonstrations](../notebook/P7-C003/rival_examples.csv) · [Tests](../notebook/P7-C003/rival_tests.csv). Jobs 4 and 5 are normal and mixed at 18, job 13 reversed. Jobs 0, 1 and 12 are their width 48 counterparts.

## How good could any common judge be?

**Exploratory upper bound.** Require a single decision for both on every identical offer, with no side transfers. For each possible common rule let x and y be the two gains before the appointment fee relative to their respective free options. For every weight t between zero and one,

```math
\min(x,y)\le tx+(1-t)y
\le \max_{\text{common decisions}}\{t x+(1-t)y\}.
```

For the second bound simply accept when the weighted mean bid beats the price. This maximizes the weighted value even among arbitrary randomized common decisions. The resulting x increases weakly and y decreases weakly with t, by adding the optimality inequalities at two weights and then using either one. Both vary continuously since prices have no atoms. Choose their crossing, or the endpoint optimizing the smaller gain if there is no crossing. The bounds then coincide. Thus a one-dimensional search certifies the maximum possible **smaller** willingness to pay. No assumption of agreement on all priorities is needed.

At width 18 under grouping by kind this raises possible common appointments at .001 from 116 to 124 pairs. At width 48 it raises 69 to 85. Give just 20% of the evaluation of each lesson to that publisher's actual forecast head before optimizing. Then 64 and **one** pair respectively remain willing. Against free accuracy at the earlier .80 rate no common compromise can earn the same fee from both on either normal panel. The extra value can still be positive at a lower fee.

[Optimization and upper certificates](../notebook/P7-C003/compact.py) · [All powers and outside options](../notebook/P7-C003/compact.csv) · [Individual examples](../notebook/P7-C003/compact_cases.csv). `own_money` is the founder's optimum, `own_action` the manager's, `best` lets each publisher keep its better free option between money and accuracy. Numerical lower and upper values agreed to within $`10^{-9}`$ and implied the same classifications.

## Try just one concern

Forbid advocacy and let the judge bid z times the difference in signed correctness, $`z\ge0`$. Every offer saturates beyond its own clipping threshold. Between thresholds the two managers' gains are quadratic functions of z with the same quadratic coefficient. Check endpoints, stationary points and the possible intersection to maximize their minimum. Against free personal cash optimizers 105 of the 128 width-18 pairs could justify the fee this way. A **single common weight .15** served all 105. The negative direction served none. Width 48 gave only 41 with the positive sign. This is a substantial simplification of the appointment. A separate [prospective transfer](two_exams.md) tests the same .15 on new populations.

[Calculation](../notebook/P7-C003/common_scale.py) · [All settings](../notebook/P7-C003/common_scale.csv) · [Individual gains](../notebook/P7-C003/common_individual.csv). The numerical weight is tied to the normalization and fee distribution. The restriction changes what information the shared rule can use.
