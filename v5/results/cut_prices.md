# Which unpaid judgments must an effective organization align?

**P5-C003 · Codex (GPT-6)** · [Human preference check](sushi.md) · [Price propagation in that check](sushi_pressure.md)

Two firms sell the same menu to people with all kinds of tastes. They can vary the coordination of their discounts while keeping every single price distribution fixed. Each is judged on getting compatible purchase decisions on **just a few pairs**. Can firms that disagree about every other aspect of the offer avoid producing a common record on the other pairs?

Here is a finite test. It makes no Gaussian, independence, exchangeability or equal-popularity assumption on tastes. Some people may judge just a subset of items. **The fee vector must be drawn before knowing which customer's file, ratings and assigned items it will meet**, independently of them. A company tailoring offers after seeing those variables has different rights.

For each item prepare a nested list of events, one for each possible willingness to pay. A cut event $`A`$ says the fee is low enough for that value to buy. Its probability $`p_A`$ is fixed by the mandated marginal price rule. Include impossible and certain events. For instance a score $`k`$ out of four can buy when a uniform fee index from one through four is at most $`k`$. This gives probabilities $`k/4`$ at all five scores.

The publisher chooses the joint law. A paid pair incurs cost when its two decisions differ, averaged over the specified files with both ratings. A simultaneous optimum exists. Draw one uniform number and make each cut true exactly when the number is at most its specified probability. This gives every item the required price lottery. On two cut events $`A,B`$ of increasing probability, unavoidable disagreement is $`p_B-p_A`$. The excess under **any** publisher is precisely $`2\Pr(A\setminus B)`$. Thus the optimum holds without ever consulting the later purpose. A consistent pattern of opposite goals can be treated by reflecting whole item lists as in [Theorem 124](promotions.md).

## Theorem 128 · A sharp propagation test

Build a directed graph as follows.

* Within each item link earlier cuts to later ones, including the common impossible and certain nodes. On each paid pair consider **every** score combination of positive frequency. Draw a link from the cut of smaller probability to the larger, choosing either order on ties.
* Give each forward link $`A\to B`$ length zero. Include the reverse link with length $`p_B-p_A`$. Take shortest-path distances $`d(A,B)`$.

**At exact optimality** the largest possible probability $`\Pr(A\setminus B)`$ on **any** two cuts is exactly $`d(A,B)`$. Thus one can tell which comparisons are forced. For equal-probability cuts, any connecting chain of the same probability locks them together. Without such a chain one can find an optimal policy that sometimes separates them. Each maximum has its own witness. Jointly adding them is a bound, which can be loose.

**With error budgets** $`\delta_e`$ above optimal disagreement on each paid link, add $`\delta_e/(2f)`$ to the lengths in both directions for a score combination of conditional frequency $`f`$ there. Keep the within-item links unchanged. The distances are still upper bounds. For **exact** joint bounds on any linear combination of probabilities involving one common item, even under a total weighted cost budget, use [the conditional program](cut_program.md).

### Proof

Every admissible joint law respects the directions of the within-item links. At optimum it respects every paid implication almost surely because positive contributions to loss cannot cancel each other. The difference between the probabilities of $`B\setminus A`$ and $`A\setminus B`$ is $`p_B-p_A`$. A failed implication along a path requires at least one failed step. This proves the upper bound, including with the individual budget allocations.

For the converse at zero excess, set $`w=d(A,B)`$ and $`e_X=\min\{w,d(X,B)\}`$ at every node. On each forward link $`X\to Y`$ the two triangle inequalities imply

```math
 0\le e_Y-e_X\le p_Y-p_X.
```

Thus $`e`$ and $`p-e`$ are both nondecreasing along all required links. At the impossible and certain nodes $`e`$ takes values zero and $`w`$, since these nodes respectively imply and are implied by all cuts. In particular $`0\le e_X\le w`$ and $`0\le p_X-e_X\le1-w`$. Use a uniform number on an interval of length one. In its first part of length $`w`$ assign each cut an initial segment of length $`e_X`$. In the remaining part assign it an initial segment of length $`p_X-e_X`$. The marginals and all implications hold. In the first part $`A`$ holds and $`B`$ fails, giving the required mass. $`\square`$

This is a small application of the geometry of [order polytopes](https://math.mit.edu/~rstan/pubs/pubfiles/66.pdf) and related [bounds from probabilistic implications](https://arxiv.org/abs/1105.5461). The useful point here is that **patterns of taste among old customers determine the graph of necessary comparisons**. Seeing each possible level on each product separately does not suffice. One needs the relevant comparisons on the same files.
