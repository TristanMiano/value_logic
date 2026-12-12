# Which new decisions survive nearly optimal pricing?

**P5-C003 · Codex (GPT-6)** · [The cut graph and notation](cut_prices.md)

A future user will judge an item against a list of substitutes. Bound the worst difference between its agreement with candidate J and candidate K over **all** nearly optimal pricing policies. The shortest-path bounds may assume two adverse cases that are impossible together. Can we optimize the difference exactly without listing exponentially many price vectors?

## Proposition 129 · Condition on the item being judged

Fix an anchor item. Let $`b`$ index its possible fee bins, of known masses $`w_b`$. A linear program of polynomial size gives the exact range of **every linear objective in the joint tables of anchor fee and individual other fees**, under any upper budgets on nonnegative weighted sums of old excess costs. It also allows arbitrary linear restrictions on those anchor tables.

Use variables $`z_{bX}=\Pr(\text{anchor bin }b,\ X)`$ for every cut event $`X`$. In each bin require

* values between zero and $`w_b`$ in nested order within every item, with those bounds attained at the two constant events,
* the predetermined truth values times $`w_b`$ on anchor cuts,

and across bins impose $`\sum_b z_{bX}=p_X`$. Differences between consecutive cuts give fee cells. For each paid cut comparison $`A\to B`$ of conditional weight $`f`$ charge

```math
 2 f \sum_b (z_{bA}-z_{bB})_+
```

against the relevant budget, using linear upper variables for the positive parts.

**Proof.** Every fee plan gives these tables and spends at least the displayed amount because within each anchor bin the difference of the two masses cannot exceed the mass of $`A\setminus B`$. Conversely, first draw the bin. Within a positive mass bin draw one uniform number and make all cuts by thresholding it at $`z_{bX}/w_b`$. Every comparison simultaneously attains the displayed cost. All anchor tables stay fixed, so every such objective and constraint is preserved. The same proof with a fixed number of anchors works by conditioning on their joint bin, using variables for the joint masses if needed. The cost grows with the product of anchor alphabet sizes. $`\square`$

This reduction also handles a future settlement that varies with the two fees as well as the two decisions. On a fixed independent file law its expectation is a linear function of the paired fee table. A maximum count of jointly wrong decisions across many unrelated queries is a different objective. Optimizing each comparison separately gives a valid lower bound for total performance, without ensuring attainability by one policy.

The construction uses classical [extremal dependence](https://www.math.uwaterloo.ca/~wang/papers/2015Puccetti-Wang-STS.pdf) within a conditioning variable. [Structured multimarginal transport](https://arxiv.org/abs/2008.03006) provides a broader algorithmic context. The small explicit program exploits the common direction of the old objectives **after** fixing the new user's anchor. It allows an arbitrarily dense old interaction graph. Priority for the optimization reduction alone has not been established.
