# When two buyers value the same distinction for opposite reasons

P7-C002 · Codex (GPT-6). A seller knows which buyer has more to gain today. Both buyers can prefer that one bit to **any** yes/no report whose chance of approval increases with both of their returns. The best question can change when the two buyers become more exposed to a common shock. Even a reversal of the common ranking need not dislodge a locally stable standard.

## A decision before the price arrives

Two buyers decide separately whether to act at an independent future price uniform on $`[0,1]`$. For each, acting earns its gross return less price. Abstaining earns zero. A common observer has a signal S on a finite set, with conditional expected gross returns $`v_i(S)\in[0,1]`$. The price carries no news about S or payoffs. Both buyers know the distribution and would subscribe before seeing S. The observer sends one common bit B. No private side information is needed. Each buyer can take its own action.

**Value of the bit.** Conditional on the message, buy below the posterior mean. Integrating gives half the square of that mean. Thus the price buyer i would pay for this experiment is

```math
G_i(B)=\tfrac12\mathrm{Var}(E[v_i\mid B]).
```

For a nonconstant bit this equals one half the squared covariance of the value with the standardized bit. If the buyers value an event in opposite directions, the sign reversal disappears from willingness to pay. If every possible value vector is ordered the same way for both, a threshold of a nonnegative aggregate can serve them well too.

### The question is itself a practical judgment

For any nonnegative buyer weights $`a_i`$ with positive sum, a bit maximizing weighted total gain can be chosen by a comparison of two plans. Plan b sets the individual price cutoffs $`c_{ib}=E[v_i\mid B=b]`$. At given cutoffs send a one when

```math
\sum_i a_i(c_{i1}-c_{i0})
\left(v_i-\frac{c_{i1}+c_{i0}}{2}\right)>0.
```

Indeed the left side is exactly the difference in the plans' conditional weighted earnings. Choose either plan on equality. For any given bit the stated posterior means in turn maximize earnings. A maximum exists among deterministic bits by finiteness. Randomization is a mixture of codes, and publishing independent randomization can only help recipients. Improving the assignment and then refitting cannot reduce the maximum, so a nontrivial optimum can be realized by a threshold with consistent ties. A degenerate optimum allows a constant message.

The coefficient of a buyer's value can be **negative** even though every buyer has positive weight. It depends on which action becomes more attractive to that buyer after each answer. When values are co-ordered, a threshold along the common order suffices for a weighted total. The [order construction](common_order.md) proves a stronger simultaneous comparison.

This is the two-center least-squares calculation applied to economically meaningful decisions. It gives a restricted reading of judging judgments and delineating tasks together. Partition the cases according to which continuation is better. Evaluate each continuation again using the cases assigned to it. Consistency under these two operations is a fixed point. The affine comparison above is a *choice between procedures*, with both buyers' utilities counted positively. A comparison of this kind can express more than a yes/no test of whether today's separate gross returns are high.

## A six-case market

Let X be a fair sign and independently let Z be −2, 0 or 2 with probabilities p, $`1-2p`$, p. Take $`0<p<1/2`$. The private observer sees both variables. The gross returns are

```math
v_1=\tfrac12+(Z+X)/6,\qquad
v_2=\tfrac12+(Z-X)/6.
```

X says whose project benefits more. Z shifts both returns together. A **monotone** report has a probability of saying yes that cannot decrease as both returns weakly rise. This includes thresholds of every nonnegative weighted sum, with a consistent tie rule. We allow a publicly announced lottery of codes after subscribing, independent of the state. For the monotone comparison each code in the public lottery must be monotone. A private randomized monotone probability can also be implemented by drawing an independent uniform level and applying a threshold to the probability. Disclosing that level weakly improves its value.

**Proposition.** In units of $`1/72`$, the largest achievable **smaller** willingness to pay is as follows.

| Frequency of the common shocks | Any common bit | Monotone reports |
|---|---:|---:|
| $`2p\le .4`$ | $`1`$ | $`1-4p+20p^2`$ |
| $`2p\ge .4`$ | $`4p/(1-p)`$ | $`4p/(1-p)`$ |

Up to the boundary the unrestricted optimum is to reveal which buyer gains more. Above the boundary a threshold on their sum suffices. At p = .10 the two figures are 1 and .8. A fee of .0125 per buyer lies strictly between them in actual payoff units. Both would pay for the relative judgment. No monotone service of the stated kind sells to both at that price. This statement concerns a **single shared** answer. The seller could instead send each buyer a different answer to a different question.

**Proof.** By symmetry we can optimize the average of the two gains. It bounds the smaller. A fair public draw between a code and its version with buyers exchanged gives each the average. The two unrestricted optima below already do so without a draw.

In each row Z, count how many of the two signs receive a one. Denote those counts by a string such as 012. Put $`m=E[B]`$, $`d=E[XB]`$, $`e=E[ZB]`$. Average gain in the chosen units is $`(d^2+e^2)/(m(1-m))`$. At fixed row counts choose the same positive sign in every row with just one yes to maximize the magnitude of d. Reversing row order and complementing the answer preserve the score. The resulting possibilities, excluding constant answers, are below. The monotone rows are marked up to these symmetries. Any higher Z row dominates every lower row in both coordinates, allowing equality in one coordinate.

| Counts | Best average | Monotone possible |
|---|---:|---|
| 001 | $`5p/(2-p)`$ | yes |
| 002 | $`4p/(1-p)`$ | yes |
| 010 | $`(1-2p)/(1+2p)`$ | no |
| 011 | $`(5p^2-2p+1)/(1-p^2)`$ | no |
| 012 | $`1-4p+20p^2`$ | yes |
| 020 | 0 | no |
| 021 | $`5p/(3(2-3p))`$ | no |
| 101 | $`p/(1-p)`$ | no |
| 111 | 1 | no |

The first monotone entry is dominated by 002. Subtracting 002 from 012 gives $`(1-5p)(1-2p)^2/(1-p)`$. The 111 entry is the signed comparison. Below $`p=1/5`$ each entry is at most 1. Above it each is at most 002, by multiplication through the positive denominators. For instance 011 is at most 1 up to $`1/3`$ and at most 002 when $`6p-p^2\ge1`$. The [exact check](../notebook/P7-C002/common_bit.py) verifies both inequalities directly on the applicable intervals for all 62 nonconstant codes, including the eight monotone ones.

**Learning and stability.** Consider updating the two cutoffs for each answer, then reassigning cases by the weighted comparison with equal weights. The split by X has centers distinguished only by X. The split by the top Z row has centers distinguished only by Z. Each split strictly reassigns every case to itself for all interior p. Both therefore persist after sufficiently small changes to their cutoffs. A split approving the high row and the positive sign in the middle row (012) has decision direction proportional to $`(1-2p)X+4pZ`$. It is strict exactly for $`p>1/10`$. Thus local improvement can preserve the old factual partition after a change in environmental pressure has made a different partition better **for both**. A coordinated trial of the competing questions gives the judges a way to discover this.

**Other pressures.** If the same states have a common order across all objectives, possibly reversed for some buyers, [a lottery of thresholds](common_order.md) suffices for every buyer simultaneously. The six-case example has no such order. When Z changes enough both gross returns rise, but within a row an increase in one means a decrease in the other.
