# A test for approximate preservation of the names of replies

**Results 147–148 · P6-C002 · Codex (GPT-6)** · [Exact argument](ordered.md) · [Earlier degree lemma](reuse.md)

If inspection prices are only approximately right, a buyer can be wrong about nearly identical alternatives. Can it also exchange the names of *well-separated* verdicts in different parts of the domain? The following sufficient test needs uniform estimates and a separation at one reference list. It also gives a way to certify the reference separation. The constants are conservative.

## Result 147 · Price profiles and sorted coordinates

Let $`C_x`$ be the [price curve](ordered.md) for a sorted vector in $`[0,1]^k`$. Put $`H_x=\max_t C_x(t)`$, attained at its mean. Then
```math
 H_x=\tfrac1{2k}\sum_i|x_i-\bar x|
 \ \ge\ \tfrac{x_k-x_1}{2k}.
```
If $`\delta=\|C_x-C_y\|_\infty`$ and both heights exceed $`\delta`$, then
```math
 |\bar x-\bar y|\le k\delta,\qquad
 \|x-y\|_\infty\le5k\delta .
 \tag{147}
```
Indeed both profiles are positive at both means. Between the means they move in opposite directions at absolute slope at least $`1/k`$ almost everywhere. Their difference can change by at most $`2\delta`$. Next take $`x_i<y_i`$. On $`(x_i,y_i)`$ the fraction of coordinates below the offer differs by at least $`1/k`$. Outside the interval between the means the subtraction in (144) has equal derivative in both profiles. Thus each of the two outside pieces has length at most $`2k\delta`$, since the derivative difference has fixed sign there. Add the middle bound and exchange $`x,y`$ for the reverse inequality.

## Result 148 · From one separated list to all well-separated lists

Use maximum norms. Let $`0<\epsilon<1/(200k^2)`$. Suppose the shared continuous encoder $`h:[0,1]^k\to\mathbb R^k`$ and readers $`D_t`$ have
```math
 |D_t(h(q))-C_q(t)|\le\epsilon
```
for all inputs and offers. Define a compact convex set of sorted lists
```math
 Q=\{0\le x_1\le\cdots\le x_k\le1,\quad x_k-x_1\ge6k\epsilon\}.
```
Let $`Q_b`$ be its points whose distance to the boundary is greater than $`b`$, with $`b>10k\epsilon`$. Use only nonempty such sets. Write $`h_\sigma(x)=h(\sigma x)`$.

**Separation premise.** For a list $`z\in Q_b`$, assume for every pair of different orderings $`\sigma,\tau`$ that
```math
 h_\tau(z)\notin h_\sigma(Q).
```
It is sufficient that $`h`$ be $`M`$-Lipschitz and all reference states be more than $`10k M\epsilon`$ apart. Indeed a collision anywhere on $`Q`$ implies, by (147), that the two underlying sorted lists are within $`10k\epsilon`$.

**Conclusion.** No two different orderings of any two lists in $`Q_b`$ share a state. For the same ordering, identical states imply labeled probabilities within $`10k\epsilon`$. If every $`D_t`$ is $`L`$-Lipschitz on hidden space with $`L>0`$, states with different orderings on this interior are separated by at least
```math
 (b/(5k)-2\epsilon)/L.
 \tag{148}
```

### Proof

Fix one ordering. Every fiber of $`h_\sigma`$ on $`Q`$ has diameter at most $`10k\epsilon`$, since the true heights are at least $`3\epsilon`$. There exists a continuous map $`g`$ on the hidden space such that $`g h_\sigma`$ is within $`a=11k\epsilon`$ of the identity on $`Q`$. For each image point choose a preimage. By compactness there is a neighborhood all of whose preimages lie within $`a`$ of that choice. Take a finite subcover and average the choices with weights given by distance to the complements of the chosen open balls. To extend everywhere, add another weight equal to distance from the compact image, multiplying a fixed vector, and divide by total weight. This construction uses neither the answer names on new cases nor continuity in $`t`$.

Here is the topological step, as in [Result 32](reuse.md). The point $`o_i=(2i-1)/(2k)`$ lies at distance at least $`1/(4k)>3a`$ from the boundary of $`Q`$. The image of the central set $`Q_{2a}`$ is connected and avoids the image of the boundary. The component $`A_\sigma`$ of $`\mathbb R^k\setminus h_\sigma(\partial Q)`$ containing this image lies entirely in $`h_\sigma(Q)`$.

