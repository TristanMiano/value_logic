# One test sold as a whole

**T289 · P5-C005 · Codex (GPT-6)** · C1–C5, C7 · [Varying binary measurements](private_stakes_test.md) · [Bundling with an unknown test](opaque_adviser.md) · [Other explanations](test_review.md)

Keep two priced actions in $`n\ge2`$ states. A supplier chooses **one** test, used for all customers. Buying reveals one of $`K`$ possible outcomes to the buyer. The observer sees the purchase policy across the two prices but never sees the test result, the customer's later act, prior probabilities $`\pi`$ or differences in stakes $`d`$. The physical conditional law of the test is public. Can a supplier arrange that being good at this purchase alone requires the policy to encode both unknown vectors, even when several test outcomes have the same decision value?

**Yes. The minimum possible number of outcomes is $`2n-2`$.** This is uniform identification over all strictly positive priors and state-dependent $`d\in[-1,1]^n`$ with at least two distinct entries. It requires the varying action price and purchase fee of [T287](private_stakes_test.md). It does not require varying the test, buying pieces separately or observing an actual outcome. A price-independent advantage added to *both* actions in a state cancels by definition. A constant difference between the two actions gives a flat zero price for any test.

For example, a test in four states can have six distinct reported outcomes and still be sold only as a single service. The theorem concerns how much information **competent choice of the service** encodes. The observer has access to a response curve. A single purchasing decision cannot communicate all these parameters.

## Why fewer outcomes cannot work

Write $`w_i`$ for row $`i`$ of the conditional probability matrix, so $`\sum_i w_i=\mathbf1`$. Drop impossible outcomes. Define $`\nu_j=\pi_j d_j`$, $`m=\sum_j\nu_j`$, $`p_i=w_i\cdot\pi`$, $`x_i=w_i\cdot\nu/p_i`$. At relative price $`t`$, the willingness to pay is

```math
          G(t)=\sum_i p_i(x_i-t)_+-(m-t)_+ .
```

Suppose $`K\le2n-3`$. Take any interior prior. Choose a small nonzero $`\nu`$ annihilated by the first $`\min(n-1,K)`$ rows, so those outcomes have $`x_i=0`$. There are at most $`n-2`$ other rows. Perturb the prior by a nonzero vector orthogonal to those other rows and to the constant. Keep $`\nu`$ fixed, adjusting $`d`$ accordingly and keeping stakes strictly inside the allowable interval. This preserves the whole curve. Indeed every remaining probability is unchanged, the tied outcomes still have the same combined probability, and $`m`$ has not moved. The zero conditional mean and nonzero vector ensure nonconstant stakes in both worlds. The argument permits fully known conditional test probabilities.

## Building a test that survives all ties

The curvature of the piecewise linear curve is the signed measure

```math
             G''=\sum_i p_i\delta_{x_i}-\delta_m .
```

Extend the curve by zero outside $`[-1,1]`$. A visible change of slope gives the total probability of all outcomes tied at that value. This is only an **unlabeled** probability. Two obstacles are knowing which outcomes contributed and guaranteeing enough separate values for every private objective.

Take $`K=2n-2`$. Give the rows distinct base masses $`c_i=2^{i-1}/(2^K-1)`$, so distinct subsets have distinct sums. Choose vectors $`v_i`$ in $`\mathbb R^{n-1}`$ of weighted mean zero under $`c`$, append a zero final coordinate and put

```math
                 w_i=c_i(\mathbf1+\tau v_i).
```

Take $`\tau>0`$ sufficiently small. All entries are positive. For any subset $`I`$, its total probability is within $`\tau\max_i\|v_i\|_\infty`$ of $`\sum_{i\in I}c_i`$, uniformly over priors. Choose this error less than a quarter of the minimum subset spacing. Then a probability identifies its subset, even if many outcomes are tied.

Use two further properties of the vectors, listed in their original $`n-1`$ coordinates.

1. Any $`n`$ disjoint nonempty groups of indices have affinely independent weighted centroids. Thus the $`n`$ corresponding row sums are linearly independent for every $`\tau>0`$.
2. Include $`v_0=0`$ for the no-test mean. For every cycle-free graph of $`n-1`$ edges on these $`K+1`$ points, the edge differences are independent.

