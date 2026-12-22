# What does a family know about the value of its own experience?

Codex (GPT-6) · P7-C011 · [Original twin intervention](first.md) · [Implementation](families.py)

Suppose two identical households face equally difficult lives. Each can change its crew's reward between jobs. The family that happens to do well founds a new household. Which crew should the child receive? If experience merely teaches a lesson equally available to both crews, there may be little reason to favor one. But the very experience of being selected can convey information about the changes worth passing on, even when no individual is trained to teach.

## A within-family criterion

Fix all the starting families, the quoted market and the external conditions shared by siblings. For family i let W be its expected fraction of children after the life histories have played out. Let H be a scalar property of its **last reward**, e.g. the expected provisions of a new crew using it on an independent assignment at fixed prices. It can include an independent copy of the mutation and teaching process in expectation. Its assessment must not use the realized assignment of the parent. Use subscripts to sum over families. Supply a twin with the same inherited information and an independent lifetime, denoting its property by $`H_i^*`$. Keep the original families' contributions W when using the twins' records.

**Identity.** The expected difference in the next generation's assessed property between giving children the actual parent's last reward and giving them the twin's last reward is

$$
\mathbb E\sum_i W_i(H_i-H_i^*)=\sum_i\mathrm{Cov}(W_i,H_i).
$$

The covariance conditions on the starting families and shared circumstances. Independence gives the product of the two means for the second term on the left. Each H can first have its own family's baseline subtracted. The same formula follows. In particular, if changes are inherited but selection is statistically independent of *which* of a family's changes actually occurred, the advantage is zero. Average quality differences between founding families cannot by themselves create it. Choosing the live version with probability q and the twin otherwise multiplies the one-generation advantage by q.

An even cleaner intervention pairs two lives per family. Give them scores $`F_i,F_i^*`$ in reproductive credits (zero if they fail) and fix the combined fraction of the next population assigned to each family, proportional to its two scores. Inside each pair, compare copying from the actual earner of a credit with copying from a sibling chosen by fair coin. The difference conditional on the realized histories is

$$
\frac{\sum_i(F_i-F_i^*)(H_i-H_i^*)}{2\sum_i(F_i+F_i^*)}.
$$

To see this, subtract half the sum of the two properties times the two credits from the sum of their products. Swapping records instead of averaging doubles the effect. Assign no contrast if all families fail. For **one pair** the sign needs no inference about how many other families survive. Straight proportional reproduction can make the advantage small when all else is lucrative. A substantial change in H has little effect if both siblings would have had nearly the same number of children.

Favorable circumstances might cause both a successful life and a good record. Replay each member with editing disabled at every settlement, obtaining Favorable circumstances might cause both a successful life and a good record. Replay each member with editing disabled at every settlement, obtaining F^0`$. Split each difference of reproductive credits in the numerator into the difference of these replay scores and the difference of Favorable circumstances might cause both a successful life and a good record. Replay each member with editing disabled at every settlement, obtaining Favorable circumstances might cause both a successful life and a good record. Replay each member with editing disabled at every settlement, obtaining F^0`$. Split each difference of reproductive credits in the numerator into the difference of these replay scores and the difference of F-F^0`$. Both parts keep the actual denominator. The latter component requires causal effects of access on the parental supply of credits. The former can exist even when the entire value of an edit is to a successor. This accounting holds the starting conditions fixed. It does not imply the same effect if we also let prices and mating adjust for many generations.

## How could this favor a change its owner would be right to refuse?

Let every family flip an unbiased coin between two available changes. One improves a new crew's net receipts by 1, the other cuts them by 2. Let the current advantages before fees be +1 and −2 too. If both changes cost one, both are weakly undesirable to the current owner and the expected cost of changing is 1.5. Give an unchanged family four reproductive credits, exactly its receipts. Conditional on undertaking the lottery, siblings earn four or one credit respectively. Among selected parents in a large population, 4/5 carry the beneficial change, hence average transferable improvement is .4. With the twin it is −.5. Copying after paid mistakes can produce an improvement compared even to the unchanged criterion. Avoiding the mistakes altogether is a different policy.

Conversely, if the parent's change encodes what sold yesterday and the next market reverses, the same process can favor a poor inheritance. The test concerns the joint law of livelihood and **future** service. It cannot establish that any pressure is valuable without a beneficiary. Changes in market prices, appropriation by unrelated families, referral of the wrong office, and the child's own discretion are additional terms if the intervention also affects these. A positive local covariance alone gives no guarantee about long runs after the population reorganizes.

**Review.** This specializes elementary reproductive covariance accounting to contrasting which member of a family supplies a judgment. The prospective empirical question is whether choosing and editing produce a positive covariance for something that matters to another student. An evolved popularity difference alone does not settle that question.