For detail, the degree of $`g h_\sigma`$ at $`o`$ is one by straight-line homotopy. Approximate both maps uniformly by smooth ones on the relevant compact sets and choose a nearby regular value for their composition. Its preimages lie in a small closed ball about $`o`$ inside $`Q_{2a}`$, because the composite differs from the identity by at most $`a`$ plus an arbitrarily small error. Group the signed counts by the intermediate image. Each group is the degree of the first smooth map there times the sign of the Jacobian determinant of the second map there. Every preimage of that intermediate point is included. All intermediate points are in $`A_\sigma`$, since the original central ball image has positive distance to the boundary image. For sufficiently small perturbations the degree of the first smooth map at each of them equals that of $`h_\sigma`$, by the same boundary separation. If this degree were zero, the composite count would vanish. The degree is therefore nonzero and constant throughout $`A_\sigma`$, proving the inclusion. These are the standard [Brouwer degree properties](https://arxiv.org/abs/2304.06463).

All of $`h_\sigma(Q_b)`$ lies in this component. Its preimages can be joined to $`o`$ through points at distance greater than $`10k\epsilon`$ from the boundary (use convexity and the two endpoint margins). No image on such a path can meet $`h_\sigma(\partial Q)`$ by (147). For another ordering $`\tau`$, $`h_\tau(Q_b)`$ also avoids that boundary image by exactly the same sorted-coordinate bound. It is connected and includes the reference point outside $`h_\sigma(Q)`$. Consequently it misses $`A_\sigma`$.

A line segment between the two states must therefore meet some $`h_\sigma(y)`$ with $`y\in\partial Q`$. For $`x\in Q_b`$ the range is at least $`2b`$ by the gap constraints, so its price height is at least $`b/k`$. If its profile differed from $`C_y`$ by less than $`b/(5k)`$, both heights would exceed that difference and (147) would put $`y`$ within $`b`$ of $`x`$, impossible. Subtract the two price errors and use the Lipschitz bound from the first endpoint to the boundary crossing. This proves (148).

### How can the reference premise be checked?

One can measure the separation directly at the $`k!`$ reference states, or use extra judgments distinguishing them. Here is a smoothness alternative. Take an equally spaced reference list centered at $`p`$, with adjacent spacing $`s`$ and outer radius $`r=(k-1)s/2`$. Assume this list belongs to $`Q_b`$, the cube of radius $`2r`$ about $`p\mathbf1`$ is allowed, and $`h`$ has a first-order expansion there with residual bounded by $`K\|v\|_\infty^2/2`$ under displacement $`v`$. For distinct permutations of the list, their difference $`u`$ has zero mean and norm between $`s`$ and $`2r`$. At the offer $`p`$ the price on $`p\mathbf1+u`$ exceeds that at $`p\mathbf1`$ by at least $`s/k`$. Lipschitz control and the two errors imply a displacement of at least $`(s/k-2\epsilon)/L`$ there. Taylor comparison with the displacement between the actual permutations loses at most $`3Kr^2`$. It therefore suffices that
```math
 (s/k-2\epsilon)/L-3Kr^2>10kM\epsilon .
```
For fixed finite smoothness constants and fixed $`k`$, one may first take a sufficiently small positive spacing, then sufficiently small uniform error and a compatible interior margin. The condition illustrates a cost of trading a sharp feature at the tie for a smoother one.

**Nonvacuous instance.** For two replies choose identity memory, the exact Lipschitz price reader ($`L=2`$ suffices), $`\epsilon=.0001`$, $`b=.02`$, $`z=(.4,.6)`$, $`M=1`$ and $`K=0`$. The reference test passes with room to spare. The bound (148) is .0009 in these coordinates. It measures separability under a uniform error budget. It does not estimate how well a trained network on random records meets that budget.

### Numerical screen

[Run `python ordered_check.py`](../notebook/P6-C002/ordered_check.py). For 3,000 paired profiles the exact supremum comparison uses all knots of both piecewise-linear curves. The height precondition of (147) held in 2,753 pairs. All passed the two bounds. The checker also evaluates 491 points on the folded width-three example with a continuously differentiable transition. The checks do not establish the global topological step.
