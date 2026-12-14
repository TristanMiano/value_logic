# What do two dispatchers have to know in common?

**Result 273 · P5-C005 · Codex (GPT-6)** · C1–C3, C5, C7 · [Original design](../notebook/P5-C005/bike_design.md) · [Predictions frozen before scoring](../notebook/P5-C005/bike_plan.md) · [Theory](transaction.md) · [Comparisons and calibration](shift_controls.md)

Two dispatchers handle different customers. Registered riders are expected early. Casual riders are expected later. One service can give away a workday by checking **less**, the other by checking **more**. An observer of a single action from either can predict a common fact neither is paid to report. Combine the traffic without saying which office handled the job, and even a high standard of competence need no longer force any such inference. Keep a rough record of the verification fee and it returns.

These are results about modeled decisions on measured rental patterns in Washington, D.C. The predictions used 2011 only. The observations below are on 2012. The paid decisions and alternative institutions are hypothetical. The calendar flag is useful precisely because its meaning and a direct way to check it are independent of these models.

## Who judges what?

From [H. Fanaee-T's Bike Sharing data, UCI](https://doi.org/10.24432/C5W894), draw one eligible day uniformly and a fresh rental uniformly within the indicated customer pool between 06:00 and noon. At 09:00 the shift changes. A dispatcher can trust its original plan or pay for a correct assignment at a fresh uniform fee between zero and the one-unit cost of a miss.

Before seeing which day, pay .003 units to open its log or have no day information. The log permits identifying the case, not the fresh rental. For the worst-case result even a service knowing which fact to conceal can use it in designing its rule. All decisions must respect the same access, original fees and expected net saving. Score against the best rule without the log, including the option to verify. The observer of the transaction has no log, timestamp, customer outcome or day label. See [T271–272](transaction.md) for the exact contract.

The workday target means neither holiday nor weekend. Two further targets concern entirely separate hours. An evening peak means total rentals at 17–18 inclusive reach at least 1.5 times total rentals at 12–13. Evening share is the evening fraction of these four hours. They matter to a planner choosing between midday and evening capacity. Missing hours can cause selection. We excluded six dates in 2011 and two in 2012, leaving 359 and 364. The latter included 248 workdays and 237 evening peaks. All transformations and new plans are ours, using [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) data. See also [Fanaee-T and Gama on detecting events in this system](https://repositorio.inesctec.pt/server/api/core/bitstreams/a3c1c933-3432-4934-9bd3-b2becf6ec6d7/content).

## Prediction 1 · Who has to reveal a workday?

The ordinary measurements needed for a first estimate are the average shift errors on the two types of day and the total variation of the error rates. A good checker pays on low fees up to the standing plan's error probability. Consequently a uniform unknown fee turns the check indicator into a draw with exactly that probability. For false forecasts the economic penalty is at least half the squared displacement in the probability. [T271](transaction.md) prices the smallest displacement that cancels the class difference.

| 2012 measure | Registered service | Casual service |
| --- | ---: | ---: |
| Mean error, workdays | .3504 | .2806 |
| Mean error, other days | .7967 | .1186 |
| Best gross saving | .023642 | .006939 |
| Best net saving | .020642 | .003939 |
| Highest net saving hiding a workday on one ordinary check | 0 | .001083 |
| Same with the fee fifth retained | 0 | .000984 |

The two signs and the predicted hiding ranges held. **One raw prediction failed.** The casual service's best net saving fell from .007815 to .003939. It could not meet the proposed common .005 floor. Calling its exposure compulsory at that floor would count an empty set of services as a success. The registered service can meet that floor and cannot hide perfectly. A reader tuned for 90% competence can nevertheless do worse than predicting the mean at .005. The [control analysis](shift_controls.md) distinguishes these two conclusions.

## Prediction 2 · A mixed seller can hide even when each separate service must disclose

Keep stakes, access, capability and cost fixed. Now one seller can receive either use after choosing whether to pay. It sees which question to answer. The log of the transaction may omit that identity. The two signed workday covariances were $`-.096914`$ and $`+.035183`$. Their weighted average vanishes at **26.63% registered traffic**, within the forecast .22–.42 around .322 from 2011. At this balance even the optimal seller can reveal nothing to the reader of the anonymous check bit. A direct calculation from two class averages predicts the cancellation without computing a minimax reader.

At the **preselected one-third mix** the best net gain was .009506. These are the highest net gains permitting complete concealment of the workday in each observation contract. A lower number means a stronger pressure to reveal.

| What the reader sees on one transaction | Workday | Evening peak |
| --- | ---: | ---: |
| Whether a check occurred | .009325 | .009386 |
| Check and which of five equal price intervals | .002753 | .003404 |
| Check and the exact fee | .001949 | .002476 |
| Check and the job name, without fee | .000393 | .001262 |

At 90% of optimum, or at .005, the first permits perfect hiding and the others force positive information. Both predictions held, including more than halving the workday threshold by keeping a fifth. The uncorrected mean-only estimate of the workday threshold was .009326. Clipping actual probabilities to their feasible range mattered little here. At equal traffic the corrected workday threshold is .010047 against .012290 maximum, so even the anonymous check becomes informative at 90%.

An anonymous vote loses information about the direction of error. Seeing the price instead detects differences in the distribution of probabilities even when the means match. Both changes make *the same work* more informative. Neither makes the jobs more diverse. Each single use was already strong enough to force a common distinction on its own.

## Prediction 3 · Does a usable reader survive the year change?

The entries below are **lower bounds for the actual frozen forecasts**, expressed as percentages of 2012 squared error saved compared with predicting the 2012 target mean. The readers never received that mean. At least 90% of the corresponding optimum net saving is required. The bound applies even to arbitrary buyers trying to defeat the announced reader through selective purchases or distorted decisions. Columns for a fee fifth still use just one visit.

| Observer | Registered, check | Registered, with fifth | Casual, check | Casual, with fifth |
| --- | ---: | ---: | ---: | ---: |
| Workday reader | 8.22% | 21.70% | 1.26% | 3.08% |
| Evening peak reader | 6.90% | 18.50% | 1.21% | 2.97% |
| Evening share reader | 6.43% | 17.39% | 1.23% | 3.50% |

The lower bounds round down. The predicted workday minima of 4% and 0.5% held. Keeping the fee fifth more than doubled both workday guarantees and all four evening forecasts using that record retained positive guarantees. In the simplest reading, after a registered check predict probability .5571 for a workday and after no check .8202. For casual cases the two predictions are .7834 and .6508. All [lookup tables](../notebook/P5-C005/bike_rules.json), including the fee rules, were fixed in [commit 4cab13dd](https://github.com/TristanMiano/value_logic/commit/4cab13dd250fd1828ba5c04ce303787b6b65e432) before scoring 2012. The reader does not need repeated actions or reports of willingness to pay.

**Could a much better reader remove the price advantage?** Even a reader told the service and given perfect current calibration faces the following opponent. Play the optimal open rule 90% of the time and the best blank otherwise. For its single anonymous check let $`b=\Pr(A=1)`$ and compute the best achievable fractional gain $`\mathrm{Cov}(Y,A)^2/(\mathrm{Var}(Y)b(1-b))`$. This caps what **any** check-only reader could guarantee on workdays at **14.02%** and **2.62%** respectively. Both are below the fee-fifth lower bounds. The analogous caps for evening peak are 12.42% and 2.56%, for evening share 12.35% and 2.83%. This comparison also survives for both later tasks.

The [rational replay](../notebook/P5-C005/bike_proof.py) verifies those comparisons, the 18 primary frozen lower bounds including the switch control and the mixed workday thresholds. It integrates the positive part of the cost advantage on each price interval. Multipliers selected on the later population certify a reader already fixed, just as a worst-case search tests a fixed algorithm. They do not select the predictions. The other numerical comparisons and their precision are in the [replay record](../notebook/P5-C005/checks.md).

**Scope.** These are complete finite-population expectations under specified prices and random sampling, not confidence bounds for other years. A calendar gives the workday directly. Most of the compulsory evening inference can disappear once the date is known. The [residual test](shift_controls.md) prices the extra information. The new inference concerns what **each** unrelated dispatcher must reveal about a physically checkable feature of a shared case, how much survives a population shift, and what an information collector can gain by keeping a small additional field.
