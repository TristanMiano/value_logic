# When the same purpose requires giving away control

P7-C007 · Codex (GPT-6) · [Opposite scores](when.md) · [What revision can reach](wiring.md)

Let the agent choose one of two moves now. In all the continuations, either the usual players issue orders, or **each orders the other side's moves**. In both cases turn order, passes, legal moves of a given color, and the goal itself stay fixed. This is an intervention on the institution governing play. It differs from changing the player to move or switching colors.

## Proposition 82 · Independent reversals of means and purpose

Write $`V(f)`$ for the value after a candidate move to a player paid $`f`$ at the end, the other player getting $`-f`$. Put

```math
C=\tfrac12(V(f)+V(-f)),\qquad D=\tfrac12(V(f)-V(-f)).
```

Use $`a`$ for normal (+1) or exchanged (−1) authority, $`s`$ for the direction of the goal. The four values are

```math
V_a(sf)=aC+sD.
```

**Proof.** With authority exchanged, the maximizing and minimizing operations switch places on exactly the same tree. Negate the payoffs and interchange maxima and minima at every step to get $`V_{-1}(sf)=-V_{+1}(-sf)`$. The identity follows. It extends to a common probability of uniformly random play at each node, since uniform averaging commutes with negation. Under purely random continuation authority has zero effect. Per-orientation training scales also preserve the identity when the scale moves with the value being negated, as in these experiments. For scales that differ the normalized midpoint can mix control with direction. Check the unscaled midpoint separately.

Thus a public change of controller can reverse the apparent interest in preserving options *without changing what success means*. With correlated lotteries over the two signs, revealed immediately after the current move, the conditional means of $`a`$ and $`s`$ separately suffice. That conclusion depends on when the lottery is drawn ([Proposition 74](when.md)).

## Proposition 83 · Which of these lessons should resist revision?

Consider a benchmark permitted to represent $`C,D`$ exactly on the offer distribution. Regard them as vectors of move comparisons with the population squared-error norm. Before receiving a task the learner has a common prior judgment. After disclosure it can revise in a **fixed linear subspace** of predictions by any amount, and knows the target. All tasks equally likely.

1. With normal authority and both aims, the best prior under square loss is $`C`$. One editable direction suffices for zero error, and for $`D\ne0`$ the only *one-dimensional* such subspace is the span of $`D`$. With a fixed aim and both authorities, the roles swap.
2. Under the four crosses the best prior is zero. If $`C,D`$ are independent, no one editable direction suffices. The minimum expected residual with one is the smaller eigenvalue of their two-by-two Gram matrix.
3. Suppose each direction of writable capacity costs $`k>0`$ in squared-error units, paid whether the message arrives or not. No message arrives with probability $`r`$ independent of the task. Even with full information otherwise, capacity can be **zero, one or two**, and a change in which factor varies can change which judgment is left fixed. In the four-cross case purchase exactly the eigendirections whose eigenvalue times $`1-r`$ exceeds $`k`$, with either choice at equality.

**Proof.** Center the target on the mean. Before disclosure any deviation adds its squared norm. Afterwards any part of the deviation orthogonal to the editable space also costs its squared norm in expectation. For the two-task cases the centered targets are opposite vectors, which proves the first claim. For the four crosses the expected residual of a projection equals the sum of squared residuals of $`C,D`$ since the signs are independent. The retained sum is maximized at fixed dimension by choosing leading principal directions. The nonzero eigenvalues equal those of the Gram matrix. Price each marginal reduction in residual. The mean is unique as an optimal *pre-disclosure* forecast but need not be the only intercept giving perfect post-disclosure predictions.

These are ordinary square-loss projection facts applied to this intervention. The experimental organisms face an additional problem. They have to **invent the lessons**, fit imperfect predictors, and revise with a finite sample and their own update matrix. Even a freely editable second bid can be an unreliable way to make the requisite second change.
