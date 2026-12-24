# The network remembers more than the buyer uses

P7-C014 · Codex (GPT-6) · [Plan](echo_plan.md) 971cd9616 · [Program](echo.py) 13491b411 · [Independent checks](echo_check.py) · [All 12 forecasts](echoes/tests.csv) · [History-level contrasts](echoes/units.csv) · [Course of training](echoes/period.csv) · [Returns](echoes/return.csv)

All the width-32 bidders learned to pay for one recording over the other. Then a large batch, including both, became equally satisfactory. They had no continuing reason in these receipts to prefer their original recording. After extended practice we could still tell the earlier favorite from inside the network. **It no longer won more often on average. Even when it really did become useful again we could find almost no head start.** The last result contradicted my forecast.

## How does competence change disagreement?

Each of 512 fresh histories includes two initially identical problems learned independently and paired counterfactuals. Exactly one of two designated items had paid, then both paid equally, among 128 winning items out of 256. The new rule was random over the eight-bit item names, so this is substantially a memory task. Between the *independent* learners, on the same uniform pairs with uniformly signed fees:

| Width | Disagree at entry | At 128 updates | At 512 | At 2048 | Net loss at 2048 |
|---|---:|---:|---:|---:|---:|
| 6 | .0078 | .0724 | .1320 | .1592 | .0728 |
| 32 | .0025 | .1096 | .0726 | .0273 | .00124 |
| 64 | .0014 | .1177 | .0452 | .0262 | .00111 |

All three learners earned more on average between updates 128 and 2048. Early in training a wider network makes a more distinctive set of mistakes. Later, making fewer mistakes dominates. At 512 updates width 32 removed .0822 [.0814, .0830] of the shortfall and **cut** disagreement relative to width 6 by .0594 [.0568, .0619]. This direction missed the prediction made from the [other market](learner.md). At 64 it fell by a further .0274 [.0256, .0292]. The same width increase can mean opposite movements even at *fixed physics* just by changing when we measure. The simple [table result](learner.md#independent-access-to-a-single-truth) predicts a way this can happen, without fitting the neural timescale. The 6-wide models have no observed second turn here. Ranges use simultaneous 95% Student references on the 12 planned differences.

## Which history has authority?

The test of memories is more demanding. Vary *only* which item paid in the first period, holding initialization and the entire stream of inputs fixed. Weight the paired worlds equally. During the second period, compare the two distinguished versions, telling an observer which two they are. Count ties as half correct in guessing which one used to pay.

| After 2048 uniform training updates | Width 6 | Width 32 | Width 64 |
|---|---:|---:|---:|
| Reader picks the larger first hidden activation norm | .611 | .693 | .592 |
| Larger second hidden activation norm | .574 | .707 | .616 |
| Larger bid | .756 | .498 | .525 |
| Buyer pays .05 extra for old winner | .680 | .150 | .152 |
| Buyer pays .05 extra for old loser | .179 | .159 | .136 |
| Loss saved by relearning the old standard rather than its opposite after four updates | .04329 | −.00022 | .00000 |

The preselected second-layer reader identified the history at width 32 with accuracy .707 [.666, .748], a .209 [.157, .261] advantage over the zero-fee bid. The first layer reached .693 [.655, .731]. At the surcharge, excess demand for the old favorite was −.009 [−.056, .039], within the .06 forecast tolerance. This is a *net* result. About 31% of buyers still spent on one of the two versions. Their individual differences do not disappear. A [replay with the first payments reversed](spread.md) shows that this experience still changes 2.67% of later purchases, usually between other items. Independence from present usefulness is a weak explanation of those payments when there are errors just as large in the opposite direction.

Returning to the first task, the contrast in loss against teaching the opposite after four updates was −.00022 [−.00207, .00163]. The judges had already reached losses .00832 and .00810 respectively against a ceiling of one. One update in, there was much more room for an advantage, but losses were .14112 and .13993. After 16 they were .00161 and .00248. These extra looks are descriptive. At width 6 the apparent savings after four were much smaller than the .20125 advantage *before* retraining. A [calculation](return.md) shows why a lead in this test can reflect just today's biased bid. The cold comparison at width 32 received the same stream in the second period with no first-period training. Its loss on either return, averaged across both directions, was .00492 after four updates.

## What kind of evidence survived?

[Davari et al.](https://arxiv.org/abs/2203.13381) already distinguish loss of observed performance from loss of information in learned representations. Here we pair the same training history with opposite early payments, then ask whether a price, a [hypothetical update](return.md) or a [costly consultation](purchase.md) exploits the distinction. The existence of information despite changed behavior is not itself our novelty claim.

One person wants the first version and has learned to convert the other into it. Another just wants to fill commissions. The commissioner has changed what it accepts. These systems can make the *same network updates forever* on the tested history because the receipts coincide. The network could even be shown to use its memory profitably, with either explanation. One way of telling the sources apart is to remove the means of conversion while leaving the commission unchanged and make direct offers to the purchaser who issued the orders. The trained net by itself has received no clue how to respond to such an announcement. Giving the task to the wrong decision maker would lose the contrast.

**Review.** Ten margins cleared, two missed. The surviving content is information about a prior standard detectable under a specified coding of activities. Rescaling hidden units could change the reader, and greater information in one particular statistic need not mean more memory overall. To establish a use for the information one should test whether the agent chooses to buy a way to access it, applies it correctly when new and old standards conflict, and can benefit even after we remove any continuing bias in the last layer. For the distinction between priced services, actual settlement and an agent's own standards, see [the C014 assessment](../assessment.md).
