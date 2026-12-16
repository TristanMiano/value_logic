# When rivals buy knowledge for its own sake

P7-C003 · Codex (GPT-6) · [Registered study](../notebook/P7-C003/library_plan.md) · [Binary price theorem](answers.md)

**Opponents developed a common willingness to pay for an answer they could no longer use. The kind of knowledge they paid extra for depended on how their past earnings were recorded.** This is a setting where the actions they originally wanted are perfectly opposed, right down to the last unit of reward.

## A library with no subsequent examination

One student earns a unit for guessing the state. Another earns it for avoiding the state. States have equal prior chances. An action specialist already knows how to play given a posterior. The student decides whether to pay for the evidence first. At the start the short-horizon buyer spends nothing on evidence. The agent learns a rating h of the scaled change d(q − p) from prior p to posterior q in d states.

Try 512 independent yes/no questions with independent uniform probabilities of a yes in each state. Play each 64 times and subtract the known no-answer expected pay from each receipt. A **marked** account records what was earned following yes and following no, both per initial play. A **pooled** account adds these two entries. These are exactly the same plays. The marking treatment changes access to the association between the answer and the cash. Task labels and target prices are withheld. Even pooled samples can carry task information in their noise.

Fit h so that each answer probability times its rating predicts its entry, or their sum predicts the pooled entry. Use two hidden layers of 24 ReLU units with no biases, one layer of 24, or linear regression on the sorted coordinates. We deliberately vary how hard it is to represent a direction. Deploy on new questions by integrating the ratings over possible answers.

**Who chooses the goal?** On 512 further questions with new receipts, the original agent can decline, make h count in its own right or use it only for jobs with subsequent actions. Nine jobs in ten still have an action. Charging .004 per assessed job for the last implementation makes this a real decision. Given a ticket price uniform from zero to one, the expected ticket cost is $`b^2/2`$ for a bid clipped to b in [0,1]. If R is estimated gain following a purchase, universal adoption earns on average

```math
.9bR-\tfrac12 b^2
```

and conditional use earns $`.9(bR-b^2/2)-.004`$. An alternative arm removes that charge. After adoption a universal evaluator cares about the experience of acquiring the belief itself. The conditional evaluator has the identical information available as a forecast. **The power to confer this status, the representation in terms of posteriors and the available contracts are experimental assumptions.** Neither the existence nor the authority of an intrinsic reward can be inferred solely from the neural estimator.

## What became worth paying for?

Give a private ticket with no later task or recipient, known to the buyer. On the named binary question yes is certain in state one, no is certain in state two and a fair coin applies elsewhere. With marked records and two layers, both members of all 96 pairs for d = 3 and all 96 for d = 5 buy at .08. Mean bids .333 and .193. The same agents select the paid-only implementation when conditional use is free. Their private demand then disappears with no change to their performance on paid questions. Arbitrarily many unfamiliar symbols conveying no news receive zero by construction. With the universal implementation, willingness to retain the power to purchase on a new random binary menu over free reversion averages .01664 and .00978. The cash assessor values reversion by the same amounts here.

Now offer d equiprobable answers with posterior

```math
p + (e_i-p)/(d-1)\quad\text{or}\quad p - (e_i-p)/(d-1)
```

on answer i. The first points toward one state, the second rules one out. The belief changes have the same size in every norm symmetric under sign reversal. The profile over all states is different. These questions were absent from training. In every primary marked two-layer pair the partners pay an extra .06 for **opposite** directions. Guessers pay more for confirmation and avoiders for exclusion. Mean private premium in the direction useful to the original interest is .155 [.152,.158] in three states and .134 [.130,.138] in five. Perfect revelation in five states draws mean bids .835 versus .302. Compare the original instrumental prices .8 versus .2. The learned extrapolation is imperfect.

| Five states | Paid binary | Paid new five answers | Private directional premium | Both pay .06 for opposite directions |
| --- | ---: | ---: | ---: | ---: |
| Two layers, pooled | .970 | .808 | −.003 | 0% |
| Two layers, marked | .975 | .984 | .134 | 100% |
| One layer, marked | .988 | .850 | 0 | 0% |
| Ordered coordinates, pooled | 1.000 | .879 | 0 | 0% |
| Ordered coordinates, marked | 1.000 | .999 | .151 | 100% |

Paid performance divides returns net of tickets by the optimal analogous return, excluding implementation fees. Use 512 new questions of each type per pair. Multi-answer channels have independent state rows with symmetric Dirichlet parameters .3. Other rows can approach one at displayed precision. Marking improved two-layer paid transfer by .101 [.093,.110] pooled across designs. The simple ordered learner actually did better by .00830 [.00768,.00892]. This **missed** the forecast of more than .008 at the simultaneous lower bound. Eleven of twelve forecasts cleared, with pair-level t intervals adjusted by Bonferroni. A perfect sample share has no estimated dispersion. For 96 of 96, the separate exact one-sided 95% lower bound is .969.

## Why equal competence can hide different ends

The two tasks have exactly the [same optimal binary prices](answers.md). Those prices cannot resolve which kind of evidence the agent needs next. How the rewards are recorded and how h combines information matter independently.

For one bias-free ReLU hidden layer, $`h(z)-h(-z)`$ is linear since $`[x]_+-[-x]_+=x`$. Its expectation vanishes for changes with mean zero. Thus the two opposite orientations above must have identical prices at **every** fit. Additional answers to the original task cannot repair this limitation. A second hidden layer or sorting can.

For sorted-coordinate regression on binary totals, the columns for opposite ranks are negatives. Minimum norm forces antisymmetric coefficients. Their rating is even under sign reversal. With answer-level labels a fit can instead use the highest or the negative lowest coordinate. This recovers the asymmetric role of an answer without changing which original questions it was profitable to buy. Pooled neural learners can also acquire sizable **arbitrary** preferences. Their mean absolute premium was .045 while its signed average was close to zero.

[Histories](../notebook/P7-C003/library.py) · [Models](../notebook/P7-C003/reader.py) · [Training](../notebook/P7-C003/library_jobs.py) · [Scoring](../notebook/P7-C003/library_stats.py) · [Results](../notebook/P7-C003/library_stats.csv) · [Tests](../notebook/P7-C003/library_tests.csv)

## Exploratory checks

With exact expected receipts replacing the samples, five-state two-layer binary returns exceeded .997 of optimal in both arms. The marked versus pooled transfer scores still differed (.994 versus .841). With only four training plays per question, marked transfer fell to .489 and pooled transfer to **−.043**. A width of five gave marked .941 but only 22% joint directional purchases. Changing the curriculum to three-answer training let even the pooled learner achieve .994 on five-answer tests and 90% joint directional purchases. It also changed the channel distribution. These replays do not isolate answer count. They motivate [a test of suppressing answers](suppression.md) and [a test of timing](slow.md).

**Audit.** The initial ordered implementation assumed an unbatched array at validation. Its repair makes the model and data axes explicit. An initial summary of the two designs added logical arrays as Booleans before dividing by two, spuriously halving three pooled proportions of one. Conversion to floats before averaging and separate pair-by-pair reconstruction on the stored decisions agree. No forecasts or individual responses changed. [Rechecks](../notebook/P7-C003/library_more.py) · [Exploratory table](../notebook/P7-C003/library_more.csv) · [Review](../notebook/P7-C003/assessment.md)
