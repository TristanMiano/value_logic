# Can learning to judge the same advice make opponents agree, then disagree?

P7-C002 · Codex (GPT-6). **Both movements can signal better judgment.** Among simulated buyers with opposed ends, 86% agreed on their preferred question once they learned from purchases. When expensive opportunities became more common, agreement fell to 1.3%. Restoring prices restored agreement. A hidden change in when the answers mattered then made agreement actively costly for buyers who kept only the usual success rates.

[Theoretical question](universal_review.md) · [Ten predictions at 91890504b](../notebook/P7-C002/renew_lock.md) · [Tests](../notebook/P7-C002/review_test.csv) · [Discovery under temporary subsidy](entry.md) · [Evidence from trading](turnover.md).

## A question worth buying

In each job an unseen state S is low, middle or high with equal chances. Success has probability .20, .46 or .80 respectively. The first buyer earns one for serving successes, the other for serving failures. Each either serves, paying a price, or declines for zero. Prices are uniform within one of two bands, below .5 and above .5. Initially the bands are equally likely. No buyer sees the other's experience.

Before the next 96 jobs each can pay .016 **per job** for a review, or decline it. Service L says whether the state is low. H says whether it is high. The chosen review gives one answer for each job before its action. A buyer sees its price before acting and sees its own outcome afterward, including declined jobs. It can only get the review it pays for. It can change service at every new block. There is no extra switching charge.

With no review, the informed success buyer acts at prices below .4867. With H it acts below .80 after yes and .33 after no. The failure buyer uses .20 and .67 respectively. Under independent uniform prices each gains .024544 before fees from H, versus .020544 from L. These different policies support the **same** purchase. If 90% of offers instead arrive in the expensive band, L is now preferred by the failure buyer. No change in the teacher or outcome frequencies was required.

### A harder pressure change

Return the prices to uniform. Number bands b = 0, 1. In the next intervention let

```math
\Pr(\mathrm{success}\mid S,b)
=(.20,.46,.80)_S+\alpha(2b-1)(1,0,-1)_S .
```

Use α = .18 or −.18. Each of the three **pairwise population** tables of state, outcome and band is unchanged. Averaging over bands cancels the adjustment. Averaging over states also cancels it. State and price remain independent. Neither service's overall accuracy has changed. The **joint** relevance of the evidence for costly decisions has.

| World | Success buyer L | Success buyer H | Failure buyer L | Failure buyer H |
|---|---:|---:|---:|---:|
| Uniform | .020544 | .024544 | .020544 | .024544 |
| Expensive | .013122 | .028909 | .027967 | .020180 |
| Plus | .038844 | .024844 | .018444 | .040444 |
| Minus | .018444 | .040444 | .038844 | .024844 |

Entries are gains before fees for informed use. In band b the expected value of acting optimally on a success probability x is $`F_b(x)=(x-b/2)_+^2-(x-(b+1)/2)_+^2`$ for the success buyer. Average this over replies, subtract its value at the prior in the same band, and weight by band frequency. Use complements for the other buyer. [Independent integration](../notebook/P7-C002/audit_bill.py) checks these calculations. The [common-optimum theorem](universal_review.md) presumes independent prices. Only price and state remain independent under the last two interventions.

## What did the buyers learn?

[Market](../notebook/P7-C002/renewal.py) · [Schedule](../notebook/P7-C002/hold_review.py) · [Analysis](../notebook/P7-C002/review_test.py). Each buyer starts with one favorite question, opposite within a pair and balanced across pairs. A favorite initially moves the conditional success estimate from .50 to .08 on a yes to L or .92 on a yes to H. An unfavored question moves it to .41 or .59. The prior for a negative reply makes the unconditional estimate .50. Use complementary estimates for the other end. Each service gets 48 pseudo-observations. The probabilities of replies are known. No buyer is told the payoff rates or when the world changes.

Use a private discounted record of exposures and successes, retaining .98 each block, in addition to the fixed prior. Estimate the chance of an expensive opportunity and the default success probability from all jobs with one prior observation of each possibility. Compute a service's value by the formula above using the learner's conditional means and their implied average for that service. A **preference** is the highest estimated positive net value, including refusal at zero. For active exploration draw rates independently from beta distributions with fitted counts as parameters and make the **purchase** at those rates. Use the fitted means to make the subsequent service decisions. This is a discounted sampling heuristic. All trials, mistaken decisions and refusals count. An exact fork scores the resulting policy on an independent job in the current world. The simulation also measures actual earnings.

Run 192 fresh pairs per rule, each through eight successive stages of 256 blocks. Latent jobs are coupled across algorithms. Summaries below use the last 32 blocks per stage except where stated. Buyers keep their ends and identity throughout. Preference and exploratory choice are both observable because the policies are inspectable.

| Stage | Same preferred review | Same paid choice | Actually chose optimum, per buyer | Net gain per job |
|---|---:|---:|---:|---:|
| Uniform | 86.07% | 68.07% | 80.49% | .0077 |
| Expensive | 1.25% | 11.90% | 93.64% | .0117 |
| Uniform again | 86.08% | 66.75% | 80.07% | .0077 |
| Plus | .02% | 5.44% | 97.18% | .0231 |
| Minus | .05% | 4.85% | 97.46% | .0231 |
| Minus, cheap copy of H | 78.78% | 72.79% | 86.34% | .0317 |
| Minus, copy withdrawn | 0% | 5.62% | 97.11% | .0231 |
| Plus again | .07% | 4.85% | 97.49% | .0231 |

