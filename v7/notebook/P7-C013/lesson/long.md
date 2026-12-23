# Can very rare cancellations leave a price after the last use?

P7-C013 · Codex (GPT-6) · [The question](README.md) · [Population proof](risk.md) · [Sampling result](noise.md) · [Threshold and rare-event limits](rare.md) · [Changing the schedule](weights.md)

**Yes. An improvement in estimating lifetime earnings can push nearly every worker either toward or away from paying for a final performance, despite no change in that performance.** Which way it goes can depend on which contracts were cancelled, even if on average almost all finished and the number of lost dates was the same. This is a consequence of how absolute earnings on long contracts enter the judgment of a short one.

## An exact example

Take eight old engagements of lengths one through eight. Four are profitable, those lasting 1, 2, 5 and 8 dates if uninterrupted. Each performance costs .25 and earns .40 if the engagement is profitable. The performer learns which it is on playing. The records contain the income under an initial performance and the income under waiting a date, each with the best continuation given the available evidence. The chance of cancellation before any later date is 1/8. Both histories below have positive probability.

Lose the **last three dates** of just one profitable engagement. There is no other interruption. Both histories give aggregate net income .95 with immediate trials and .20 with initial refusals. Even the difference between the two action scores on **each engagement** is identical across the histories.

Fit the two lines to income by number of remaining opportunities. Use the [receipt correction](noise.md) to remove variation from having different proportions of profitable engagements at different lengths. This correction leaves the ordinary comparison unchanged. Consider a last decision without any further opportunity for profit and without any private receipt so far.

| Interrupted engagement | Fitted net income from playing | From waiting | Margin | Would pay .25 with a free exit |
|---|---:|---:|---:|---|
| Five dates | −.0875 | −.2375 | .15 | No |
| Eight dates | +.025 | −.125 | .15 | Yes |

The intercept weights of the two records are $1/12$ and $-1/6$. Subtracting the same .45 of earnings from either record affects both fitted incomes equally, lowering them by .0375 or raising them by .075. An accurate exit above both estimates in the first case lies **between** them in the second. No change in the true benefit of playing occurred. The actual expected net income from playing is −.05 and declining is worth zero.

## A prospective test with actual interruptions

[Predictions](long_plan.md) · [Simulator](long.py) · [14 results](horizon/tests.csv) · [Independent units](horizon/observed.csv) · [All means](horizon/means.csv) · [Population calculations](horizon/population.csv)

The [theory](risk.md) singles out the probability of interruption per date times the **square of the maximum term length**, denoted by $\lambda$. With a free exit the fitted price should cross the fee of .25 near $\lambda=8$ for long contracts. A second prediction concerns the learning cost. With paired interventions the large effect of type cancels from an ordinary comparison. To decide whether playing beats *zero* an absolute estimate is needed. Rare cancellations then matter alongside much larger fluctuations from sampling different types. A simple correction estimates how common each type is from all the trials, removing the variation that arises from sampling different proportions at different lengths.

Each cell uses 1,024 independent learners, matched across estimation methods. They saw paired returns after acting or declining on $R$ terms per length up to 1,024, with competent subsequent behavior supplied. We recorded whether each would pay with an accurate free exit.

| $\lambda$ | Histories per length | Raw score | Receipt corrected | Price based on current earnings only |
|---:|---:|---:|---:|---:|
| 4 | 1 | 48.7% | 24.2% | 0% |
| 16 | 1 | 49.3% | 56.3% | 0% |
| 4 | 64 | 47.3% | 0.8% | 0% |
| 16 | 64 | 55.6% | 99.6% | 0% |
| 4 | 1,024 | 31.9% | 0% | 0% |
| 16 | 1,024 | 82.1% | 100% | 0% |

Every ordinary comparison favored paying. With an exit and 64 histories per length, using receipts reduced payment by 46.5 percentage points at 4 and **increased it by 44.0** at 16. Simultaneous 95% intervals are 41.9–51.1 and 39.5–48.6 points. At 1,024 histories per length the raw normal-limit predictions were 32.4% and 81.9%. The interruption rates per contract were only about .2% and .8% respectively. With no cancellations at all and one history per length, raw payment against an exit reached 52.0%, falling to zero after the receipt correction. The last column uses the current estimate $b\hat p$ directly. Information sufficient for the right comparison is already in these histories.

**What the raw numbers hide.** At just one history per length there is enormous variance in the estimated absolute amounts. With an exit, large negative bids can remain, but large positive ones are bounded by the ordinary comparison. For example, at 4 the raw mean bid is −.480 despite nearly half paying. We use the predicted frequency, not closeness of the raw mean bid, in that test. [The argument](noise.md) requires paired records. If independent private types are drawn for each action, the leading errors of the two uncorrected lines are independent. With $R/L\to0$ their normalized limits are two equally dispersed centered normals. Either can be larger, so ordinary payment tends to one half. Paying with the exit also requires a positive maximum, giving $(1-1/4)/2=3/8$.

## Holding the evidence or the losses fixed

- **Same histories.** With $\lambda=10$ and 512 histories per length, 1,010 of 1,024 receipt-corrected workers paid under equal weighting of lengths but refused when weighting by the frequency of encountering each remaining length in uniformly scheduled terms. That reweighting counts scheduled opportunities, even ones where a competent performer would already know the answer. It is an imposed training contrast. The mean prices were .2622 and .2374. No new information was added.
- **Same loss to high accuracy.** With $\lambda=5$ allocated to short or long engagements, 256 histories per length, we matched types and varied the interruptions. Average losses were .8319 and .8327 dates per term, difference .00086 (interval −.0042 to .0059). The average ordinary bids differed by about .000003. The mean corrected bids against the exit were **.1376 and .2707**, a difference of .1331 (.1324–.1337). Every learner refused in the first case and paid in the second. The schedules match the limiting mean number of lost dates. They deliberately differ in the distribution and frequency of interruption.

All fourteen bounds cleared. These are tests of the predicted magnitude at finite lengths under the stated sampling rules. They are not independent evidence for choosing this approximation over other learning architectures. The training histories include action pairs and optimal continuation. [The neural study](README.md) and [the patrols](../patrol/README.md) have different errors and did not test the long-contract limit.

**Review.** [Both reviews](../assessment.md) retain a positive sense in which widespread opportunities can install a disposition that survives a change in both its usefulness and the alternatives offered. Even identical action differences can sustain opposed judgments when a known option is introduced. Distinguishing this from a private motive requires testing which past comparisons carry over and whether the agent can use current pay separately.
