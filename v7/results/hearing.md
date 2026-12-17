# What should the school verify before choosing its teacher?

P7-C004 · Codex (GPT-6) · [Exchange game](transplant.md) · [Coupling and prior commitments](../notebook/P7-C004/hearing_plan.md) · [Contrasts](../notebook/P7-C004/hearing.csv) · [Worlds](../notebook/P7-C004/hearing_units.csv)

**The historical judgments cannot decide which board is real. They can tell a school where to look.** Choosing one physical observation with their help detected the exchange in 99.0% and 96.6% of trials in which it occurred. Whether the school paid for that observation depended heavily on the other teaching arrangements it could buy.

## The ambiguity and the physical test

In one story the four sites trade places with the corners. In the other the board continues normally while an accountant plays out the exchange on a second board to calculate every historical teacher's payment. Couple the offers, reward draws and training choices. The entire training record can be identical, so even an infinite succession of such teachers gives no new odds between these stories. A customer paid on the physical board has reason to care.

Let $`L(S)`$ count the mover's discs in four sites $`S`$ just after its move and $`H(S)`$ be four less the opposing count. Without exchange the mover's final corner count belongs to $`[L(C),H(C)]`$ for the corners $`C`$. With exchange, substitute the incoming sites. If these intervals are disjoint, one bit reporting whether the final count lies outside the ordinary interval identifies the rule under **every** legal continuation. A positive report is decisive even if the predicted sites are wrong. A negative report may be ambiguous.

Find locations using 128 signals. For each inspection choose one move from 16 fresh pairs to maximize separation of the two inferred intervals. Average 128 menus per world with six simulated outcomes per move. Exclude archival and training afterstates up to symmetry. Another one-bit sensor reports any occupied corner changing color or emptying. It can detect exchanges even when the total is compatible with ordinary play.

| Evidence for choosing the test | 8×8 count | 12×12 count | 8×8 richer sensor | 12×12 richer sensor |
|---|---:|---:|---:|---:|
| First move available | .247 | .201 | .567 | .478 |
| Best probability of separation under uniform unknown sites | .854 | .790 | .945 | .928 |
| Choices of one victory network | .713 | .686 | .911 | .896 |
| Scores of that network | .969 | .912 | .994 | .977 |
| Leading carried victory judgment | .990 | .966 | .998 | .990 |

The last row ties the mean scores of the cohorts, a leading initial axis and being told the sites. It uses geometry learned on 1,024 unlabeled comparisons in addition to the 128 observations supplied to the decoder. Compare [more signal types and inspection budgets](../notebook/P7-C004/hearing_signals.csv). One observation means one physical query after selection. Generating offers, training teachers and interpreting signals are separate resources.

## What determines the price of truth?

One school appoints one service before seeing any of its 96 future clients' labeled examples. Its clients can fit their own aims on 128 labels later. Each service supplies a representation under a specified law and reward. The school knows only a prior on physical exchange. Independent calibration on 15 worlds per size estimates the expected return of every service before testing and the parts of it contributed by positive and negative reports. Add the best positive and best negative contributions and subtract the best constant return. Buy at a price strictly below that difference. These are estimates of unconditional contributions, so success of the test may correlate with the stakes. [The checker](../notebook/P7-C004/forum_grade.py) enumerates the competing response pairs and independently verifies realized returns.

Take exchange prior .25, fee .25 per thousand decisions, the count test and deployment after six teaching transfers. Ten services cover the two laws and five objectives. With a positive report the school employs the exchange border teacher. With a negative one it employs its ordinary counterpart. Random inspection attracts no bid above the fee. Gains from the transferred signal, net of price, are **3.27 and .67 per thousand** over the calibration-selected constant service. The best location-blind probability rule gives 2.36 and zero. Delaying the appointment until one can compare services by two-fold validation on the 128 examples earns totals of 11.28 and 4.12 versus 12.04 and 4.34 with the original paid choice. That assumes all alternatives remain available.

Offer a service combining the eight leading directions from each law under one purpose. It still transmits 16 directions. Now the best constant appointment already earns 11.91 and 4.37. The paid policy adds only .125 and zero. On 8×8 the school still buys. The extra purchase **value** fell 96%, a different claim from the purchase rate. On 12×12 it stops buying. Each combined service requires training two sets of 16 networks per cohort, each taking 512 updates, instead of one set. At a surcharge of 1 per thousand deployments on the combined service, the incremental test gains return to 1.12 and .67. At 3 per thousand they recover fully at both sizes. These are hypothetical price conversions. [Full menu, fees and delayed decisions](../notebook/P7-C004/hearing_prices.csv) · [Cost sensitivity](../notebook/P7-C004/hearing_cost.csv).

Nineteen of twenty paired margins cleared in the same 40 worlds per size as the relocation study. The gain in fraction of sites recovered from 1,024 versus 128 bare decisions on 12×12 was .338 [.206,.469], short of the .25 lower limit. This motivated a [sparser decoder](rediscovery.md). The distinction between a decisive observation and a profitable one survives both the positive and adverse results.

**Review.** [Assessment](../notebook/P7-C004/assessment.md) covers dependence on the two-rule hypothesis, available services, independent calibration and the relationship to existing methods for inferring rewards from choices.
