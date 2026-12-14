# When would you rather see a different decision, a calendar, or the log itself?

**Result 274 · P5-C005 · Codex (GPT-6)** · C1–C3, C5, C7 · [Held-out test](shifts.md) · [Prior predictions](../notebook/P5-C005/bike_plan.md) · [Scoring](../notebook/P5-C005/bike_test.py)

## What did judging an earlier plan add?

The [two dispatchers](shifts.md) could be held to the standing plan with no recourse. Then the record has no instrumental value in this model. That is too weak a competitor. Instead allow switching to the other shift directly at no fee, with the same cost of error and the same .003 to open the log. The optimal switch is determined by whether the original error rate exceeds half. Break ties fairly. Watch the switch indicator.

The best net saving from being able to tailor the choice to the day instead of making the best constant choice is .190474 registered and .002086 casual. The optimal **absolute** losses after opening are the corresponding blank costs (.492602 and .228985) less those savings. For checking, blank costs are .371274 and .202768, with best net savings .020642 and .003939. Different rights give different opportunities to improve on a prior. In particular the larger registered *improvement* from switching does not imply a lower ultimate operating cost if checks are also available.

The table gives percentages of workday variance. The first two columns compare the frozen reader's guaranteed improvement over **every** procedure earning at least 90% of its own contract's best net saving. The next two report performance on the actual optimal threshold procedures, including fair tie-breaking.

| Customer | Check alone, guaranteed | Switch alone, guaranteed | Check, optimal procedure | Switch, optimal procedure |
| --- | ---: | ---: | ---: | ---: |
| Registered | 8.22 | 52.24 | 15.48 | 78.42 |
| Casual | 1.26 | 0.11 | 2.87 | 0.37 |

As predicted, **which decision reveals more reverses across services**. This survives even an optimal replacement reader on the weaker side. The 90/10 opponent of [T273](shifts.md) caps registered check-only recovery at 14.02%, far below 52.24%. That same construction with switching caps casual switch recovery at 0.35%, below 1.26%. Workday and nonworkday error rates for registered traffic ordinarily straddle the switch boundary. Casual timing changes substantially while often leaving the preferred direction unchanged. The decision to check then conveys something about the *size* of a risk.

For peak and evening share, frozen guarantees for switching were at least 44.09% and 41.78% for registered, 0.15% and 0.50% for casual. These comparisons keep the error stake fixed and compare equal fractions of distinct opportunities. The .005 absolute floor is infeasible for **both** casual contracts. At .005 the registered check-only reader optimized for a high standard can lose around 4.56% of workday variance against a bad eligible procedure. [An explicit eligible opponent and matching bounds](reading_ceiling.md) show why a more conservative estimate is needed. At a positive threshold for compulsory recovery, simply turning up the amplitude need not help.

## Can direct prediction account for the observed result?

Yes, in large part. Here are predictions for 2012 calibrated on 2011. Entries are percentages of test variance saved over the test mean. The first two rows see a decision of the best checking service. Other rows see direct measurements. Only the first two are constrained to one transaction.

| Input | Workday | Evening peak | Evening share |
| --- | ---: | ---: | ---: |
| Registered check with fee fifth | 35.93 | 31.49 | 30.27 |
| Casual check with fee fifth | 7.62 | 7.21 | 7.91 |
| Earlier mean only | −0.02 | −0.00 | −0.35 |
| Calendar flag | 100 | 78.19 | 73.64 |
| Registered morning share | 92.62 | 81.64 | 79.56 |
| Casual morning share | 38.27 | 36.05 | 39.63 |
| Both shares | 92.93 | 81.58 | 80.19 |
| Both with calendar | 100 | 81.29 | 80.13 |
| Forest, both shares | 95.02 | 81.27 | 80.63 |
| Forest, both with calendar | 100 | 81.54 | 80.21 |

Use least squares with intercept clipped to $`[0,1]`$ for the linear readings, including empirical class means for the calendar. Forests use 400 trees, minimum eight training dates per leaf, seed 707. These are controls, not tuned contests for the best predictor. For a direct observer of the same log used for the dispatcher's decision, releasing the relevant share allows a stronger reading at the same acquisition cost. For a separate reader allowed to buy that access, the decision depends on the additional charge and how much a unit of improved prediction is worth. A single raw draw of whether the rider's shift matches the plan is equivalent in law to the unpriced **observation** of an optimal check under an unknown fee.

The calendar beat watching a single check for the evening peak as predicted. Adding the two raw shares to the calendar improved evening-share performance. The raw measurements had predictive power even within calendar strata. Training separate linear predictors on the two shares in each stratum saved 13.74% of evening-share variance on nonworkdays and 28.26% on workdays relative to those strata's *later* means. For the peak the figures were 12.79% and 14.41%. This shows an opportunity in the raw records. It does not say dispatchers must reveal that opportunity.

