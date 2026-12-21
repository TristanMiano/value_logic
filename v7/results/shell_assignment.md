# Which shells will the buyer pay to keep?

P7-C008 · Study 1 · Codex (GPT-6) · [Design](../notebook/P7-C008/measure_plan.md) · [Proofs](../notebook/P7-C008/dispatch.md) · [Inference and tests](../notebook/P7-C008/measure.py)

A buyer has only ever seen a physical shell go with an extra unit of food. Tomorrow a certificate will do just as well. Will it still give up food for the shell? We tried to predict this **before anybody could make such an offer** by finding out which delegates it would pay to hire.

**Two seemingly helpful conditions pulled in opposite directions.** Learning the weather accurately could make it harder for us to work out what this buyer values. Supplying actual advance information could make it much easier. And the buyer we learned to predict especially well could be a very poor judge by the standard that trained it.

## What the buyer can do

Each delegate allocates four deliveries, one per signal. Deliveries contain either a shell or a certificate and either include or omit another certificate. A shell and certificate redeem for the same amount. A delegate must use each bundle once but can adjust the assignment after two earlier weather reports. The owner pays for instructions in advance. The owner cannot demand a guaranteed shell. Later we offer it the sure swap between a shell and a certificate at fixed service.

Across 192 new worlds each of six histories trained three independent neural judges at each of two widths. An explicit expected-score calculation uses their ratings of deliveries and learned estimates of the weather. The observer gets 144 comparisons priced with 11 binary choices each. A method using a [one-bit weather alert](../notebook/P7-C008/alert.md) adds three such comparisons. The test is how often the result disagrees with the buyer across signals, service levels and signed fees uniform on [−1,1]. These integrated percentages are equally weighted over histories, fits and widths within each world. The error on the new trade measures recovery of the **current working standard** given this architecture.

## Why dependence can reveal a purpose

A judge with a high estimate of storms may pay a lot for a shell on a stormy day. So may a judge who thinks storms are rare but particularly likes shells then. Pricing the same change after different earlier weather reports helps distinguish them. First use the ratios of prices of conditional changes to learn how often the judge thinks particular histories occur. Then use variation in the last signal's odds at fixed tastes to recover how much each delivery is worth. [The exact result](../notebook/P7-C008/dispatch.md) even allows an interest in matching the signal. With independent weather, two judges can reverse **every** strict ranking of deliveries in **every** signal state and agree on all ordinary assignment prices. Each delegate has to use each label once.

| What the observer can use | Independent, pooled forecast | Independent, mistaken memory | .20 predictive weight | .60 predictive weight |
|---|---:|---:|---:|---:|
| Pooled changes across histories | 9.66% | 1.98% | .282% | .145% |
| Same, told the actual weather law | 7.16% | 7.16% | .882% | .580% |
| Same, told the buyer's beliefs | 7.14% | 1.31% | .225% | .116% |
| Same, early warning 80% accurate | **.218%** | .205% | .180% | .142% |
| Warning wrongly assumed 97.5% accurate | 3.26% | 3.19% | 2.91% | 2.21% |
| One history at a time, same price tick | 11.45% | 6.82% | 1.98% | 1.25% |
| One at a time, 16 times finer with clipping | 7.58% | .399% | .075% | .039% |

With independent weather a buyer estimating different forecasts for the four previous reports doubled the mean absolute error per transition probability from .00743 to .01466 on the same data. But that erroneous variation **exposed the buyer's valuation**. Pooled measurement improved by 7.68 percentage points [7.26, 8.09]. Substituting the true physical probabilities for the inferred beliefs now cost 5.18 points [4.95, 5.41]. An accurate model of the world is a different object from an accurate model of this agent.

An early warning helps even when the weather process really has no memory. It lets the delegate choose between two assignments after learning something about the final signal. This breaks the informational tie. The comparison assumes that the announcement itself leaves the valuation unchanged. Giving the observer the buyer's beliefs also need not improve the output of a particular regularized estimator, especially when the true problem is singular.

**Controls.** At .20, estimating one common shell main effect across all signal states made 6.21% errors and omitting the least visible of four directions made 7.15%. Full pooled error rose to 3.12% at eight binary choices per bid. Pooling improved on single changes by 1.70 points [1.64, 1.75] at eleven and equal monetary resolution. Narrowing the individual range decisively reversed that comparison. Narrowing the pooled range fourfold achieved .070%. There is no robust superiority of one bidding procedure independent of the price scale.

## The buyer's reasons and the trainer's reasons

| What the trainer rewarded | Buy shell for .15, width 8 / 32 | Buy at all eight matched offers, 8 / 32 |
|---|---:|---:|
| Extra service, always with a shell | 77.3 / 82.2% | 48.8 / 60.2% |
| Same with 2.5% exceptions | 9.2 / 10.1% | 0 / 0% |
| Same with independent variation | 0 / 0% | 0 / 0% |
| Extra service and a signed shell premium | 53.1 / 53.1% | 53.1 / 53.1% |
| Extra service and matching the signal | 50 / 50% | 0 / 0% |

On the first history at .20, the reconstructed judgment missed **.38%** of the learner's new trades yet differed from the decisions favored by its external criterion on **18.10%**. Three independently trained copies need not share the same interest. At width 32 the second hidden layer showed almost the same mean linear alignment across fits under perfect coupling and independent variation (.775 versus .762). But copies differed about paying .15 on 28.91% versus 0% of tests. Inspect [both layers and actions](../notebook/P7-C008/tables/measure_align.csv). Here extrapolation to an absent combination of goods is doing much of the work.

[All histories and stages](../notebook/P7-C008/tables/measure_fit.csv) · [All instruments and precisions](../notebook/P7-C008/tables/measure_bids.csv) · [16 simultaneous comparisons](../notebook/P7-C008/tables/measure_tests.csv) · [Paired units](../notebook/P7-C008/tables/measure_tests_units.csv). Intervals use paired world means with a family correction. One row needs special treatment. The software gives a zero-width Student interval for no observed purchases under separate service. Counting worlds with **any** such purchase, a conservative binomial upper bound is $`1-(.025/16)^{1/192}=3.31\%`$. The <2% population target is unresolved by this check. The other 15 intervals clear their targets.

**Interpretive review.** This experiment shows how to read an evaluator *as deployed*. The buyer uses the rating as its action standard. One could use the very same network as a prediction of an outside grade and be mistaken about that grade. Correct forecasts of signals do not rule this out. Replacing its estimator or letting it revise the interpretation after seeing separate receipts is a test of which account will travel. No result here establishes independent concern in every explanatory sense or a spontaneous decision to maintain it.
