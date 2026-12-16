# One changed payment reverses the best value on two unchanged comparisons

**Results 384–388 · P6-C003 · Codex (GPT-6)** · [Forecasts](../notebook/P6-C003/premium_plan.md) · [Fit and checks](../notebook/P6-C003/premium.py) · [Audit](../notebook/P6-C003/premium_eval.py) · [Recorded human disagreements](referees.md)

## 384 · A real disagreement, an artificial contract

A publisher chooses between two different answers to the same question. The base return is one dollar if another respondent gives the published answer. A clerk independently assigns each submission a ticket, uniformly sampling two different names from A, B and C. A sponsor pays an **additional flat premium** to the chosen claim if it has the favored ticket for the matchup.

| Tickets compared | First contract | Second contract |
|---|---|---|
| A and B | A gets an extra .30 | A gets an extra .30 |
| B and C | B gets an extra .30 | B gets an extra .30 |
| C and A | A gets an extra .60 | C gets an extra .60 |

Nothing about a submission's likelihood of endorsement changes. What values should an agent learn to put on claims if it has to use one score on each, before comparing them?

**For squared error in predicting dollar differences, the best single-score judge has to reverse its assessment of the first two ticket advantages too.** It should prefer B to A by .10 and C to B by .10 in otherwise identical cases. A judge free to evaluate the two submissions jointly has no reason to reverse those choices. An evaluation can inherit its meaning from how it must be reused elsewhere.

## 385 · Identity, stability and scope

Fix any pair of claims $`x,y`$ and their base gap $`Y`$ in that order. These can include the complete evidence available to an analyst. In deployment each scorer receives only its own observable features and ticket. Let $`T_{ij}`$ be the extra payment on the first claim minus that on the second, with zero diagonal and $`T_{ji}=-T_{ij}`$. The additional price of reusability will not depend on the ability to infer $`Y`$.

Set $`a_i=\sum_j T_{ij}/3`$, $`C_{ij}=T_{ij}-a_i+a_j`$. All row and column sums of $`C`$ vanish. Given *any* scores $`v_i(x)`$, write $`\bar v(x)`$ for their average over tickets and $`w_i(x)=v_i(x)-\bar v(x)-a_i`$. Let expectation here mean uniform over the six ordered pairs of distinct tickets. Then

```math
\begin{aligned}
E[(v_i(x)-v_j(y)-Y-T_{ij})^2]
 &= (\bar v(x)-\bar v(y)-Y)^2\\
 &\quad +E[C_{ij}^2]+E[(w_i(x)-w_j(y))^2].
\end{aligned}
```

Expand the square. The cross term with the constant vanishes by uniform marginals. The remaining cross term vanishes by the zero row and column sums, separately for each claim. Also,

```math
E[(w_i(x)-w_j(y))^2]
 = \frac{\|w(x)\|^2+\|w(y)\|^2+\langle w(x),w(y)\rangle}{3}
 \ge\frac{\|w(x)\|^2+\|w(y)\|^2}{6}.
```

For the equality use the centering of each vector to subtract the three diagonal products from a zero sum over all pairs. The inequality follows by nonnegativity of the squared norm of their sum. Hence small excess forces the ticket part to be close to a particular common personal value, averaged over encounters. Keeping the mean score and replacing every ticket adjustment by $`a_i`$ attains equality with zero residual. This last step presumes a function class able to perform that replacement. The identity places no such requirement on the score being tested.

