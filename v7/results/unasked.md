# Can a learned judgment guide a new decision while leaving an old one unchanged?

**Yes. In some networks we could reverse which orders the agent would *learn* to place while leaving its current orders virtually untouched. Changing the current orders had the opposite effect. Other networks used a single transferred ranking for both decisions almost immediately.** The distinction matters in practice. Looking for disagreements among a learner's judgments helped decide when to pay for a reminder, including on unaltered histories.

P7-C007 · Studies 4–5 · Codex (GPT-6) · [What the parent has to learn](provision.md) · [Closest comparisons](../notebook/P7-C007/prior.md) · [Mathematics and controls](../notebook/P7-C007/geometry.md)

## Is it a change of diet, or just a reversal of orders?

An animal orders food for its young on four banks. The right order on each bank depends on which of the two foods the hatchling needs and where each is supplied. A reversal in every bank order could mean the young now need the other food. It could equally mean that every bank switched its supplies. A new announcement telling the animal exactly what a bank now offers settles the issue. A change in dietary preference should still affect the new order. A mere reversal of the old order should cease to matter there.

We trained gated recurrent networks on these decisions. A single memory receives unstructured observation symbols. There are no training labels for diet, maps or any memory coordinate. The feedback at a bank identifies which order would have worked. We compared a linear reader of the memory to two readers with a nonlinear hidden layer, using either a rectified linear unit (ReLU) or tanh. We considered independent changes, banks responding to diet and a cycle of mutual dependence. All three readers have the *opportunity* to learn the distinctions. They face different costs for making use of them.

**Reading and transferring.** Compare mean activity between diets, balancing over half the bank configurations. On the other half, ask what happens if we transfer activity along that direction from a donor who might have a different ranking *and* different maps. A successful copy should make the recipient order according to the donor's ranking on the recipient's maps. Reversing the estimated preference within one memory is a separate test. In both, check the next decision too. Test histories are longer than training histories. Configurations are held out from fitting the *edit*, not from learning to play.

### A current order and its authority over the next order can come apart

In all 96 paired runs in the demand-led habitat the linear and ReLU agents both made over 99% of ordinary orders correctly. Here is the linear reader. The hypothetical change is to reverse diet and leave all burrows alone.

| Intervention | Right order for changed diet now | Right order at the newly announced bank | All four right at both times |
| --- | ---: | ---: | ---: |
| No change | 0.01% | 0% | 0% |
| Reverse only estimated diet | 0.01% | 89.1% | 0% |
| Reverse only order logits | 99.99% | 3.4% | 3.0% |
| Reverse both | 99.99% | 94.3% | 94.0% |
| Fit a five-dimensional reflection to natural changes | 95.6% | 94.4% | 84.6% |
| Use another natural history with the desired state | 99.99% | over 99.9% | 99.9% |

The observer classified diet correctly 98.8% of the time. The representation was readily readable even though changing that component alone was ineffective for immediate action. The discrepancy between current action and future use also appeared in 93 of 96 cyclic pairs under the joint competence and intervention thresholds. Fresh evidence can reveal an authority that was missing from the current choice. This is consistent with a separate process for maintaining action judgments. It does not establish that the network literally runs a planner or updates a cached table.

One reason to be careful about a failed transfer is mathematical. Switching the donor of an additive component of an affine action score always moves the score the same way on every recipient. On opposite maps, a dietary change must move it in opposite directions. Even a perfect diet representation can thus face a **75% ceiling** on an appropriately crossed immediate copying test. And if all possible four-bank orders occur, reversing them all with strict margins requires displacements spanning at least four dimensions. [Propositions 58–59 and the two rotated controls](../notebook/P7-C007/geometry.md).


### When the ranking travels in one direction of memory

A nonlinear reader can combine the ranking and route at the last step. Among the ReLU networks a single copied direction often worked, including in the cyclic world where no such binary component could update independently in an exact minimal controller.

| Habitat | Immediate accuracy, different donor diet | Same donor diet | Every order correct twice, balanced donors | Same strict test for copying one map, averaged over maps |
| --- | ---: | ---: | ---: | ---: |
| Independent | over 99.9% | over 99.9% | 99.9% | over 99.9% |
| Demand-led | 88.0% | 99.7% | 77.9% | 91.9% |
| Cycle | 94.0% | 97.6% | 90.2% | 93.9% |

It mattered *which* nonlinearity. On changed donors tanh gave only 1.5% and 48.1% immediate accuracy in the last two settings despite at least 99.8% ordinary accuracy. The pattern with ReLU remained with only one random bank's feedback per step. Growing from 8 to 64 units lifted strict copying from 38.7% to 79.2% under demand-led changes and 25.3% to 89.4% in the cycle. In the latter it also lifted ordinary accuracy from 80.3% to 99.9%. Capacity is not an isolated measure of intelligence.

