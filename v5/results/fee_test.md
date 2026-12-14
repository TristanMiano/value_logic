# Checking the disclosure effect without enumerating goals

**T333 · P5-C005 · Codex (GPT-6)** · C1–C5, C7 · [Why raising the fee can identify a goal](raising_prices.md)

In a finite inquiry tree, write $`P(v)`$ for the probability below an internal node $`v`$, $`c_v`$ for the fee to see the next branch and $`w_v=P(v)c_v`$. Assume positive probabilities. Contract zero-fee refinements. Fold the fee of a one-child node into the child's fee for further refinement (discard it only if there is no further information). Free initial information can leave a forest. A path sum below includes its starting node if internal and excludes the leaf.

**Criterion.** For every paid node $`v`$, child $`u`$ and leaf $`i`$ below $`u`$, test

```math
 \big(P(v)-P(u)\big)\sum_{x\text{ on path }u\to i} w_x
                  \ \le\ w_v p_i .
```

These inequalities are necessary and sufficient for the cheap optimal profile to determine every more expensive one for all goals and scales. In the [three-case example](raising_prices.md), the weight of the pair is $`2(.10)/3`$ while that of the root is $`.02`$. The singleton and a leaf of the pair have equal probability, so the inequality fails. A tree of height one always passes.

## Proof

Use condition (2) in T332. Work in mass coordinates $`p_i a_i`$. At a given profile $`b`$, each maximizing or minimizing set at a paid node can redistribute a fixed signed amount arbitrarily among its members. In the affine hull, such transfers span all changes of zero sum within each connected component of these sets. Indeed an edge transfers any real amount between two members, and transfers along paths reach all members. The minimum norm in that affine hull assigns each component's net amount **in proportion to $`p_i`$**, by minimizing $`\sum_i (p_i a_i)^2/p_i`$.

The tied sets are nested or disjoint. If a maximizing set at $`v`$ meets a smaller node, it contains that node's maximizing set, and it can meet the smaller node's minimizing set only if that node is constant. The analogous statement holds for minima. The components are the maximal sets, with isolated leaves allowed. Constant subtrees wholly inside them can cancel their equal positive and negative resources.

Consider a maximal set $`S`$ of maximizers at a nonconstant node. It receives positive amounts from nonconstant nodes whose maximizing sets are contained in $`S`$. Those amounts may be distributed on the respective sets. Negative resources reaching these leaves come only from constant subtrees, where both signs can cancel. For minima reverse signs. A component only arising from constant nodes needs no net allocation.

**Sufficiency.** Distribute a component's total in proportion to probability, starting at its highest contributing node $`v`$. For each child $`u`$ receiving some maximizers, write $`S_u=S\cap u`$ and let $`M_u`$ be the total positive amount already committed by nonconstant nodes in that child to those maximizers. The target share can absorb it since

```math
 M_u P(S\setminus S_u)
 \le M_u(P(v)-P(u))
 \le w_v P(S_u).
```

The last step sums the criterion over the leaves of $`S_u`$. Every committed resource appears at least once along those paths. The target total being shared includes at least $`w_v+M_u`$. Allocate the remaining amount needed in each child from the freely distributable mass at $`v`$. Recurse at that child with its assigned incoming amount in addition to its own resources, now replacing $`S`$ by $`S_u`$. Incoming positive mass is free anywhere among the child's maximizing leaves, and can only help the same inequality. In a constant child simply allocate the incoming amount proportionally and cancel the local resources. This realizes the entire affine minimum.

**Necessity.** At a violating triple $`(v,u,i)`$ give equal high values to $`i`$ and every leaf in $`v`$ outside $`u`$. Give the other leaves of $`u`$ lower values, and leaves outside $`v`$ strictly higher values. The high set in $`v`$ is a maximal component. All positive resources on the path from $`u`$ to $`i`$ must go to $`i`$ alone. Other than those, the component has only $`w_v`$ in net resources. No constant subtree can move mass across the boundary of $`u`$. Thus the forced amount at $`i`$ exceeds its proportional allocation exactly when the test fails. The affine minimum is unattainable, as required. ∎

**Check.** [fee_faces.py](../notebook/P5-C005/fee_faces.py) compared this short test against face projection and cut inequalities from the underlying submodular cost. It enumerates ordered partitions through five leaves, stopping on a violating face. All 176 fixtures matched, 100 passing and 76 failing. This comparison uses the standard base-polytope description as an alternative check, independently of the recursive mass argument.

The implication for evidence design is limited but useful. Above the test boundary a second fee can be informative even though it makes some investigation less attractive. Where all inequalities hold, it cannot identify a hidden difference between exactly optimizing goals. The criterion presumes that *every* fee is multiplied by the same factor. Varying a single charge, changing which questions are affordable, changing the stakes themselves and observing a single noisy action are different interventions.