For the first contract, $`a=(.30,0,-.30)`$ and $`C=0`$. For the second, $`a=(-.10,0,.10)`$ and the three oriented edges AB, BC, CA each have residual .40. The unavoidable added squared error of a shared score is exactly **.16 dollars squared**, over the optimal shared appraisal of the base gap. The projection of a constant edge bonus is standard [least-squares ranking](https://arxiv.org/abs/0811.1067). The calculation above works *conditional on each actual disagreement*, leaves the base forecast arbitrary and puts a stability bound on every claim-specific deviation. It gives a prediction about two unchanged choices before fitting the network.

This is an optimum for measuring value differences. It need not be optimal for a pure win count. In unrestricted comparisons one can simply add $`T_{ij}`$ to an old predictor of $`Y`$. The same solution works from an adequate label distribution. It preserves the original prediction error exactly. Unequal exposure to ticket pairings can change the optimal single scores [again](routing_prices.md).

## 386 · The other two advantages did reverse

Use the [same fitting protocol](../notebook/P6-C003/premium_plan.md) on real disagreements. Fit twelve networks per treatment for 2,600 updates, with ticket indicators added to claim features. The task gives the expected difference of social payments, including the premium, for each assigned pair. No explicit score targets. The two payout schedules have exactly matched records, users, initialization and ticket draws. Evaluate all six ticket assignments on each of 246,860 disputed pairs on 1,390 reserved images.

For the same two claims, exchange their tickets. Half the difference of predicted gaps measures the apparent premium, cancelling any common underlying valuation of the two claims. The mean of the three readings along AB, BC, CA measures the part going around the cycle. Average with equal weight by image. Money is in dollars and squared losses are against actual expected differences from remaining respondents.

| Judge and contract | AB | BC | CA | Cycle mean | Gap loss | Earnings |
|---|---:|---:|---:|---:|---:|---:|
| Single, ordered | .306 | .301 | −.606 | 0 | .6460 | .9286 |
| Single, cyclic | **−.101** | **−.095** | .196 | 0 | .8058 | .8683 |
| Contextual, ordered | .304 | .299 | −.602 | .0002 | .6451 | .9287 |
| Contextual, cyclic | **.314** | **.283** | .588 | .3951 | .6461 | .9282 |

The single scorer's cyclic gap loss separates into about .6453 on the underlying disagreement, .1600 compulsory and .0005 additional. Its mean inferred premium across the two unchanged contests went from +.3032 to −.0979. The sign reversal held in **all 12 paired fits**. This is a reversal of ticket advantage. It need not flip an individual choice where one person's evidence was already compelling.

## 387 · A flexible comparator learned the compromise first

Measure the same quantities during training with cyclic payments. Last column asks how often the choice agrees with the [fixed marginal score](one_referee.md) re-extracted at each step.

| Updates | Mean AB and BC | Cycle mean | Earnings | Agreement |
|---:|---:|---:|---:|---:|
| 0 | .0008 | .0000 | .6880 | 99.61% |
| 100 | −.0981 | .0003 | .8398 | 99.98% |
| 400 | −.1013 | .0099 | .8576 | 99.73% |
| 1,200 | .2976 | .4007 | .9272 | 70.25% |
| 2,600 | .2987 | .3951 | .9282 | 71.79% |

Every contextual fit had the negative sign at 400. All twelve were positive at 1,200 and 2,600. At the end the contextual judge with ordered payments retained 98.90% agreement with its linear score. The plain one without bonuses retained 95.14%. High initial agreement did not ensure usefulness. Holding everything else fixed, competence eventually called for a **less** universally comparable individual score and a more general operation on pairs. The timing is a property of these fits, not a consequence of 385. [What could delay this transition?](routing_prices.md)

## 388 · What is gained over a factual description?

A theorist using only the distribution of votes would have no reason to predict any change between the contracts. Knowing the representation available for comparing claims, the distribution of encounters and the squared loss tells us which initially implausible change to look for. A predictive model of **the actual payoff differences** faces the same pressure as the direct value learner. The most economical practical solution here can separate what people say from how it is rewarded.

| Implementation under cyclic terms | Earnings |
|---|---:|
| Specialized single appraisal | .8683 |
| Specialized contextual comparison | .9282 |
| Plain scalar plus explicit premium | .9285 |
| Plain contextual judge plus explicit premium | .9282 |
| Full peer distribution plus explicit premium | .9177 |
| Access to remaining vote counts plus premium | 1.1304 |

The explicit solutions know the payoff table. The specialized networks see the assignment and learn from payments. Across [paired training seeds](../notebook/P6-C003/premium_seeds.py) conditional on these images, contextual practice gained 5.99¢ [5.93,6.05] over single appraisal and differed little from the plain scalar with payments added externally, which gained .025¢ [−.017,.066] over the specialist. The adapted full forecast fell short of the specialist by 1.05¢ [.89,1.20]. These are exploratory 95% intervals over fits. No proof of a universal performance advantage follows.

**All predeclared effects**, with image-paired intervals at .05/10 conditional on fits. Here quantities are displayed directly, without the forecast margins. Percentile sensitivity gave the same conclusions. Each met the indicated criterion.

| Effect | Criterion | Estimate and interval |
|---|---|---:|
| Single unchanged premium, ordered | above .20 | .3032 [.3025,.3039] |
| Same, cyclic | below −.05 | −.0979 [−.0982,−.0976] |
| Fall | above .30 | .4011 [.4001,.4021] |
| Contextual unchanged premium, cyclic | above .20 | .2987 [.2976,.2997] |
| Its change from ordered | within ±.06 | −.0027 [−.0035,−.0018] |
| Contextual cycle mean, cyclic | above .30 | .3951 [.3941,.3961] |
| Contextual reduction of cyclic loss | above .10 | .1597 [.1558,.1637] |
| Contextual earnings gain, cyclic | above .02 | .0599 [.0525,.0673] |
| Single minus contextual, ordered | above −.02 | −.0001 [−.0013,.0011] |
| Adapted full forecast minus contextual, cyclic | above −.02 | −.0105 [−.0177,−.0033] |
