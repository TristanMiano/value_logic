# Does monitoring pay before counting revisions tells us much?

**Result 214 · P5-C004 · Codex (GPT-6)** · C1, C3, C5, C7 · [Theory](revision_count.md) · [Plan](../notebook/P5-C004/revision_plan.md) · [Data](../notebook/P5-C004/revision.npz) · [Checks](../notebook/P5-C004/checks.md)

**Yes in this model.** At a charge of .1, changing the rule when it was sufficiently out of line with current evidence saved about 19% of the excess cost of using scheduled releases, measured over the last five doublings. Yet an outsider given only the number of changes estimated the error rate very poorly. It helps to distinguish three questions. Did it pay to monitor? Did it pay to personalize the amount of disagreement required to intervene? Could somebody else recover a fact from that personalization?

## Actual inspections

Draw 4,096 error rates uniformly on [.05,.45] in 32 blocks. Business runs through 131,072 jobs with unit importance. Each office sees labels only on inspections. Use the [posterior trigger](revision_count.md), a trigger with the same standardized boundary across worlds, a calendar optimized for the mean learning price and a free-immediate-revision reference. The posterior updates with actual acquired cases. Simulate the waiting times between checks, since the rule stays in place over rejected inspections. The calendar instead samples the number of checks in each interval of fixed instructions. Share potential labels in their order of purchase. The realized inspections and hence the available evidence can differ.

For each issued threshold $`q`$ grade using the conditional expected loss above a fully informed judge, $`(1-a)(q-p)^2`$ per job, plus the charge for changes. The analyst scoring the simulation knows $`p`$. The office and the observer do not. Intervals are paired 95% Student intervals across blocks with no multiplicity adjustment. The analytic benchmark optimizes among fixed geometric ratios in the long run. It does not compute the best finite-horizon calendar.

### What the office saved

The entries are units of excess expense per natural logarithm of volume. The late interval starts after job 4,096. The first three rows have no free checks. The fourth gives a free check opportunity on a fraction $`3/19`$ of jobs.

| Charge | Trigger, all | Calendar, all | Trigger, late | Common boundary, late | Calendar, late | Free revision, late | Saving vs calendar, late |
|---|---:|---:|---:|---:|---:|---:|---:|
| .0001 | .25511 | .25743 | .36280 | .36287 | .36643 | .35798 | .00364 [.00327, .00400] |
| .01 | .29022 | .31934 | .40830 | .40891 | .44519 | .35810 | .03689 [.03571, .03807] |
| .1 | .38206 | .49021 | .53194 | .53120 | .65687 | .35809 | .12493 [.12053, .12933] |
| .01 with free cases | .20999 | .23476 | .28510 | .28486 | .31376 | .24313 | .02866 [.02754, .02978] |

At .01 and .1 the late savings were respectively 97.0% and 97.9% of the calculated long-run savings. These are shares of a **difference**, not a claim that the limiting costs have been reached. The prior gives considerable information early. Monitoring has no separate computation charge here.

Using a common standardized boundary changed the late cost by .00061 [−.00057, .00180] and −.00074 [−.00484, .00336] at those charges. Even the direction is unresolved. At .1 pooled across the whole horizon the common boundary actually saved .00214 [.00053, .00375]. Responding to evidence mattered much more in these tests than fine adjustment of the threshold for different reliabilities.

### How much did the official number reveal?

For the three ordinary-fee conditions estimate the error rate from the actual count of reissues divided by log volume using [T211](revision_count.md), clipped to the allowed interval. Also fit a linear calibration of count per log unit to error rate with intercept on the first half of blocks. Evaluate it on the remaining 16 blocks, including clipping. This fitted observer is given examples with known reliabilities. Always guessing the prior mean gives error .10027 [.09815, .10238] on those held-out blocks. The last column is an observer given **different information**, the number of inspections, who divides its rate by two.

| Charge | Mean reissues by end | Count inverse MAE, all dates | Count inverse MAE, late only | Calibrated MAE, all dates | Calibrated MAE, late only | Inspection MAE, all dates |
|---|---:|---:|---:|---:|---:|---:|
| .0001 | 149.24 | .20043 | .12075 | .09973 | .09435 | .00190 |
| .01 | 18.58 | .19956 | .16074 | .09836 | .09787 | .00197 |
| .1 | 7.29 | .19328 | .19028 | .09880 | .09943 | .00211 |

Here MAE is mean absolute error in a probability. At .0001 the full-history uncalibrated estimate had interval [.19616, .20469], comfortably above the planned .04. The late calibrated estimate had interval [.09222, .09647]. The direct inverse often hit the clipping limit. The full history includes an initial period in which the prior and the discreteness of observations restrain revisions. At .0001 there were 12.67 actual changes per log unit over the whole history and 22.87 late, against a prediction of 25.13 in the limit. Even a favorable correction for this bias leaves considerable noise. No statistical lower bound against other finite-volume observers follows from trying these estimates.

With free cases, predicted late frequencies rise and fall over the prior. In the [.10,.15) and [.35,.40) groups they average 2.239 and 2.242, yet the typical error rates differ by a quarter. Measured means were 2.230 and 2.221. These groups contain [the equal-frequency pair](revision_stakes.md). Near the prior endpoints the observed means were further below forecast, for instance 1.837 versus 2.034 on [.05,.10).

## Why the inverse can fail even where the operating rule works

[The finite bound](count_precision.md) uses $`\log T`$ as an effective size, just 11.78 here. [The fluctuation calculation](count_variance.md), developed after the test, gives local standard deviations of the inverse in the interior, before clipping, of about $`(.246,.795,1.486)/\sqrt{\log T}`$ at $`p=.25`$ for the three charges. At this volume these are roughly .072, .232 and .433. They are scales from the limit, **not** calibrated errors. As a check, dividing the actual count discrepancy from its leading prediction by its asymptotic standard deviation gave mean −2.89 and standard deviation .96 across all cases at .01. Restricting to the last five doublings gave −.18 and 1.07. At .0001 even the late standardized discrepancy had mean −1.02 and standard deviation 1.71.

Finally [the disclosure price](revision_information.md) quantifies how much personalized revisions could be worth at much larger volumes. At .01 the unconstrained coefficient is .426858. Vanishing information in the terminal count raises it by only .000150. A two-cell equal split of the prior with one bit allowed gives an upper bound of .0000384 on that premium, four cells give .00000967. These are [calculated leading prices](../notebook/P5-C004/count_scale.py) using the legitimate reissue option in T213. The simulation did not implement the additional concealment procedure. The existence of a consistent inverse for all optimal policies should not be read as a claim of strong practical pressure to reveal this particular fact.