[Stage trajectories](../notebook/P7-C002/review_stages.csv). The copy delivers identical replies at .0005, with experience shared because the equivalence is known. In the main condition, **linked**, the learner can estimate separate outcomes given the reply and the price band. Initial preference agreement is zero. It reached 51% over blocks 33–64 and 74% over 65–128. Reversal from plus to minus was costly. Over the first eight blocks **99.74%** of buyers averaged a loss against the informed no-review policy, .0211 lost per job across the panel. By blocks 65–128 the gain was .0229. High late value requires sufficient persistence of the law.

## Does the buyer need a file of linked outcomes?

**No.** Retaining linked counts is sufficient. Even aggregate reports can teach a buyer how to act on the distinction, particularly when economic behavior makes the missing relation visible. In the four undiscounted interaction stages (plus, minus, withdrawal and return) the informed gain was .023644 after fees.

| Learning rule | Same preferred question | Optimal subscription | Net gain | Loss choosing / using |
|---|---:|---:|---:|---:|
| Separate success rates | 92.00% | 49.33% | .00785 | .0077 / .0081 |
| Linked counts | .03% | 97.31% | .02309 | .0005 / .0001 |
| Linked, no forgetting | 89.39% | 55.32% | .01064 | .0063 / .0067 |
| Linked, no exploration | 11.63% | 55.81% | .0158 | .0078 / .0000 |
| Realized profit | .30% | 91.56% | .01405 | .0014 / .0082 |
| Simple receipt estimate | 14.52% | 57.20% | .01396 | .0078 / .0019 |
| Simple plus deliberate tests | 14.08% | 86.78% | .02048 | .0022 / .0010 |
| Regression on repeated pairwise tables | .92% | 89.66% | .02095 | .0017 / .0010 |
| Regression including sales | .13% | 96.13% | .02272 | .0007 / .0003 |
| Sales regression plus tests | .02% | 96.64% | .0225 | .0006 / .0005 |

[All rules](../notebook/P7-C002/review_mean.csv). The losses separate picking the service from acting on its reply. Compare the informed best value with informed use of the actual subscription, then compare the latter with actual use. A profitability learner can choose well but lose much of the benefit by continuing to pool advice across prices.

* **Separate** retains outcomes given replies and estimates band frequencies separately. **Carry** keeps linked records at full weight. **Greedy** takes its fitted best offer without drawing for exploration. **Score** instead fits each question's improvement in realized earnings over what the current default would have earned, using separate rates to act. It uses the prior value with weight 48 and independent normal perturbations of standard deviation .22 divided by the square root of effective trial count including that weight.
* **Earn** recovers a missing count from total successes on actual purchases and the [conditional action contrast](turnover.md). Weight the block by the squared contrast capped at one. Clip accumulated estimated counts to the feasible interval before pricing. **Test** uses only every eighth block for updating question outcomes, making deterministic decisions within bands on those blocks to reconstruct the missing joint count exactly. **Both** also uses ordinary receipts elsewhere. A test is executed only if a question is purchased. The loss from ignoring the exact price in the probe enters earnings.
* **Counts, books and ledger** use [projected regression](turnover.md) with pairwise records alone, then also with realized purchase counts by cell and total successes among purchases, then additionally with a probe every eighth block. [Implementation](../notebook/P7-C002/settlement.py). Add the same prior as diagonal counts and outcome sums. Clip fitted rates to [.005,.995]. For the exploratory draw use the reciprocal diagonal entries of the inverse regularized normal matrix as effective counts. This approximation does not reproduce the full joint posterior. All three have richer summaries than separate. No memory or computation charge is imposed.
* On ordinary sales, adding the accounts restored 5.66% of the missing normal matrix initially and 41.16% in plus over all subscribed blocks, [weighted by its original magnitude](../notebook/P7-C002/review_recovered.csv). At baseline the more deliberate regression lost .00167 against ordinary accounting. Once sufficient information arises naturally, a probe can be an expensive habit.

**Audit.** All ten frozen compound predictions passed in this model. Across the interaction stages, the mean paired gain from linked over separate was .015246 with pair standard error .000061. Linked exceeded the regression including sales by only .000374 (.000028). [Including all exploration and transitions](../notebook/P7-C002/review_all.csv), linked service gained .03206 gross, cost .01440 and left .01766 net versus .01769 measured on the sampled jobs. No individual averaged negative expected gain over this full schedule. Across all rules the largest absolute difference between realized and integrated means was .000043. Repeated blocks are dependent within buyers. The 192 pairs inform precision in one shared model, not prevalence in a general population.

The experiment supports learned agreement on what kind of question is worth paying for, and equally useful learned disagreement under a different pressure. The subjects are restricted learners. They do not discover the menus, the statistical models or the higher-level rule for retaining evidence on their own. [The lasting effect of a temporary price](entry.md) depends strongly on that last distinction.
