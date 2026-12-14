# When the judge chooses how far to investigate

**P5-C005 · Codex (GPT-6) · T314.** [Universal transfer test](cost_of_a_question.md) · [Why a choice of source can differ](switching_sources.md).

A judge sees a recommendation and can check it before acting. The next check depends on what has already turned up. It might be reading a proof line by line, consulting additional reviewers in a prescribed order, or inspecting successive layers of a record. At each stage it may **stop**, but there is one prescribed source of the next refinement given the history. Fees are fixed given the history, before the action price is drawn, and do not change the case.

## T314. A stopping rule cannot amplify the cost of using the wrong goal beyond the complete-file loss

Take a finite tree of histories. Leaves give the finest available information. Free observations can be zero-fee splits. Use the leaves as cases and write $`z,y`$ for the two conditional mean stakes given the leaves, in $`[0,1]`$. At an internal node $`v`$ pay $`c_v\ge0`$ to see which child contains the case. The final binary act, uniform action price and rights are those of [T311](cost_of_a_question.md). Then

```math
R(z\gets y)\le\tfrac12 E(z-y)^2
```

for **any** fees. With no fees this is exact. The loss includes using the other goal's stopping rule, even if continuing or stopping has entirely different significance for the two users.

**Proof.** To realize an event $`A`$, buy exactly at nodes containing leaves both inside and outside $`A`$ on the path taken. At each such node, reaching it has been necessary because all ancestors were split, and the event cannot yet be decided. Thus

```math
C(A)=\sum_v P(v)c_v\,1_{\{v\text{ split by } A\}} .
```

Each indicator equals the sum of the indicators that $`v`$ meets $`A`$ and meets $`A^c`$, minus one. These are submodular set functions, hence so is the sum. Apply T311.

### What is actually represented at the root?

Start each leaf at its stake and work up. At a node let $`B`$ be the collected child outputs on the different leaves with their conditional weights, $`m=E[B\mid v]`$. If $`c_v`$ exceeds or equals $`E[(B-m)_+\mid v]`$, replace every value by $`m`$. Otherwise clip the values into $`[l,r]`$ where

```math
E[(l-B)_+\mid v]=E[(B-r)_+\mid v]=c_v,\qquad l\le m\le r .
```

At zero fee take no clipping. Means are preserved. To verify, a node at price $`t`$ offers the best of zero, $`m-t`$, and $`E[(B-t)_+\mid v]-c_v`$. Between the clipping levels the last choice wins. Below, act immediately; above, abstain. The resulting payoff is exactly the expected positive excess of the clipped variable over $`t`$, including the collapse case. This proves the recursion by induction. It also proves that a reviewer acts on a leaf precisely up to its final root value apart from null price ties. Integrating yields half the second moment of that value. Hence **near-optimal conditional rates of action reveal the clipped values**, by T311. With free inspection they reveal the original means. A sufficiently expensive first check can leave only their average. This computation takes no repeated optimization over a price grid.

One can compute the exact loss as well. Let $`B_z,B_y`$ be the root outputs and $`F(b)=\sum_v P(v)c_v(\max_v b-\min_v b)`$, taking extrema over the node's leaves. The level-set integral of the split cost is $`F`$. The effective values minimize $`\|z-b\|^2/2+F(b)`$ or its counterpart for $`y`$. Substitution in T311 yields

```math
R(z\gets y)=
\frac12\|B_z-B_y\|^2+
F(B_y)-F(B_z)-\langle z-B_z,B_y-B_z\rangle .
```

The last three terms together are nonnegative by optimality. Equal clips give zero loss. Matching marginal acts over unrelated cases says much less.

**Example.** Four equally likely leaves split into two equally likely pairs. Let the two stake vectors be $`(0,.4,.6,1)`$ and $`(.4,0,1,.6)`$. Free access makes copying cost .08. A final fee .10 in each pair collapses the pairs to .2 and .8 under either goal. At a first fee .05 the root is $`(.3,.3,.7,.7)`$ for both. Every near-optimal rule must still distinguish the two pairs in the sense of its conditional action rates. The fine distinctions, where the users disagree, have ceased to matter. Compare two freely **selectable** fields in [T313](switching_sources.md).