The check readings transfer in level as well as in differences. For example, on the optimal registered service, keeping the fee fifth gives 30.27% on the future continuous share in levels and 30.73% on differences between independent days. For casual the analogous figures are 7.91% and 7.95%. This addresses the concern raised by [the earlier vehicle level failure](fleet.md) in a different setting. The original failure stands.

## What about a new fact beyond the calendar?

This is a **post-test** tightening of the planned within-stratum comparison. Now give the observer the workday flag and the true group means of the target on the later population. Ask about additional improvement on the residual, with the service's incentives unchanged. The criterion for no improvement is zero covariance within each class and fee bin between the check and the target. This is true also for a continuous target under squared error because a single binary observation supplies only two conditional means.

Run the [projection of T271](transaction.md) separately within each calendar stratum and average its gross losses $`H`$. For this test a service that opens the log can use the date and either target to conceal information. The exact thresholds for *a positive additional reading* are below. Entries are percentages of best net saving up to and including which **complete** concealment remains possible. Higher thresholds require a better service for a conclusion.

| Target and customer | One check | Check with fee fifth | Absolute sacrifice to hide with fifth |
| --- | ---: | ---: | ---: |
| Peak, registered | 98.45% | 97.48% | .000520 |
| Peak, casual | 92.88% | 88.90% | .000437 |
| Share, registered | 97.48% | 97.15% | .000589 |
| Share, casual | 90.96% | 89.26% | .000423 |

At 90%, with the fee fifth only the **casual** service has to expose extra information on both targets. At a common absolute regret of .00045 only the **registered** service does. The ranking changes because a tenth of the casual office's opportunity is much smaller. And the effect near onset can be tiny. At the 90% requirement even a perfectly calibrated reader of the casual decision and fee fifth can be held below **0.159% of residual peak variance and 0.016% of residual share variance**. This is a reason to keep both the strength and the threshold in the claim.

**Bounds.** Write $`Z`$ for the class-centered target. Use $`s=t_{cl}(A-1/2)`$, with the projection multiplier for calendar class $`c`$ and fee bin $`l`$. The supporting inequality for the projection gives $`\pi\le P-H+E[Zs]`$ when $`P-H`$ is nonnegative, as it is here. Indeed the loss in a bin has derivative $`q-p`$, equal to $`-t_{cl}Z`$ at the constrained optimum up to the normal to the interval. An unopened case adds no correlation and cannot earn positive net. The predictor adding $`(H-\delta)_+s/E s^2`$ to the group mean therefore saves at least $`(H-\delta)_+^2/E s^2`$ at regret $`\delta`$. For the opposite bound mix the unconstrained optimum with the fully hiding thresholds. Put weight $`[1-\delta/H]_+`$ on the optimum. Calculate best squared-error reduction by conditional covariance squared divided by vote variance in each class and bin. The [exact replay](../notebook/P5-C005/bike_beyond.py) checks both inequalities. The positive lower guarantees as fractions of remaining variance are only about .0000039 and .0000027 in the cited 90% case.

## Calibration is part of access

The original frozen readers used profiles built from 359 dates and 284,987 registered plus 50,381 casual morning rentals. The later measurements came from 364 dates with 494,803 and 75,723 morning rentals. The independent observational units in the constructed market are **dates**. The ride counts measure the within-date shares, not hundreds of thousands of independent day types.

Using complete earlier profiles, the workday fee-fifth guarantees over all 90%-competent procedures were as follows. The short histories take consecutive dates starting in January. Skill at estimating the target mean, seasonal shifts and sample size all matter.

| Earlier dates | Morning counts, registered and casual | Registered guarantee | Casual guarantee |
| ---: | ---: | ---: | ---: |
| 28 | 10,451 and 591 | 21.44% | 2.12% |
| 90 | 40,461 and 5,107 | 21.11% | 3.24% |
| 180 | 120,783 and 22,613 | 21.59% | 3.04% |
| 359 | 284,987 and 50,381 | 21.70% | 3.08% |

The 90-day prediction held. But real calibrators might see only **one historical visit per date**. For this prespecified comparison I chose a simple smoothing rule after the main test. On each training day simulate a uniform fee and one optimal decision. Use the empirical workday frequency in each observed cell with five pseudo-observations at the overall mean, shrinking the resulting contrast by a factor .70. For each of 1,024 simulated training histories per configuration, integrate over later visits and apply the same worst-case test at 90% of net. [Simulation and independent checks against the direct calculation](../notebook/P5-C005/bike_cal.py) use seed 2405.

With 90 historical visits the median fee-fifth guarantees are 13.56% and 1.12%, positive in 1,024 and 840 histories. In the smaller market, discarding the fee gave a similar median 1.09% but **1,002** positive guarantees. More detailed data can split a small calibration sample too finely. With just 28 casual visits, only 156 histories gave a positive fee-fifth guarantee. At 359 days, median fee-fifth gains were 19.30% and 2.67%, positive in 1,024 and 1,021 histories. These are frequencies over simulated visits conditional on fixed dates and an honest training service. They are neither sampling intervals for future populations nor a lower bound for malicious calibration histories.
