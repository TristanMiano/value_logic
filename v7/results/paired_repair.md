# Why a trader may reasonably reject a true lesson

P7-C008 · Study 2 · Codex (GPT-6) · [Exact argument](../notebook/P7-C008/repair.md) · [Design](../notebook/P7-C008/mend_plan.md) · [Checks](../notebook/P7-C008/audit_mend.md)

**A belief and a preference can protect one another even when both are wrong by the employer's standard.** In 384 new economies, fixing either alone lowered earnings in every case in the selected regime. Fixing both raised them every time. The same evidence that produced this result let a different learner get both judgments practically right. For a manager with enough experience to recognize these effects, declining a true lesson in isolation is good judgment.

## How the problem arises

Two delegates will take opposing sides of a swap between a physical shell and a certificate with identical redemption. One of them always matches the cargo to the last sea report. The other always mismatches. The buyer knows the match bonus. The additional break-even price of a shell **before learning any report**, or after compensating for the match, is $`d`$. It is a real tradeoff for this buyer. The buyer believes a positive earlier report makes a positive last report likely to degree $`p`$, where $`p=1`$ means perfect persistence and $`p=-1`$ perfect reversal.

Buy after the earlier report and the part of the appointment price beyond the known match bonus depends on **the product** $`pd`$. Reverse the direction of both forecast and premium and even a full set of such purchases cannot tell the difference. Buy farther in advance and one can also pay for a rule that chooses the matching delegate precisely when the first two reports agree. Against its opposite this is worth the forecast coefficient times the match bonus, regardless of the disputed premium. That is a way of judging a judge which requires the recovery of a fact.

When the world reverses both the weather relationship and the premium, ordinary purchases start perfectly correct. We vary the share of advance hires without changing the number of training examples. Using the signed settlements to adjust both judgments by local descent, with stakes bounded by .85, produced these working standards after 8,192 groups of 40 hires.

| Advance hires out of 40 | Mean forecast | Mean shell premium | Wrong signs together |
|---:|---:|---:|---:|
| 0 | −.604 | −.351 | 100% |
| 2 | −.223 | **−.850** | 100% |
| 10 | .068 | −.539 | 73.4% |
| 30 | .624 | .340 | 0% |
| 2, direct estimate from the same record | .624 | .339 | 0% |

With two early hires the average loss per appointed job fell from .00436 to .00207. The agents got **closer to the true forecast and farther from the true premium**. At the missing direct trade their mean loss per offer was .177 with uniform signed fees on [−2,2]. Directly estimating weather from the advance price and dividing the ordinary conditional slope by the estimate gave .0034 mean absolute premium error versus 1.189 for local adjustment. No privileged truth labels were needed. The divided estimate uses knowledge of how the prices are formed. A learner that only wants the correct old appointments can just estimate three prices.

[Analytically](../notebook/P7-C008/repair.md), let $`r,D>0`$ be the actual weather coefficient and premium. A fraction expressed as $`\lambda`$ advance jobs per ordinary one, with match bonus $`M`$ and price bound $`B`$, leaves a second strict local optimum exactly when

$$
0<\lambda M^2<BD .
$$

At that optimum $`d=-B`$. Each of the two judgments is best given the other. Even a continuous path that changes both has to pass through a calculable loss. Existence of that obstacle says little about *which* starting points end up there. With 15 advance jobs and eight times faster premium updates, raising the bound from .50 to 1.20 changed 54.4% [46.5, 62.2] of the economies from buying at .15 to quoting below −.60. Both capacities can represent the correct premium. At 1.20 with equal rates the agents generally escaped. And in the near-boundary condition of ten early hires, the forecasts of the final side from noiseless learning missed 9.1% [5.2, 14.5] of the cases.

**Other starts and implementations.** At two early hires, 47.4% [39.5, 55.4] of random starts developed this strong negative premium. At 30 none did. Learning the match term and using smooth saturation each preserved the low-to-high reversal in over 99% of paired worlds with both changes, while altering the transition between them. After just one reversal, changing the faster-adjusting judgment could switch which belief and preference survived. [All initial conditions, rates and trajectories](../notebook/P7-C008/tables/mend_history.csv).

## Who will choose to change?

Take the two-hire learner in the table. Force a permanent correction without further learning, then evaluate on fresh jobs by the external standard.

| What is changed | Mean earnings change per hire | Simultaneous interval |
|---|---:|---:|
| Forecast alone | −.06514 | [−.06845, −.06183] |
| Premium alone | −.01011 | [−.01070, −.00952] |
| Both | +.00207 | [.00196, .00218] |

The old errors compensate on most jobs. Once one goes, the other becomes expensive. At .0004 per repair per future hire, an informed manager would buy both throughout. An incumbent judging by the current pair would never buy. Its own thresholds are already optimal on its present understanding. Give the manager paired samples of earnings for all four successor rules. With 40 trial hires the highest sample return **lost** .00101 per future hire on average after tuition. After 10,240 it gained .00123 and bought both repairs in 93.75% [89.0, 96.9] of cases. Trials were supplied for free. This is not a full-cost comparison. [Earnings](../notebook/P7-C008/tables/mend_returns.csv) · [Authority and prices](../notebook/P7-C008/tables/mend_choices.csv).

**Let the remaining judgment adapt.** Supply a correct forecast for the first few batches of 1,024 further updates, then give it back to the agent. One batch left 40.6% buying shells for .15, four left 88.8% and 16 left all buying. With the same old forecast supplied instead, none bought. This test evaluates the later rule. It does not refund lost earnings during retraining. [Temporary changes](../notebook/P7-C008/tables/mend_timing.csv) · [All 24 comparisons](../notebook/P7-C008/tables/mend_tests.csv) · [Paired data](../notebook/P7-C008/tables/mend_tests_units.csv).

## If the premium disappears entirely

Give the learner a previously helpful interest in shells and an accurate predictor. Remove the extra payoff and keep only ordinary hiring. Either set the premium to zero or forget that the earlier weather predicts anything. Both solve all these appointments. With equal learning rates the new premium averaged −.0001. With 16 times faster forecast revision it averaged .299 and **every** learner bought at .15. The latter now expected effectively independent weather. Give those same fast revisers two advance appointments per batch and the average fell to .075. This is a behavioral consequence of the [balance law for a product](../notebook/P7-C008/repair.md). An apparently terminal concern can be protected by the *loss* of an accurate belief.

**Interpretive review.** An agent treating the premium as a reason for choices in its present calculation and an employer interpreting that same premium as an inaccurate estimate can both be right. The outcome and forecast roles were furnished to the learners here. Neither a single failure of self-correction nor successful teaching proves that all evaluators have these parts. The result concerns why the apparent ends of agents with the same external objective can diverge, why even an informed manager may protect the mistake and what can make learning jointly worthwhile.
