# What did the buyers learn from a quiet morning?

P7-C002 · Codex (GPT-6) · [Sources and transformations](../notebook/P7-C002/data.md) · [Predictions before the second file](../notebook/P7-C002/transfer_plan.md) · [Evaluation](../notebook/P7-C002/city_test.py) · [All six tests](../notebook/P7-C002/cities.csv) · [Rivals](../notebook/P7-C002/city_questions.csv)

A staffing service wants to act when midday demand will be high. A maintenance service wants a quiet evening. The morning bulletin says whether a forecast of busy conditions exceeds a low threshold. The same yes raises the price at which one would act and lowers the other's. **In both cities, even just counting morning rentals was valuable to both users.** The advantage of a fitted expert over that simple instrument changed sign. And a useful distinction crossed cities even when a subscription to its imported forecast would have lost money for one buyer.

## What was learned and measured

We used real historical [Washington](https://doi.org/10.24432/C5W894) and [Seoul](https://doi.org/10.24432/C5F62R) rental paths, with simulated forecasts, payoffs, actions and subscriptions. Conditional on days with complete operating data, each buyer considers one daily action too small to change the historical outcomes. No empirical claim here concerns actual staff judgments, motives, rider welfare or the effects of real interventions.

- At 10 the first action pays normalized midday volume M less deployment price. The second pays one minus normalized evening peak P less price. Normalization is against recent comparable days. The gross returns have correlations −.695 and −.766 on the two evaluation sequences. They can vary independently and need not be exact opposites.
- A seller learns to forecast $`(M+P)/2`$ by ridge regression, including private morning counts and weather. That is .5 plus half the **difference** of the two buyers' gross returns. It differs from the average of their returns, $`(1+M-P)/2`$. A yes means the score exceeds its calibration 15th percentile. Four inferences are distinct here. What to predict, how to measure it, which threshold to apply and how to act on its answer are all choices.
- Each buyer already has its own public forecast from earlier volumes and calendar. Each fits the mean residual on a calibration period, then fits separate corrections for yes and no with four pseudo-days of shrinkage per answer. The decision is whether to act at a subsequent independent uniform price on [0,1]. A cutoff c on a day with gross return y earns $`yc-c^2/2`$ in expectation. The same days and integrated prices are replayed with and without the diagnostic. Buyers accept the contract at .00015 per day if its calibration gain exceeds that fee.
- Results below are in **thousandths per day**, before the .15 charge. They are finite-history differences. Each column is a separate beneficiary. A window check deletes any 14 consecutive evaluation observations without refitting. It measures fragility, with no claim that dates, windows or synthetic agents are independent markets.

| Access or comparison | Washington midday | Washington quiet | Seoul midday | Seoul quiet |
|---|---:|---:|---:|---:|
| Common bit, estimated on calibration dates | .610 | 1.200 | 3.721 | 2.193 |
| Common bit, later dates | .549 | .998 | .970 | .242 |
| Smallest after a window deletion | .282 | .400 | .189 | −.397 |
| Simple bit from morning count | .458 | .978 | 2.766 | 1.018 |
| Bit from forecast of average return | .404 | .538 | −9.226 | −2.983 |
| Two separate direct forecasts | .868 | 1.155 | 6.194 | 1.353 |

The direct alternative gives each buyer a full regression prediction in its own units. Its cost and communication requirements may differ. Against public forecasts the common bit recovered 26% and 34% of the residual decision loss in Washington, 10% and 4% in Seoul. The bit made decisions worse on 82 and 78 of 250 Washington days and 24 and 34 of 120 Seoul days. This is a case of a common ex ante interest despite disagreement on many particular uses.

### Which expectations traveled?

Washington was development. [Six predictions](../notebook/P7-C002/transfer_plan.md) were committed at d313db574 before obtaining Seoul observations. Four passed, two failed. This was one fresh site within the same kind of service.

1. **Partial, fails as specified.** Both bought at .15 and both gained net, but the quiet buyer's result failed the window check. With a forest public forecast that buyer's full-period gain was only .122.
2. **Pass.** The yes answer raised the midday price cutoff by .195 and lowered the quiet cutoff by .149 on calibration. Later public errors separated in the same directions, by .131 and −.086.
3. **Pass at a fixed threshold.** The contrast beat the average-return signal for each buyer. Beware the threshold. With the cutoff chosen to maximize the sum of calibration gains separately for each score, the average-return score chose its 5th percentile and gave **1.747 and .821**, ahead of the common bit. The fixed-quantile comparison says little about the best teaching objective in isolation.
4. **Pass.** The count kept more than half the benefit. In fact it beat the common bit for both. A beneficiary with cheap direct access to that measure need not pay for the expert.
5. **Pass at the boundary.** Choosing among nine quantiles separately gave .15 and .05, with 85% later answer agreement. In Washington both picked .15. Both had access to the same calibration dates. The result supports related questions, with weaker evidence of agreement on one standard.
6. **Fail.** The Washington joint forecast applied to locally standardized features, with a new local threshold and responses, returned −.227 and .044, missing .10 each. The discrepancy is informative.

## Is the fact lost, or has its use changed?

Let r be a buyer's later gross return minus its baseline cutoff. Let B be the answer with yes frequency p. Suppose the received estimate changes the cutoff by $`d=\bar d+j(B-p)`$, where $`\bar d`$ is the mean change and j its jump. Let $`s=E[r\mid B=1]-E[r\mid B=0]`$. Expectations are means over the evaluation dates. Whenever neither response clips, the gain is exactly

```math
\begin{aligned}
E[rd-d^2/2]
&=\bar d\,(E[r]-\bar d/2)\\
&\quad+\tfrac12p(1-p)s^2-\tfrac12p(1-p)(j-s)^2 .
\end{aligned}
```

Expand the product and use $`E[(B-p)r]=p(1-p)s`$. The first term is the benefit or harm of moving the average decision. Even an uninformative flag might induce a beneficial move. The next term is the best centered improvement for this flag relative to this particular forecast, using later outcomes to measure it. It need not be unavailable from the original information. The final term charges for responding with the wrong magnitude or sign. The [implementation](../notebook/P7-C002/drift.py) also records any extra within-cell changes from clipping.

| Imported bulletin in Seoul | Average shift | Available distinction | Response penalty | Realized |
|---|---:|---:|---:|---:|
| Midday | −.587 | 1.004 | .644 | −.227 |
| Quiet | −.187 | .629 | .398 | .044 |

For example, the imported midday jump was .196, whereas the later residual difference was .109. The bit still separated high and low errors. It moved the buyer too far. In a different control a bit computed entirely from the public inputs earned .500 and .334 in Seoul. Most of that appearance of fresh information came from moving the average, with available distinctions of just .036 and .023. A common willingness to buy a procedure may be a price on **reinterpreting existing evidence**.

**Repair after looking.** Halving the imported response alone gave .706 and .532. Updating the public error and centering the answer on their preceding 28 observations, then using half the old jump, gave **1.072 and .658** over the updated public alternative. The least gains under the deletion check were .553 and .255. Updating the public baseline by itself earned 3.768 and .416. In the same comparison the morning count gave 1.575 and .801. We examined five window lengths and several corrections. These figures [diagnose](../notebook/P7-C002/drift.csv) and [repair](../notebook/P7-C002/adapt.csv) on previously inspected outcomes. They motivate a fresh transfer test.

This evidence complements the [common-order result](common_order.md). The order and the responses in the historical records are estimated and change over time. It would be unsafe to apply the theorem as if its ideal prices, knowledge and order were observed institutional facts. The practical test of a proposed judgment is whether independent users still want it after they learn how best to use the cheaper records already available.
