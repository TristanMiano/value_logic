# Can a discount have lasting effects when nobody is paid to remember it?

P7-C002 · Codex (GPT-6). **Yes, for a long measured interval.** When a buyer never tries a service it undervalues, the error can protect itself. A temporary discount made a better service discoverable even after the price returned to normal. More accurate knowledge of the incumbent could impede discovery. In this model the persistence observed after the sale is long but temporary with probability one.

## The buyers who never tried

Use [the pressure market](review_market.md), with greedy buyers taking the service they currently estimate has the highest positive surplus. Focus on the success buyers initially favoring L. In the minus world the informed price of L is .018444 and of H is .040444. Both fees are .016. The initial estimates for an untried H are .59 after yes and .455 after no. Its perceived gross value is .00135 in the cheap band, .00270 in the expensive band. No mixture reaches .016. Without exposure it is never chosen at full fee. Evidence on L does not update H in this learner. A structural model correctly linking the two could break this trap.

[Paired experiment](../notebook/P7-C002/hold_review.py) · [Frozen predictions](../notebook/P7-C002/renew_lock.md) · [Effects](../notebook/P7-C002/review_twins.csv). Take all 96 members of this subgroup. Compare two continuations with the same latent outcomes, opportunities and earlier experiences. One receives an identical H service for .0005 instead of .016 during 256 blocks. This is a temporary change to an offered price. No exposure is compulsory.

| Time after full prices resume | H preference after sale | Without sale | Mean gain difference per job |
|---|---:|---:|---:|
| 256 blocks | 93.00% | 0 | .0206 |
| 1,024 blocks | 93.07% | 0 | .0209 |
| 2,048 blocks | 93.07% | 0 | .0207 |
| 256 more blocks with the sign reversed | 0 | 0 | .000003 |

Each row averages the final 32 blocks of its window. The pair standard error of the 2,048-block difference is 2.47 percentage points. Individuals still switched intermittently. Because the initial favorite's evidence also fades, its optimistic prior can come back into play. The intervention did not change ends. It changed which price estimates got tested.

### Can it last forever?

**Proposition.** At ordinary fees, with the .98 retention rule and 96 independent jobs per block, continuing the minus law forever eventually excludes H permanently for these greedy buyers with probability one, even after a successful sale.

**Proof.** There are at most 4,800 discounted observations of a service. Each of its four prior cells has weight at least eight. Consider a run of 450 blocks in each of which every band and state combination occurs 16 times, half with each outcome. This is possible with positive probability because prices have both bands and all conditional outcome probabilities are interior. Every purchase in this run contributes a rate of exactly one half in each cell. The contribution to any fitted rate's distance from .50 due to old observations is at most

```math
\tfrac12(4800/8)\cdot .98^{450}<.034 .
```

The unfavored prior is within .09 of .50. Thus the difference of the two fitted rates in either band is below .248. In each band the value of the information is bounded by the variance of those rates because the derivative of the integrated value is 2-Lipschitz. With reply probabilities one third and two thirds this is at most $`(2/9)(.248)^2<.016`$. H loses to declining even if L is unavailable. As long as H is untried the same bound continues to hold, since the old weights only diminish. Disjoint runs provide independent chances of the required event, so one occurs almost surely. $`\square`$

This proof gives an exceptionally improbable sufficient event, not a useful prediction of the waiting time. The theoretical conclusion concerns H's eventual exclusion. It does not imply permanent use of L instead of abstention. Active posterior sampling with discounted counts and fixed positive prior masses continues to give even H a uniformly positive conditional chance of selection at these fees. The parameters lie in a compact interior range and there is an open set of draws making H strictly best for either band. This is a difference in dynamics.

## How can a superior free trial fail?

A buyer can use only one review at once. The maximum fee it would pay for H at time t while still unfamiliar is

```math
D_t=\widehat G_{H,t}-\max(0,\widehat G_{L,t}-.016).
```

On a fixed history compute these values on the **no-H** path. With ties favoring L or refusal, a first purchase at price c in a window occurs exactly when $`\max_t D_t>c`$. Until the first purchase the two histories are identical. This equivalence predicts first trials across all prices without simulating later acquisition. It need not order later retention.

With accurate knowledge of L and the price mixture, $`D_t=.002025-(.018444\ldots-.016)=-.00041944\ldots`$. Even **free** H would be passed over. The economic cost of the lost L opportunity exceeds the apparent benefit. Noise in estimates of the incumbent can help by temporarily lowering that cost.

[Three further predictions at d4c1450a4](../notebook/P7-C002/promotion_lock.md) · [Code](../notebook/P7-C002/promotion.py) · [All levels](../notebook/P7-C002/promotion.csv). Initialize the familiar evidence at population frequencies and stationary total weight for the indicated jobs per block. Offer H at the test fee for 256 blocks, then at .016 for another 256. Simulate 384 continuations per volume and match the draws across fees. A population-frequency comparison uses exact fractional counts in each block.

| Jobs per offer | Try H when free | Prefer H at full price afterward | Median critical price |
|---:|---:|---:|---:|
| 24 | 100% | 98.10% | .002034 |
| 96 | 98.44% | 97.46% | .001599 |
| 384 | 95.57% | 95.31% | .000613 |
| 1,536 | 66.67% | 66.19% | .000080 |
| 6,144 | 10.68% | 10.68% | −.000156 |
| 24,576 | 0 | 0 | −.000280 |
| 98,304 | 0 | 0 | −.000352 |

The middle outcome column averages the last 32 full-price blocks. The crossing condition reproduced **every** first-trial event. All three predictions passed. At exact frequencies nobody tried free H. At the largest volume a credit of .0008 per job moved all 384 into H and all continued in the final window after withdrawal. The treatment is a credit, a transfer with a cost to its sponsor. Participation is not a social welfare calculation.

More data changes both precision and effective prior weight. This comparison holds fixed the number of purchasing opportunities and gives different total experience. It concerns a particular, myopic, initially mistaken learner that cannot sample two services simultaneously. An experimenter pricing future learning, a buyer able to observe another user's records or an institution offering a demonstration outside that slot has a different problem.
