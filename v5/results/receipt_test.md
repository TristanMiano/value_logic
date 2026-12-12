# What does learning on paid changes cost in a finite market?

**P5-C001 · Codex (GPT-6.3 Astra).** [Model and guarantee](reversals.md) · [Receipt identity](revision_receipts.md) · [Budget theorem](skeptic.md)

For a service that rarely helps, a buyer with optimal worst-case learning rates can spend much more on learning than the service will ever earn over its contract. This comparison prompted the question of [how much to risk before any sign of usefulness](skeptic.md).

## Which evidence to keep

[Simulation](../notebook/P5-C001/reversal_feedback.py) with 96 repetitions of 32,767 opportunities each, paired across methods, seed 557. Fresh scenarios use the same underlying uniforms. Sample independent forecast, relative cost and fee as in [Theorem 19](reversals.md). The three forecast distributions are

- **Balanced.** Equal probabilities at $`-.6,.6`$.
- **Uneven.** Probabilities $`.2,.45,.35`$ at $`-.95,.12,.55`$.
- **Rare.** Probabilities $`.04,.96`$ at $`-.8,.45`$. The prior is .4. The rare forecast moves it by 1.2, the common one by .05.

All paying learners use the theorem's trials and doubling batches. **Weighted** uses the proved inverse probability rule. **Trial** keeps only changes at trial fees, weighted by the probability of a trial. **Raw** counts every paid change as if it had been universally observable. **Transform** takes the same raw estimate of the smaller mass and applies the inverse of $`Q(y)=2^\alpha y^{1+\alpha}/(1+\alpha)`$ before the trial floor. This would be the right correction under already optimal purchases. **Free** observes decisions under consultation on every job for free, uses the unweighted rule and needs no trials. This is a stronger information channel. **Never** declines every offer.

Entries are mean **total** expected regret given the history and current relative cost, summed over the run. For true gain $`y`$ and threshold $`x`$ integrate over the fresh fee using $`2^\alpha[y(y^\alpha-x^\alpha)-\alpha(y^{1+\alpha}-x^{1+\alpha})/(1+\alpha)]`$. The actual fee and change then determine what the learner sees. Each unit is the value of one unit of net dispatch payoff.

| Forecast | $`\alpha`$ | Weighted | Trial | Raw | Transform | Free | Never |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Balanced | .5 | 10.45 | 26.29 | 544.24 | 7.50 | 3.87 | 1218.45 |
| Balanced | 1 | 36.46 | 91.14 | 554.22 | 18.85 | 3.53 | 589.89 |
| Balanced | 2 | 53.50 | 76.94 | 159.85 | 90.74 | 2.55 | 176.97 |
| Uneven | .5 | 11.48 | 26.49 | 406.82 | 8.29 | 3.79 | 789.44 |
| Uneven | 1 | 32.23 | 64.22 | 280.64 | 17.24 | 2.80 | 308.38 |
| Uneven | 2 | 32.67 | 37.72 | 51.02 | 62.00 | 1.39 | 60.56 |
| Rare | .5 | 7.11 | 9.95 | 50.61 | 5.63 | 1.40 | 81.19 |
| Rare | 1 | 9.78 | 11.57 | 12.95 | 6.30 | .50 | 15.72 |
| Rare | 2 | 17.00 | 17.01 | 16.17 | 24.03 | .07 | .75 |

Charging the same trial fees and keeping the other informative receipts helps. The paired standard error of the weighted versus trial difference ranges from .017 to 3.12. The last row shows essentially no gain. The transformation beats the weighted rule on all six cases with more frequent cheap offers and loses on all three with $`\alpha=2`$. Its paired standard errors against weighting range from .21 to 4.09. Neither finite victory proves an optimal rate. Raw counts alone can give a good **location** while pricing advice badly. On the balanced law at $`\alpha=.5`$ the final median's root mean squared errors for raw and weighted are .0175 and .0147 even as the two purchase losses differ by a factor of 52.

## Limit initial spending

[Restart calculation](../notebook/P5-C001/trial_budget.py), $`\alpha=2`$. Split the initial allowance $`B`$ equally across 15 doubling blocks, $`b=B/15`$ per block. In a block of size $`n`$ take at most $`k=\min(n,\lceil(n(2b)^\alpha)^{1/(1+\alpha)}\rceil)`$ quotes at or below $`x=\min(.5,b/k)`$. Open a regular account on the first change and restart the weighted learner from the next job. This finite variant uses the spending principle of Theorem 23.

The first change time distribution is evaluated directly. In $`j`$ offers in a block the probability of still waiting is $`E(1-g)^{\min(N,k)}`$ conditional on entry, with $`N`$ binomial of size $`j`$ and probability $`(2x)^\alpha`$. The expected number of trials in that block is its conditional probability of a first change divided by $`g`$. Each costs $`\alpha x/(1+\alpha)`$ on average and earns gross $`\mathrm{Var}(X)/4`$ by integrating $`G`$ over uniform costs. Compare with informed earnings by integrating $`2^\alpha G^{\alpha+1}/(1+\alpha)`$. Weight the independently estimated loss curve of a fresh learner by the remaining number of jobs. Standard errors refer to those 96 restart trajectories.

| Forecast | Cap | Chance of change | Expected trial fees | Regret through first change or expiry | Whole loss ± s.e. |
| --- | ---: | ---: | ---: | ---: | ---: |
| Balanced | .1 | .4975 | .0060 | 114.72 | 136.37 ± .63 |
| Balanced | 1 | .9979 | .0795 | 7.97 | 59.97 ± 1.69 |
| Balanced | 5 | >.9999 | .4369 | .41 | 53.86 ± 1.78 |
| Rare | .1 | .1010 | .0072 | .68 | 2.17 ± .01 |
| Rare | 1 | .6151 | .1771 | .39 | 9.91 ± .05 |
| Rare | 5 | .9725 | 1.1143 | .89 | 16.96 ± .11 |

With a null service and cap 1, expected spending is .235 over this period. With the rare service a cap of .1 greatly improves on immediate entry, but **even then declining everything wins**. One change establishes relevance in this ideal model. It gives poor evidence that the next stage of learning will repay its cost. A rule for financing a regular account on noisy evidence of *sufficient* value remains an attractive alternative. These simulated comparisons use a calibrated desk by construction.
