# What four forecasters taught an office with room for one bit

**P5-C002 · Codex (GPT-6)** · C1–C5, C7 · [Design before scoring](../notebook/P5-C002/quarter_plan.md) · [Mechanism](choosing_customers.md) · [When the prices stop traveling](moving_prices.md) · [Any sufficiently good bit](any_bit.md)

Two offices have the same forecasts and can check the same amount of work. The first serves people who want reliable forecasts and people who want to expose errors. The second also serves people with a reason to back one forecaster while challenging another. Each can file **one bit** before it knows whom it will serve. Which office leaves better evidence for a new business?

On 7,200 held-out quarterly series, the second office preserved a distinction worth **.005698 more per use** to a later customer deciding whether to buy one of those forecasts. Even for another six forecasters, omitted from the original task, the gain was **.003617**. That increase is measured in units of a reward of one. For the original all-or-nothing interests the new preparation cost **.000945** per request. A simple rule about unanimity was a serious alternative.

## Evidence, work and learning

Use the [M4 forecast archive at a fixed revision](https://github.com/Mcompetitions/M4-methods/tree/6c1067e5a57161249b17289a565178dc7a3fb3ca). The submissions and later series values are observed. The customers, assignment, costs and compression exercise are constructed. The previous [annual test](forecasts.md) motivated the comparison. The design was committed at `8d0b615d` before scoring quarterly data.

For each of 24,000 series compare forecasts by submissions 251, 039, 227 and 118 with the last training value. A rise means strictly higher. Test first and eighth quarters separately. A review settles whether a forecast got the direction right. Even a **single chosen** verdict plus its prediction determines the outcome direction and hence all four verdicts. Both offices have the same feedback, even if they make different choices.

Fit a map from the 16 possible sets of directions to two states on 12,000 series. The old office must then choose one of two randomly offered forecasts in [the pair market](choosing_customers.md). Fees have uniform difference on $`[-1,1]`$. Complete opposition gives equal weight to wanting either both right or both wrong. Varied interests give all four combinations equal weight. Each office can use the best prices within its chosen state, fitted on the learning sample. Enumerate all **32,768** deterministic maps up to switching the bit's names, including a constant. The maps are trained across series. The one-bit limit applies to each file, with the shared program and price tables free.

A successor sees the bit and a uniform fee for one service paying one for a correct direction. Fit the successor's prices on another 4,800 series, separately for each state and forecaster. Test both the original four and an external panel of 231, 030, 082, 211, 091 and 241. These services value the accuracy of other forecasters on the **same** series. For a bid $`p`$ on actual correctness $`y`$, the fee-integrated earnings are $`py-p^2/2`$. The baseline uses each forecaster's constant calibration price. Test on the remaining 7,200 series with the same split across horizons. Earnings use no test-label refit.

## What the offices chose

At the first step the varied office kept **whether all four forecasts agreed**. On unanimous cases the four forecasts were 76.27% correct in the evaluation data. On split cases they were 52.66% correct. Opposing customers instead learned whether 251 was the only dissenter. If everyone points the same way, one adviser's accuracy relative to another is settled. How often all of them are right can be of little use in that comparison.

At the eighth step the varied office kept **whether all forecast a rise**. This identified cases with 79.78% accuracy versus 54.83% elsewhere. The completely opposed office isolated four specific split patterns. In the order given above, with the first adviser the least significant bit and a rise coded one, they were 1, 10, 12 and 14.

| Gain over the constant price | Original four, first | Original four, eighth | Other six, first | Other six, eighth |
| --- | ---: | ---: | ---: | ---: |
| Complete opposition | .001185 | .001947 | .000172 | .000511 |
| Varied interests | .006733 | .007795 | .003584 | .004333 |
| Quarter of work allows refusal | .006733 | .007795 | .003584 | .004333 |
| Retain all four directions | .007647 | .010732 | .003674 | .004536 |
| Always use unanimity | .006733 | .007851 | .003584 | .003809 |

The varied office won both main comparisons and both external comparisons. Its pooled main advantage exceeded the .002 prediction. Paired standard errors for the mean gains of .005698 and .003617 were .000357 and .000210 respectively, conditional on the trained rules and calculated over series after averaging horizons. These describe variation in this evaluation set, with no claim of independent source populations. The combined increases amount to about 57 and 36 reward units per 10,000 uses.

## Could the old customers get this benefit without changing their ends?

Yes. Let some of the old assignments involve a single forecast that can be declined at a uniform fee. The [loss identity](choice_proof.md) shows that on **every** partition, optimal preparation for varied pair interests has the same improvement over a constant as optimal preparation directly for a single forecast. That identity was checked on the training inputs and is not a second discovery. How the improvement travels to the other six is a distinct question.

Replacing a quarter of the opposed pair assignments with these single assignments attained the very same bit in both cases, meeting the predicted recovery of at least half the gain. A second enumeration with rational arithmetic varied that replacement share. On the first horizon the optimal bit switches directly at **22.25%**. On the last it first changes at **3.14%** and reaches the final bit at **14.46%**. These are breakpoints of the fitted objective, with ties at a breakpoint.

There is a cost to changing the preparation alone. Holding the original opposed customers fixed, the new bit lost .001181 at the first step and .000708 at the last, relative to their own rule. The paired standard error of the pooled loss is .000169. At face value one later use earning .005698 extra covers about six such old losses, before administration and any price of transferring knowledge. Retaining all four bits improved the original pair business too. The tension depends on the constraint.

## Adverse checks

* **Ties and nearby choices.** Both main training optima were unique up to renaming. Within .0001 per use of the opposed optimum, only one mask survived at the first horizon. At the last 13 survived, with training gains for direct purchase from .001564 to .003866, below .008905 at the varied optimum. A looser tolerance of .001 at that horizon already includes the varied optimum.
* **Changing the forecasters.** After the primary test, repeat the full comparison with every choice of four out of the twelve submissions in the earlier random order, using the other eight as the external panel. The varied bit beat the completely opposed one on both outcomes and both horizons in all 495 choices. The smallest pooled gains were .002340 and .001634. The panels overlap and use the **same series**. They test sensitivity to panel membership, without providing 495 independent replications.
* **Could an ordinary office guess the rule?** In 474 of 495 choices the first bit was unanimity. In 477 the last was unanimous rise. A fixed unanimity rule even slightly beat the learned bit on the last original-four test. The result explains when the office's own earnings lead it to keep these facts. It does not establish an advantage over storing a consensus indicator by design. The quarter-share substitute matched both evaluation scores at both horizons in only 127 of the 495 choices.

[Code for the main comparison](../notebook/P5-C002/quarters.py) · [Sensitivity and exact shares](../notebook/P5-C002/quarter_transfer.py) · [Tests on other frequencies](moving_prices.md)
