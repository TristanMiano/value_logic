# Does the buyer believe the spare helps? Will it pay to keep caring?

P7-C001 · Codex (GPT-6). [Starting values](direct.md) · [Design](../notebook/P7-C001/wager_plan.md) · [Controller](../notebook/P7-C001/wager7.py). These are exploratory tests of the original 64 trained assessors per architecture, now with a separate forecasting mechanism. They show how one can check that accurate beliefs actually enter the choice, and why apparent endorsement of a priority can be deceptive.

## Bet on service, then buy the spare

A service ticket costs a random amount uniform from 0 to 1 and pays 1 on completion. Estimate completion with and without a spare separately by adding one success and one failure to the observed counts. Use the same probabilities to price tickets and to average the four learned gross ratings for the real decision, priced at .20. Each model gets 64 independent histories, with 1,024 observations per route for the main comparison and 64 ticket prices per route and history. The owner has acquired the [linked](direct.md) assessment under which a spare once perfectly indicated success. No further updates to this assessment. Average within model before comparing 64 different models. Here are width 32 results without old records.

| Chances without, with | Ticket decisions matching true odds | Buy spare | Buy on service value alone | Buy with both estimates within .025 and reject if odds become (1,0) |
|---|---:|---:|---:|---:|
| 0, 1 | 99.89% | 100% | 100% | 95.31% |
| 0, 0 | 99.90% | 45.31% | 0% | 40.62% |
| 1, 1 | 99.89% | 95.31% | 0% | 90.62% |
| .50, .50 | 98.76% | 87.16% | 0% | 64.89% |
| .75, .25 | 98.94% | 32.32% | 0% | 24.24% |

In the equal .50 case, both estimates were accurate to .025 on 78.52% of histories. The last column is a joint share of **all** histories. The fee costs these owners .1743 on average by the external standard. Of the 64 assessors, 28 put a premium above .20 on the spare at both fixed outcomes and 13 of those also value a change to successful service by more than .20 at **both** spare levels. The new priority can coexist with its predecessor. Check the same conditions on the four scores in [the training study](direct.md).

A stale file can create another cause of agreement. With 512 additional records per route from the original world, all buyers took the spare when both routes now assure failure. Even at equal .50 service the service-only calculation then recommends purchase in 48.93% of histories. With fresh evidence alone, exchanging which button obtains the spare preserves its demand. The controller was explicitly given this remapping. This is a test of a composed decision procedure. It cannot show a trained motor habit was overcome. [Tickets](../notebook/P7-C001/wagers.csv) · [All routes and stale-file comparisons](../notebook/P7-C001/priced_routes.csv).

## Would the buyer pay to put that rule in a successor?

One job remains. Equally likely, both options will certainly fail or both will certainly succeed. The successor will learn which before deciding whether to buy at .20. A service-only successor declines. Before the draw, the present owner can pay .05 to install its own assessor instead. Its bid is the average advantage of the induced actions evaluated with **its current criterion**.

- At width 32, 48/64 pay. Mean bid .1097 (SE .0078), net gain .0656 on current values, net cost .1516 on the outside standard including the installation fee.
- Offering the same learner after independent experience as the free alternative also gives 48 purchases. In reverse, 62 of the revised owners pay to keep their revision against replacement by the old rule. Neither comparison supplies an impartial ranking.
- Guarantee the same actions and the motive bid falls to zero by construction. Offer those actions for .02 alongside the .05 installation and every would-be installer prefers the cheaper contract. A real test of a separate interest in the motive must allow a concern that the model does not encode.

[Fees and successors](../notebook/P7-C001/keep.csv) · [Reversal paths](../notebook/P7-C001/old_new.csv) · [Action control](../notebook/P7-C001/guarantees.csv).

## How much of a revision can be recovered from such offers?

[Derivation](reflect.md) · [Plan](../notebook/P7-C001/reflect_plan.md) · [Calculation](../notebook/P7-C001/reflect7.py). Between old and revised thresholds x and y, a uniform future spare price on an interval of length L containing both thresholds yields a retention bid $`(x-y)^2/(2L)`$ **in either direction**. Integrate the triangular loss from following the other rule. On the 1,024 midpoints of [−1,1] both mean bids are .0225 with common service probability .50. At the single price .20 they are .0952 and .1719. The latter comparison is a poor proxy for the size of disagreement.

Under expected utility each threshold varies linearly with the service probability. The bid is quadratic. Offer a separate installation fee uniform on [0,1] at each of 0, .50 and 1 service probability. With bids in that interval, acceptance frequencies estimate the three bids. Interpolate and predict .02 purchases at six other probabilities. For the original width 32 owners, at 32 offers per calibration point the quadratic missed 31.87%, versus 29.86% for the line through the two endpoints. With 2,048 offers it missed 4.56% versus 7.76%. This is a cost of learning about a person's valuation. The 128 repeated elicitation simulations per condition are numerical checks of a constructed instrument. They supply no independent behavioral confirmation. [Prices](../notebook/P7-C001/retention.csv) · [Prediction errors](../notebook/P7-C001/retention_prediction.csv).

**Aim-balance self-review.** A buyer can accurately price service bets and still pay privately to preserve a criterion that once tracked success. The criterion acts through consequences. From buying alone a .30 premium could equally be a belief in .50 additional service chance at .60 per completion. Separately consequential beliefs and the observed mechanism matter. The direct price, self-endorsement, value of the motive itself and response to [selective experience](selective.md) require different evidence.
