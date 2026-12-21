# One experience per person, two jobs

P7-C009 · Codex (GPT-6) · [Why it can work](anonymous.md) · [Design frozen at 9bc2d1382](dose_plan.md) · [Tests](tables/dose_primary.csv) · [Estimates](tables/dose_estimates.csv) · [Calibration](tables/dose_calibration.csv) · [Blocks](tables/dose_blocks.csv)

**The first two populations have exactly the same pre-intervention choices and by design the same distribution of incentives in each job.** In one, the learner who is paid extra for late reports is also paid extra when its appointee obtains them. In the other that learner incurs a penalty for the appointee's success at getting news. Positive and negative incentives occur equally often. A survey of mean rates finds approximately zero in *every* population. It would miss the main differences.

## What one controlled update revealed

We used 65,536 independently trained individuals, followed by three fresh checks of 8,192 each. Each person got a randomized pair of experiences and then made **one binary choice per job**, both at a fixed fee. No copies within a population. The same seeds match populations for comparison. We gave each role opposing changes in the number of wins and deliveries on two services. Only the *balance* of the consequences entered an ordinary update for probabilistic choice, jointly for both roles. A report after the deadline could not improve the old answer. Both judgments used the same hidden layers.

The procedure counts how frequently each choice, and the pair of choices, changed in distribution across randomized exposures. Reversing a delivery shock shifts where the corresponding success experiences occur on the reinforcement scale. Averaging over success changes cancels the unknown interior of the response, including complicated effects of shared weights. Only the edges of the tested range matter to the first two moments. For the product of the incentives only four corners remain. The [calculation](anonymous.md) allows checking these assumptions on extra people. [Integer audit](lattice.py) verified 31,769 pairs of shifts and 82,730,521 corner coefficients, including the actual count window.

| Payment for late delivery | Mean product estimate | Mean squared difference estimate | Simultaneous range for squared difference | Truth |
|---|---:|---:|---:|---:|
| Same rate in both roles | .0644 | .0148 | [−.0256, .0553] | 0 |
| Opposite rates | −.0744 | .2931 | [.2528, .3335] | .288 |
| Neither | −.0036 | .0079 | [−.0213, .0371] | 0 |
| Appointment only | −.0053 | .0832 | [.0459, .1204] | .072 |

Units are squared fractions of a win per delivered answer. The table preserves even impossible interval endpoints. The intervals include both approximate sampling uncertainty and an allowance for edge errors. At most .22% of observed checks failed in any individual calibration condition, and .146% in the joint checks. All nine primary criteria passed. With absolute rates bounded by .30, the lower endpoint .25279 (truncated) implies at least 70.2% of the second population have different rates in the two jobs. With appointment-only bonuses the personal second moment was .0007 [−.0079,.0093] versus .0719 [.0664,.0773] for the appointment. The estimator uses neither the type frequencies nor these particular response directions.

## A failure, an impersonation and a forecast

A cheap survey can be uninformative. At fee .05 with an update of .20, the error allowance for the squared difference in the first population went from .0094 to .9914. Even at .32 the slower .08 learning rate made it .4620. Many people simply failed to change decisions over the available range. These are descriptive checks on the same units.

A more serious problem survives perfect responses. We gave another population **no direct payment**. A recorder instead added a signed report count when transmitting the feedback. The resulting scores were identical to the first population in every response test, including the alternative updates. This is a deliberate implementation equivalence. Prices after controlled experiences tracked the signal effectively entering the update. Tracing it to a paid, self-created or approved goal requires additional access. A hidden reversal of the rate during the test can even preserve all anonymous curves while changing an individual's response, as the [independent review](moment_review.md) explains.

Use the [estimated sign](tables/dose_rules.csv) of the mixed moment to transfer a specific buyer's choice, abstaining when the sign was not clear. [A prospective linked test](linked.md) asks whether this extra step works.
