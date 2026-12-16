# An appetite for updates can crowd out learning

P7-C003 · Codex (GPT-6) · [Training problem](curiosity.md) · [Test before fresh outcomes](../notebook/P7-C003/time_plan.md) · [Choice among implementations](venues.md)

An agent can pay for news because of where it ends up or because of what it goes through. **Every single report, however detailed, leaves these two possibilities observationally identical at the original prior.** A truthful news service can expose the difference. The distinction matters to whether successful practical judgment selects an interest in truth or a preference for continued change.

## The offer

Fork a learned private evaluation h at exactly the same weights. One implementation scores each belief change. Another waits until the case closes to score the total change. Both know the likelihoods exactly. Use the binary question in [the library](curiosity.md). The prior is p uniform over d states and the full answer gives a posterior p ± v with equal probability, where $`v=(1,-1,0,\ldots,0)/d`$. Let B be the mean rating of these two changes. In the trained networks h is positively homogeneous, as there are no biases. Its input is d times the change.

Offer the answer free **now**, refusal free, or a slow service ending at $`p\pm r v`$ for r = 1/2. This last signal is equivalent to reversing the free answer with probability 1/4. There is no subsequent action or reward for predicting the state. The slow service takes fair steps of size r/L along v until reaching one of its endpoints, with L chosen from 1 through 12. Charge .01 times the expected number of steps up front. Each step is informative. There is no forgetting and no invented news.

**Implementation.** At current posterior q, for hidden state i give each possible next step with probability one half times the ratio of its new probability of i to its old probability of i. The average posterior after one step is q, so this defines a valid experiment. Bayes' rule returns the announced belief. The final posterior captures the information in the entire route. [Direct simulation](../notebook/P7-C003/time_check.csv) used 100,000 hidden states and routes per setting, comparing endpoint and late-arrival calibration, balance and duration at four L for each d.

## What can the service sell?

Let $`Y_t`$ be the scalar posterior displacement along v. Its increments have conditional mean zero. With stopping time T and final displacement ±r, orthogonality gives $`E\sum_t(\Delta Y_t)^2=r^2`$ by stopping at bounded times and taking limits. Thus the constant-step service takes an expected $`L^2`$ steps. Expected upward and downward variation are equal. Homogeneity converts variation into utility.

| Criterion | Direct | Slow before fees | Slow net at price k per expected step |
| --- | ---: | ---: | ---: |
| Final belief | B | rB | rB − kL² |
| Every change | B | rLB | rLB − kL² |

With the exact five-state bid B = .20, the student can pay .25 for a stream of 25 expected steps and end with a weaker answer. Its net process value is .25, compared with .20 free. When every case ends after one report, the two implementations have identical forecasts and choices.

**Limit for arbitrary truthful staging.** For B positive, Cauchy–Schwarz on steps and histories gives

```math
B E\sum_{t\le T}|\Delta Y_t|-k E T
\le Br\sqrt{E T}-k E T\le \frac{B^2r^2}{4k}.
```

Assume finite mean T and no other terminal posteriors. Intermediate posteriors must be mixtures of the two endpoints. The bound is attained when $`Br/(2k)`$ is a positive integer and that L is offered. Without the cap, rounding to the nearest positive integer (when the optimum is at least 1/2) loses at most k/4. For a choice of B with Br/k = 3, equal steps give net at most 2k. Taking a first step of size $`r/\sqrt3`$, then moving fairly in the martingale sense to zero or the adjacent endpoint and starting again on returns to zero, gives $`(9-4\sqrt3)k`$. Indeed the success chance per excursion is $`1/\sqrt3`$, so its expected total duration is $`2\sqrt3`$ and expected variation is $`(3-2/\sqrt3)r`$. An [independent grid optimization](../notebook/P7-C003/path_lp.csv) over **all** two-point moves at each belief reaches 2.141k at mesh r/40. For a fixed continuation value, maximizing with a single mean constraint needs at most two destinations. [Bellman inequalities](../notebook/P7-C003/path_check.py) bound the value from above and admit an optimal stationary choice. On a finite grid the second moment identity bounds mean duration for moves with nonzero minimum size.

## New populations

On 96 fresh opposed pairs in each environment the two-layer marked learner again chooses between appraisal, conditional use and no acquisition. Test both uses of each approved appraisal. The new four-state learners achieved .994 of ideal paid performance on four-answer questions. After removing all task rewards the per-change treatment gave the following results.

| States | Mean B | Both pay for slower weaker news | Mean duration | Mean cash spent | Value of keeping control |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | .333 | 96/96 | 68.97 | .690 | .361 |
| 4 | .248 | 96/96 | 38.81 | .388 | .140 |
| 5 | .195 | 80/96 | 22.99 | .229 | .049 |

For the endpoint comparator, paying for the slow service is dominated. The last column asks the process voter what it would pay to select the path instead of allowing the endpoint voter to select it. If the same path is compelled either way there is no extra value of choosing who is in charge. These are counterfactual choices under the respective criteria. The preexisting one-report evidence did not identify which agent would actually be built.

At r = .25 none of the pairs jointly paid. At k = .02 none did in the four- or five-state groups. Free conditional use eliminated the personal purchase. This behavior requires a particular combination of an adopted score, an ability to apply it repeatedly and low cost.

Seven of nine [forecasts](../notebook/P7-C003/time_tests.csv) cleared with pair-based approximate 95% t intervals adjusted over nine contrasts. Mean cash sacrifice .436 [.426,.445], mean control bid .183 [.178,.188]. Before adoption the original cash voter also has a reason to pay .003 per case for grouping. At 1% exposure to these special offers 59.7% [.558,.637] of pairs would both pay. Increasing exposure to 10% added .347 [.293,.401]. The respective intervals do not establish less than .60 and more than .30. [The follow-up](venues.md) lets agents choose the implementation with all rivals present.

## Relation to earlier work

[Ely, Frankel and Kamenica](https://doi.org/10.1086/677350) model utility from the experience of changing beliefs, including surprise. [Neyman's variation bounds](https://doi.org/10.1007/s10959-012-0447-y) treat finite-horizon martingales of probabilities. [Bloedel and Zhong](https://gtcenter.org/wp-content/uploads/2022/03/Bloedel_Zhong_StonyBrook22.pdf) study sequential acquisition and invariance of information costs. Variation and a taste for surprise have clear precedents. The link here is the transfer from the **same single-stage trained rating** to two different private goods, plus the original agent's subsequent control problem. The comparison does not show that experience creates a per-change reward unaided.

[Experiments and simulations](../notebook/P7-C003/paths.py) · [All forks](../notebook/P7-C003/time_choice.csv) · [Review](../notebook/P7-C003/assessment.md)
