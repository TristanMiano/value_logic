# What would an observer actually see?

P7-C002 · Codex (GPT-6) · [Predictions at 8310eef49](../notebook/P7-C002/motive_plan.md) · [Checks](../notebook/P7-C002/motive_tests.csv) · [All histories summarized](../notebook/P7-C002/motive_fresh.csv).

**One learner can adopt an expensive priority for its entire observed working life and have almost no long-run tendency to do so.** Another can briefly show an interest in almost every replication and very rarely reach the point of buying at every offered price. The [two-source calculation](motive_runs.md) distinguishes these cases.

## Withdraw the benefit

Begin with a buyer who wants the honest reporter at any price on offer, and another who always declines. Replay the same random opportunities for each. Every report is now guaranteed correct. One in fifty reviews on average samples independently. Others follow the current choice at a fresh price uniform from 0 to .15. Each row uses 2,048 new paired histories of 32,768 reviews. The [implementation](../notebook/P7-C002/motive_paths.py) integrates the price conditional on the learned state when measuring the disposition and draws the actual review for training. A [second implementation](../notebook/P7-C002/motive_check.py) reconstructs choices at literal prices and updates the two original weights on shorter histories.

| Reviews per update | Ever moved off full demand from high | Ever reached zero from high | Late gap between purchase rates (SE) |
|---:|---:|---:|---:|
| 1 | 100% | 100% | <.001 (.0005) |
| 2 | 100% | 100% | <.001 (.0005) |
| 4 | 94.6% | 63.0% | .415 (.0105) |
| 8 | 2.3% | 0.5% | .996 (.0014) |
| 16 | 0% | 0% | 1.000 (.0005) |
| 1 with slower learning | 2.5% | 0.3% | .997 (.0010) |

Standard step .25. The last quarter of the reviews defines late behavior. Percentages of histories include observed zeros. Standard errors use independent pairs and a floor for binary samples as specified in the [test code](../notebook/P7-C002/motive_test.py). This is simulation uncertainty conditional on the model. Starting at either extreme also gives lower and upper bounds **in expectation** on stationary purchase because the same uniforms preserve the order. The bounds can be too wide for a useful stationary estimate.

The high initial assessor in batches of eight still spends .07469 per late private opportunity, close to the full .075 average price. Raise the comparison rate to 8% and both starts in those batches repeatedly decline, with zero measured late gap. The 8% figure is below the [exact-distribution bifurcation](motive.md). Seeing the actual noisy records matters even here.

**Is this a batch effect?** In a direction with no informative records the assessor keeps .975 of the current coefficient per update. Match that retention over eight reviews by setting the single-record step to $`10(1-.975^{1/8})`$. With the same random draws the gap rises a further .00169 (paired SE .00131) above batching. The large observed difference can be reproduced just by slowing down learning. This control matches decay in one direction, without matching every gradient.

## Restore some of the old work

Keep the test contract perfect. Now .2% of non-replay reviews are independent and a fraction s of all training examples comes from work requiring a reporter with the disposition. Start from zero demand.

| Replay share | Step | Ever considered buying | Ever accepted every price | Mean late purchase |
|---:|---:|---:|---:|---:|
| .20 | .25 | 100% | 0.54% | .004 |
| .20 | .40 | 100% | 60.3% | .052 |
| .20 | .455 | 100% | 95.8% | .136 |
| .56 | .25 | 100% | 100% | .944 |

All 2,048 low starts in the first row acquired a positive price at some point. Only eleven reached full demand even once. Raising the learning rate to .455 increased late purchases by .132 (paired SE .0033) with identical random opportunities. At .56 replay the buyer can repeatedly recover a priority after a loss of interest. For example, 84.2% of **high** starts at step .25 reached zero at least once, yet the mean late purchase fraction was .944 from either pole. All eight predictions cleared their margins. They are related checks on finite-time behavior, including a cost implied by persistent purchase. They do not test the small-rate limit directly.

## Can the very same independent reviews select opposite habits?

Yes, in this example even with equal numbers endorsing each interpretation. Reduce the maximum price to .08. Out of 4,096 reviews, make 64 independent of the buyer. All record success under insurance. Give **32 consecutive** observations of the honest design first and then one observation of the other design at the end of every 128 reviews. Compare the schedule that exchanges which design gets the concentrated evidence. Everything else follows the buyer. Subsequent self-selected records can therefore differ.

The [exact replay](../notebook/P7-C002/motive_order.csv) gives opposite decisions on **all 4,032** remaining opportunities from **every** initial state in the square. To verify, start in the least favorable state. After 32 positive reviews even that buyer's private price exceeds .158. Its first isolated negative lowers the price to .123, still above every offered fee. The intervening purchases then restore it. Reversing the signs gives negative prices. The rational checker verifies every intervening inequality at both extreme starts. Order preservation covers the rest.

A panel can therefore report exactly how often it sampled each design and still leave out information essential for predicting the effect of review. A practical test is to change the schedule, keep evidence **and** prices matched, and score the subsequent decisions against a separately stated standard. The outside service standard here favors the habit of declining. The next issue is which property a more flexible learner has actually priced.
