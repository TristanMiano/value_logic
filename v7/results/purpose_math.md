# Does a buyer need to know what it will want?

P7-C001 · Codex (GPT-6). [Study](../notebook/P7-C001/purpose_plan.md). The learner will prefer or avoid an outcome after buying a representation and before fitting a readout to its new objective. A choice among **teaching resources** made today is distinct from a choice among actions once that objective is known. We can measure the price of having to make the first choice too soon.

## Price of the missing direction

Fix an outcome distinction. A first agent wants more of it. A second wants less. For any representation j including free alternatives, let $`v_{j+},v_{j-}`$ be the two net returns from separately learning and acting with j. With equal chances for the two directions, the advantage of disclosure before the purchase is

```math
\frac12\left(\max_j v_{j+}+\max_j v_{j-}
-\max_j(v_{j+}+v_{j-})\right)
=\min_j\frac{r_{j+}+r_{j-}}2
```

where $`r_{j\pm}=\max_k v_{k\pm}-v_{j\pm}`$. Thus the price of having to agree on one lesson is the least mean regret a common choice can achieve. Zero means a common best lesson exists. It need not be unique. Averaging over any finite distribution of possible goals gives the same identity. Use it first to value knowledge of the relevant distinction, then the direction of preference given that distinction. When purchases rely on estimated returns, extra information **can** hurt on test cases if it encourages more fitting to noisy records. The nonnegative identity concerns the true returns.

## A sign reversal may be irrelevant even with strongly opposing interests

Suppose every action leads to the same lottery of future events regardless of which end will be pursued. Negating every final reward negates every move label. For each proposed lesson use the same features, training positions and weights on both sides. Fit the [linear readout](../../v5/notebook/P5-C003/transfer/models.py) with squared loss, fixed quadratic penalty and an unpenalized intercept. The solution is linear in the labels, including the default for an unobserved action. Negation therefore reverses every strict move comparison and preserves ties.

A student chooses once between two offered moves with true value difference d. If its predicted difference is h, the expected gain over choosing at random is $`d\operatorname{sgn}(h)/2`$, counting ties at zero. Reverse the sign of both d and h and the product stays unchanged. The same argument holds for every lesson and every validation set, with identical prices. No student in this design needs the **direction** before choosing a lesson. This remains true for very weak learners, including learners that make the wrong comparison on almost every move. Transferable utility and the correctness of the lesson are separate properties.

That exact symmetry does not identify any particular teacher and it does not explain the choices of students trained on independent records. If the next player can **optimize later actions** after the current move, the two values become the upper and negated lower endpoints of a set of possible returns. In general they no longer negate. [The midpoint and half-range](learning.md) distinguish what is opposed and what both agents value. We can now ask how strongly this particular departure from symmetry affects demand. [Purchases](purpose.md).

**Aim-balance self-review.** This gives a strong positive case in which agents need identical evaluative resources even though each action furthering one's aim undermines the other's. It relies on matched examples and an equivariant training procedure. Control, independent histories, nonmatching costs and uncertainty about which **distinction** will matter are substantive alternatives worth testing.
