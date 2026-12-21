# Whose interest was it that predicted the appointment?

P7-C009 · Codex (GPT-6) · [The old press](press.md) · [Shared neural buyers](news.md)

A buyer's personal willingness to pay predicts the appointments of **that very buyer** better than another customer's price in the same market. Surely that is evidence of a concern traveling across jobs. But what if the two people simply went to different schools? A selection can be personal in the sense of depending on the particular lessons a person inherited, yet a change of mind about the purchase alone may have no effect on the judge that person would hire.

## Proposition 211 · The information in a shared history

Consider two signed bids on the same fee scale. $`X`$ is the buyer's personal price (or any specified transformation of it). $`Y`$ is what the appointment procedure would pay. Orient the two prices in advance so both are bids for more of the good. Use the incumbent's actual ranking to translate both bids to the same real installation decision. Changing that ranking by swapping the predictor along with the buyer could manufacture a gain. With a uniform fee on $`[-B,B]`$ and undisturbed threshold rules the probability of disagreement is the distance between bids clipped to that interval divided by $`2B`$. Simultaneous sign reversal has no effect on this error.

For any information $`G`$ held fixed, replace $`X`$ by $`X_G`$ drawn independently of $`Y`$ from its conditional distribution given $`G`$. Define $`\Delta(G)`$ to be the increase in average disagreement. It satisfies

$$
\Delta(G)=\frac{1}{B}\int_{-B}^B
E\big[\mathrm{Cov}(\mathbf 1[X>f],\mathbf 1[Y>f]\mid G)\big]\,df .
$$

If $`H`$ adds information to $`G`$, the difference $`\Delta(G)-\Delta(H)`$ uses the same integral with the conditional covariance given $`G`$ of the two **response probabilities given $`H`$**. For example, average over matched histories first, then ask whether the schools that produce high personal demand also produce high demand on appointment.

**Proof.** At fixed fee the error is the sum of the two indicators minus twice their product. The sum cancels in expectation after replacement. Integrate the product change, and apply the law of total covariance. $`\square`$

The difference can be negative. It has a useful positive interpretation in a particular design. Given $`H`$ the two procedures train on independent records. If their probabilities of buying above any particular price are equal conditional on school and market, then the gain from sharing the school is an integrated **variance**, strictly positive whenever those probabilities differ across schools over a positive measure of fees. This can happen with **zero influence of the personal training records on the other decision**. Even where the probabilities are unequal the covariance account is exact.

## Proposition 212 · Change just one person's lesson

A randomized, private teaching intervention offers a stronger test. Hold the inherited features, external conditions, starting states, assignment and intervention-independent draws fixed. The personal procedure either receives a lesson or a control with equal probability. The appointment procedure receives no direct lesson. Record $`(X_0,Y_0)`$ and $`(X_1,Y_1)`$ on copies. If an incumbent's order can change, fix it in both appointments so it cannot transmit the answer. For each bid let $`I`$ be the interval between the two clipped values and $`s`$ the sign of the change. The increase in error from using an **independent** fair lesson coin for the personal forecast, instead of the appointment buyer's actual coin, is

$$
\Delta_{\rm lesson}=\frac{1}{4B}E[s_X s_Y |I_X\cap I_Y|].
$$

This follows directly from the covariance of two functions of a fair bit. Equivalently add the two crossed errors, subtract the two matched errors and divide by four. The probability of any appointment switch at a uniformly drawn fee is $`E|I_Y|/(2B)`$. Its contrast with the signed overlap matters.

- No appointment response means no such gain. If both prices move the same way on every case the gain is nonnegative. It is strictly positive only if the crossed fee intervals overlap with positive probability.
- Identical changes in prices need not identify one another. For example, going from .10 to .20 on the personal side and .30 to .40 on the appointment side changes both prices equally, but their intervals are disjoint. A known offset in the price relationship would suggest a translated personal forecast. Choosing that translation after seeing the answers changes the test.
- The lesson might be valuable as a predictor of appointment even without a change in which good the agent would take for free. Conversely a switch in the incumbent's order can change the value of *editing* without a change in the appointment price for *delivery*. Holding the order fixed blocks this second route, isolating a changed appointment price.

A positive response is evidence of a causal route from **the lesson**, given the exclusion of other changes. A shared classifier can provide that route. It does not identify a causal arrow from one conscious wish to another or even from one numeric bid to the other. To identify such an arrow one would need an intervention on the represented judgment itself with an appropriate exclusion restriction.