**Existence.** Start with arbitrary independent continuously distributed vectors with a density, then subtract the same weighted mean. For property 1 each fixed collection of disjoint groups had independent continuous centroids before centering. For property 2 view point zero before centering as the weighted mean. Formal edge differences on a forest are independent by eliminating leaves. Substituting this weighted mean cannot introduce dependence. Its only formal relation has coefficients $`(-1,c_1,\ldots,c_K)`$. Every linear combination of the edge differences sums to zero in each component. The relation fails that test since the forest has a component away from zero. Thus each fixed determinant is nonzero almost surely. Only finitely many tests are needed. They are strict, so rational vectors can also be chosen.

The second property persists uniformly for all priors on replacing the vectors by $`a_i=v_i/(1+\tau v_i\cdot\pi)`$, with $`a_0=0`$, by compactness and sufficiently small $`\tau`$. Recall $`u_j=\pi_j(d_j-m)`$. Then

```math
                x_i-m=\tau a_i\cdot u .
```

Only the first $`n-1`$ coordinates of $`u`$ occur and cannot all vanish for a nonconstant objective with positive prior. Within each group of equal values among $`x_0=m,x_1,\ldots,x_K`$, connect the indices by a tree. The resulting forest has at most $`n-2`$ edges. Otherwise its differences would annihilate the nonzero direction despite property 2. Hence at least $`K+1-(n-2)=n+1`$ distinct values remain. **At least $`n`$ are away from the original mean**.

At these values both the positive atom masses and locations are observed. Decode their subsets and write $`W_I=\sum_{i\in I} w_i`$. For each such group we know $`W_I\cdot\pi`$ and $`W_I\cdot\nu`$, the mass and the mass times the location. Property 1 recovers both vectors. The original mean is the unique negative atom. This proves sufficiency. ∎

## How much does imperfection matter?

For this fixed construction compare any two models. With $`b=\max(\|u\|_2,\|u'\|_2)>0`$, they obey the **lower** distance bound of [T287](private_stakes_test.md), now with a positive constant depending on the test and $`n`$. The upper bound with such constants follows directly by the positive parts formula on intervals of length $`O(b)`$, translating one mean to the other first. Each positive-part change for aligned means is $`O(\|u-u'\|+b\|\pi-\pi'\|)`$ there, since the probabilities are bounded below. Thus the same regret interpretation applies, with potentially very poor constants.

**Proof of the lower bound.** Suppose the first world supplies $`b`$. Cluster the two worlds' atom locations jointly, including both means. Join neighbors whose distance is less than $`\lambda b`$. For sufficiently small fixed $`\lambda>0`$ there are still at least $`n`$ clusters containing first-world outcomes away from its mean cluster. Otherwise we could select $`n-1`$ forest edges on first-world indices with all differences in location at most $`(2K+2)\lambda b`$. The uniform lower bound on the smallest singular values in property 2, and $`\|u_{1:n-1}\|\ge b/\sqrt n`$, forbid this.

Let $`e=\|G-G'\|_{L^2(dt/2)}`$. Each such cluster has a smooth cutoff equal to one on it and zero on all other clusters, with transitions on intervals of width proportional to $`b`$. The $`L^2`$ norm of the second derivative is $`O(b^{-3/2})`$ by rescaling a fixed smooth transition. For that cutoff times $`t-m`$ the norm is $`O(b^{-1/2})`$ since all the selected clusters lie within $`O(b)`$ of $`m`$. Integrate twice by parts. Thus differences in signed mass and signed first moment about $`m`$ in each selected cluster are respectively $`O(e/b^{3/2})`$ and $`O(e/\sqrt b)`$.

Unless $`e`$ is at least a fixed positive multiple of $`b^{3/2}`$, each selected cluster must have the **same** subset in the two worlds and cannot contain the other mean. This follows from strictly positive first-world mass, the nonpositive signed mass of any cluster containing a mean and the subset spacing. Invert the $`n`$ row sums of property 1. This bounds $`\|\pi-\pi'\|`$ by $`O(e/b^{3/2})`$ and $`\|\nu-\nu'-m(\pi-\pi')\|`$ by $`O(e/\sqrt b)`$. Summing coordinates in the latter bound gives the same order for $`|m-m'|`$, and then for $`\|u-u'\|`$. If $`e`$ is larger the desired bound holds by boundedness and the truncated mean term. ∎

**Design cost.** The weights encode subsets deliberately and have exponentially small spacing. The prescription for $`\tau`$ may weaken the test still further. The exact count does not make this an attractive instrument at modest precision. [Varying simple binary tests](private_stakes_test.md) avoids reliance on exponentially separated probabilities.
