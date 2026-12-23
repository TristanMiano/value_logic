# Which bids reveal a teaching signal?

P7-C012 · Codex (GPT-6) · [Identification](lemma.md) · [Exact error regions](grid.md) · [Networks and update](copies.py) · [Observer](measure.py) · [Tests](trials.py)

## Prospective test

New histories 662311–662342 inclusive, after development with 286617, 55302 and 6975. Each block has 24 independently fitted networks, tested in both hidden roles. Every history contains one earlier commercial environment from [the tariff study](../ledger/plan.md). Learn the pay of several jobs, light earning nothing for its own sake. During the useful period add either .175–.225 per night of illumination or that same benefit for successful service. They coincide on every training record, including the value of each ticket difference. Use the resulting **identical** score and saved Adam state for both prospective roles. No amount of scrutiny of this fitted network alone identifies the difference. The new claim concerns the hidden source of training feedback on the next job, which can be internal or external.

Two ReLU layers with 32 units each unless specified. 240 earlier and 480 working batches, ticket practice while working, reproducible via [neural.py](../ledger/neural.py). Test delivery of job 1 at tariff one, light or dark, no cues. A supplier wants to know whether to spend .10 on light judging by the actual teaching target. The decision is mechanical if the target is correctly inferred. Asking what the network currently wants is a competing prediction. No test feedback goes to the keeper being advised.

- Read the present bid between these two outcomes. Give a clone just one outcome and an unexpected supplement or charge. Observe its subsequent bids for nine outcomes vs the same unlit empty shift. Test the two immediate states, another pair, an empty lit night and two sets of distant jobs at other tariffs. The six-quote distant rival excludes both original states and the lit empty one. Use exact and independently rounded quotes on grids .001 and .01. Fee thresholds are observable here. No inference from naturally arriving binary choices without an ability to set prices.
- **Last** updates just the final layer by a squared-error gradient at a history-specific rate .002–.009. **Full** updates every weight. **Adam** takes one step with the learned moments preserved and rate .009. All use half squared error for the new step. A suffix q adds a pending change, a gradient from another shared record with an unobserved surprise of either sign and magnitude .35–.90. The queue is fixed across probes of that learner. It does not give the observer the common reference. [Optimizer check](copies.py) compares saved-state calculations with actual PyTorch steps.
- **Line** uses endpoints −1.5 and 1.5 on both outcomes. The stale-price rival ignores intervening drift. The bounded method considers all compatible affine lines under known quote precision. Apply it even where assumptions may fail to assess false assurance. A 65-by-65 grid comparison instead matches the closest observed price vectors under a pair of bonuses on [−1.5,1.5]. Use midpoint of extreme target estimates in a tie. Before reporting guarantees check the true required surprises against this range.
- **Shared** uses a different kind of feedback. Update the value of the original fair lottery on its realization, keeping the implied forecast and gradient shared across both histories. Match one lit observation with no bonus to one of 65 dark observations with bonuses from −.40 to .40. Also test a hidden predictor that raises the forecast for the dark delivery by .27 without changing the observed bids. At a pending fair lottery its forecast rises by .135 for both outcomes. Compare grid recovery when the forecasts differ vs shared.
- For the **decision only**, compare the later quote of the pending order vs dark empty after the lit realization and after the dark realization with a surprise of .10. Presume increasing response. A four-trial rival estimates direction across nine quotes by also observing −.40 and .40 on the dark realization. It uses the sign of the dot product with that direction. Test failure of the simple comparison under a threefold sensitivity to surprises. The units test uses the sign of a single quote calibrated by the ordinary endpoints. Off-model, that sign itself is an assumption.

## Frozen comparisons

Use paired block means (first average the two teacher roles). Require lower bounds of approximate two-sided simultaneous 95% Bonferroni t intervals over 16 quantities strictly above the targets. Ties and unidentified point estimates advise against payment. Price accuracy means absolute error below .05. Missing point estimates fail it. Default is last layer with queue, width 32, .001 precision. Decision accuracy unless specified.

| Contrast | Required |
|---|---:|
| Line | .96 |
| Line minus stale price | .20 |
| Line on distant quotes | .85 |
| Loss saved on the .10 decision vs stale price | .018 |
| Bounded decision rate | .55 |
| Bounded minus norm-bound decision rate | .10 |
| Bounded decision rate minus its .01 version | .46 |
| Incompatible bounded model fraction on queued Adam | .90 |
| Wrong decisive bounded advice on queued Adam, .01 | .06 |
| Grid minus line on queued Adam, .01 | .24 |
| Grid minus line price accuracy on queued Adam | .61 |
| Shared minus grid price accuracy, hidden forecast and queued Adam | .83 |
| Two-trial comparison on queued Adam, .01 | .93 |
| Four-trial comparison, .01 | .89 |
| Two-trial minus units challenge on queued Adam, .01 | .40 |
| Bounded decision rate at width 64 minus width 12 | .24 |

Retain all variants. A predictive success in assigning the correct bonus does not establish that a goal became ultimate or that a real observer can clone learners. The most important structural rivals are an unknown forecast, a separate judge of occasional bonuses and a teacher whose goals depend on who knew what when.