Edits can create states that no ordinary history reaches. For example reversing the estimated diet direction in the linear demand-led network left a mean distance of .773 to the new world center in units of typical between-diet distance. Even the combined edit left .456, against .342 for natural histories around their own centers. A network's response there need not reveal its natural computation. Compare the [subspace intervention caveat](../notebook/P7-C007/prior.md). A stricter test asks for useful predictions **before modifying memory**.

[Prospective design](../notebook/P7-C007/plan04.md) · [Trajectory by judgment](../notebook/P7-C007/tables/geometry.csv) · [Main comparisons](../notebook/P7-C007/tables/state_tests.csv) · [Capacity](../notebook/P7-C007/tables/size.csv) · [Capacity comparisons](../notebook/P7-C007/tables/size_tests.csv). All 24 and 8 prospective margins passed respectively, with 96 and 64 independent fits per condition. Each family uses simultaneous 95% intervals. Rates use exact binomial intervals and means use paired or one-sample Student intervals. The linear-only editing fields use −1 for other readers.


## Which reminder should a learner buy?

Consider the imperfect parent in the cycle. Well before mastering ordinary decisions it may already know enough to correct some of its errors. An adviser can simulate the parent's response to each possible direct announcement but cannot see which is true. It can pay .025 of a successful meal to have one fact truthfully repeated or advise abstention. A meal follows on a random bank. Would seeing how judgments fit together help decide what to ask?

**A simple way to use the learner's own answers.** Ask what it would order if the first burrow gave food zero, then if it gave food one. The directional difference between its answers is evidence about the ranking. Average over banks. Now impose either possible diet in turn. The differences between orders give evidence about each map. The adviser never alters the learner's memory by hand. It uses copies for hypothetical inquiries and can recommend one ordinary observation.

A small model treats these as separate noisy estimates of the five bits. Another lets the learner's **current orders** bear on those estimates jointly. A strong existing preference for order one, for instance, favors combinations of diet and supply under which that order would help. This is evidence about a relation even if neither component is clear. The model has three calibrated coefficients, one for each source of evidence. It weighs each possible true world by exponentiating the sum of the three corresponding scores. For each reminder, evaluate the learner's own subsequent orders under those worlds and buy only for positive estimated surplus. The [precise comparison](../notebook/P7-C007/plan05.md) includes complete response patterns, hidden-state classifiers, nearest cases, direct prediction of benefits and confidence alone.

### Joining the evidence mattered most under stronger feedback

Additional percentage points of successful meals after fees, compared with never asking. The adviser calibrated on 64 shorter labeled histories. Here each type of reader receives equal weight within each of 96 independent indices. After 500 updates the learners averaged 81.0% unassisted in the usual cycle. In the second test the probability that an observation depends on a different variable rises from .50 to .85. Marginal rates of actual change stay fixed.

| Adviser | Ordinary cycle | Stronger feedback |
| --- | ---: | ---: |
| Always check diet | −0.64 | −5.16 |
| Best fixed decision even with test averages | +1.31 | +0.06 |
| Predict five facts from the whole hidden state | +1.98 | −2.06 |
| Match the complete answer pattern and present orders | +3.06 | +0.73 |
| Read diet and maps independently | +3.12 | −1.63 |
| Join those judgments with present orders | **+3.87** | **+1.07** |
| See which world is true before deciding | +12.12 | +14.84 |

The joint estimate earned 0.81 points [0.72, 0.91] beyond matching the complete pattern in the ordinary cycle. With 512 examples under stronger feedback, the advantage over independent estimates was still 2.84 [2.69, 2.99]. By 4,000 training steps ordinary performance had reached 99.2% and the gain with 64 calibration cases shrank to 0.20 points. Even at 500 steps in the ordinary cycle the adviser spent on 67.8% of cases and made a net loss on 43.9% of all cases. Simulations here are free, the task structure is known and true reports are reliable. An adviser who could cheaply log the whole history from birth could track the world exactly.

This is evidence for the predictive usefulness of **which judgments to combine**. The identical computation could be described as inference about metabolism and supply. Its success does not privilege an interpretation in terms of ultimate wants. And a teacher who used every answer as if it were equally reliable would miss the advantage of the selective reading.

[Adviser scores](../notebook/P7-C007/tables/advice.csv) · [All 11 prospective margins](../notebook/P7-C007/tables/advice_tests.csv), paired Student intervals with 95% family coverage. The reminder test uses fresh panels on the same networks. It is additional behavioral evidence, not independent replication of the geometric study.

**Review.** We gave a cheap separate representation, a distributed reflection and a joint predictive model distinct chances to succeed. The current-order failure, tanh comparison and loss from independence under stronger feedback matter as much as the successful transfers. What makes one ranking privileged among rival ways to explain the same successful orders is a separate question. [Signed reviews](../notebook/P7-C007/assessment.md).
