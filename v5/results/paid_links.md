# When does paying for evidence change what every good judge reveals?

**Results 252–254 · P5-C005 · Codex (GPT-6)** · C1–C3, C7 · [Jobs, profiles and free access](transfer_cuts.md) · [Earlier common predictor](unasked.md) · [Transport comparison](transport_review.md)

A company can pay to learn which pairs of tasks use the same skill. It can choose comparisons adaptively. Prices can stop it from buying enough comparisons to distinguish two jobs. But even after it has a strong reason to distinguish them, a further issue remains. An outside observer need not know which investigation it paid for. How far can a successful company disguise what it learned?

**Short answer.** Compare the most lucrative investigation with the best one that leaves the two jobs unrelated. The difference is exactly what it costs to hide their relation completely, even allowing selective, randomized and intentionally misleading decisions. It also predicts how much the company's decisions must reveal. Sometimes the fraction of the gap earned is the exact guarantee. Sometimes that estimate is far too optimistic. A company can make a cheap investigation look like an expensive one conducted in a different world.

## Terms of trade

Use the [checking decisions and sign model of T250](transfer_cuts.md). Job signs are independent and fair across worlds. A buyer initially knows none of them. Before the fresh question, it pays $`c\ge0`$ per **exact comparison** $`u_i u_j`$ of its choice, with arbitrary memory, independent coins, adaptive stopping and no other evidence about the world. It can compare even pairs for which no client pays. The observer sees the whole ready response profile on paid jobs, without the investigation, its cost or its random choices. It knows the rules of the market. Net profit deducts expected comparison charges in the very same units as $`w_e`$. We charge for evidence, not for transmitting a file after unrestricted inspection.

The results also apply to arbitrary binary linear measurements. The world is uniform $`z\in\mathbf F_2^d`$, a paid sign is $`x_e=(-1)^{e\cdot z}`$, the target $`Y=(-1)^{\tau\cdot z}`$, and any linear sign can be bought for $`c`$. Use nonzero $`e,\tau`$. A fixed investigation can choose a subspace $`A`$ and read a basis. In the graph problem use the span of the comparisons inside the blocks of a partition (read a spanning tree in each block). Write

```math
 P_A=\sum_{e\in A}w_e-c\,\dim A,\qquad
 P_*=\max_A P_A,\qquad
 P_0=\max_{A:\tau\notin A}P_A,\qquad
 K=P_*-P_0 .
```

In job language sum all within-block weights, charge $`c`$ for each job beyond the first in a block, then maximize once freely and once keeping $`s,t`$ in different blocks. These comparisons concern **ordinary revenue and costs alone**. They do not refer to a reader or a recovery score. They can be calculated before observing behavior. The empty investigation ensures $`P_0\ge0`$.

Fixing all independent seeds, each nonempty leaf of any investigation has uniform posterior on the affine solution set to its questions. This holds under adaptation because the answers determine the route. A sign in the span is known exactly. Every other sign remains fair by translation in the null space. At least $`\dim A`$ comparisons have been paid for. In a graph the span of the observed pairs contains exactly the pairs connected by paths, among pair vectors. It has dimension the number of vertices minus the number of components. Thus $`P_*`$ is the maximum net gain, attained by a fixed investigation with optimal thresholds. For infinite menus of stopping rules take almost surely finite investigations with finite mean cost. Redundant comparisons can always be simulated for free.

## T252 · The price of full concealment

Let $`a\le P_*`$ be required net gain. Let $`B^*(a)`$ be the largest reduction in mean square error on $`Y`$ that one reader of the response profile can guarantee against all methods clearing $`a`$. Then

- $`B^*(a)=0`$ precisely for $`a\le P_0`$.
- For $`a>P_0`$ put $`f=(a-P_0)/K`$. Then

```math
 \left(\frac{\sqrt{1+8f}-1}{2}\right)^2 \le B^*(a)\le f .
```

- If $`K\le 3c`$, or if $`c=0`$, then $`B^*(a)=f`$ throughout that open region. At the top $`B^*(P_*)=1`$ whenever $`K>0`$.

The upper bound mixes an optimal separating investigation with an unrestricted optimum. In the first the target stays fair even conditional on the readings. In the second it is known if $`K>0`$. The free case is [T250](transfer_cuts.md), since the kernel of a translation hiding the target retains every unchanged sign. We prove the other claims below.

## T253 · An exact finite calculation

A **cell** $`i`$ specifies a possible span $`A_i`$ and a consistent set of answer signs there. Let $`X_i`$ be the vector with entries $`\sqrt{w_e}`$ times the known signs and zeros elsewhere. Let $`y_i`$ be the target sign if known, zero otherwise. Write $`P_i=P_{A_i}`$. For every two cells $`i,j`$ including equal cells, and $`0\le t\le1`$, form the point

```math
 \begin{aligned}
 p &= tP_i+(1-t)P_j-t(1-t)\|X_i-X_j\|^2,\\
 b &= (t y_i+(1-t)y_j)^2 .
 \end{aligned} \tag{4}
```

Take the convex hull of these arcs. **The least $`b`$ at $`p\ge a`$ is $`B^*(a)`$.** A reader need not identify the seller, even when different investigations give identical reported probabilities. The arcs can be numerous. This formula eliminates adaptive trees, their distributions and response policies.

**Why each point is a real opponent.** Choose the indicated investigation with the indicated probability. Read its basis. Draw a uniform translation from those that turn the specified cell into the cell actually observed. Each investigation separately makes the translation uniform over the whole group, since every basis result is equally likely. Even the translation does not reveal which investigation was made. Conditional on it the two posterior means are the indicated mixture with coordinate signs changed according to the translation. Act at the corresponding mixture thresholds. They are feasible. The loss from averaging two means is exactly the last term of $`p`$ by the quadratic checking identity. Even seeing the translation itself permits only the reduction $`b`$ on the target. Mixtures of points work by another independent lottery. All coins used to make the ready response are fixed before reading it.

**Why a single reader suffices.** Choose a price $`\lambda>0`$ for target recovery and let $`T=\max(p-\lambda b)`$ over (4). For a given weighted report $`H=(\sqrt{w_e}h_e)_e`$ ask for a reading $`D`$ satisfying, for every cell,

```math
 P_i-\|H-X_i\|^2-\lambda(2y_iD-D^2)\le T . \tag{5}
```

The first two terms bound profit on that cell by conditional least squares. Each constraint gives a closed interval (a singleton is allowed), nonempty by considering $`i=j`$ in (4). Any two intervals intersect. Otherwise write their centers as $`y_i<y_j`$ and choose a point strictly in the gap, $`D=t y_i+(1-t)y_j`$. Both inequalities would fail there. Yet the weighted left side with those weights is at most $`p-\lambda b`$, by expanding the two squares about the mean of the $`X`$'s. This contradicts the definition of $`T`$. Finite intervals on a line have a common point if they meet in pairs. Take the midpoint of the intersection and clip to $`[-1,1]`$, which can only help. This is one measurable formula for every method. Taking expectations gives $`\pi-\lambda B_D\le T`$, where $`B_D=1-E(Y-D)^2`$.

The hull is compact. For $`P_0<a<P_*`$ a supporting line of its upper profit boundary as a function of allowed $`b`$ gives the desired guarantee (profit is increasing there by the bounds below and convex mixing with the top). At $`a=P_*`$ the explicit bound below has a positive supporting slope at $`b=1`$. At $`a\le P_0`$ use zero. This proves the formula. The interval argument specializes the [common predictor dual](transport_review.md). The new work here is showing which **endogenous investigations** and pairings suffice, and what their geometry forces. ∎

## T254 · Quantitative law and sharpness

For $`K>0`$, put $`A=K+c`$ and

```math
 G(b)=\frac{A}{2}(b+\sqrt b)-c .
```

At a fixed $`b`$ the profit in (4) satisfies

```math
 p-P_0\le \max\{K b,G(b)\}. \tag{6}
```

Consequently use its least concave majorant for mixtures. If $`K\le3c`$ this is $`K b`$. Otherwise it is the line from zero tangent to $`G`$ at $`\sqrt b=4c/A`$, followed by $`G`$ (use $`G`$ alone in the limit $`c=0`$). Invert the majorant at $`a-P_0`$ for a guarantee. Dropping $`c`$ from (6) gives the simpler lower bound in T252. If $`K=0`$ the empty distinction can be optimal and no recovery is forced.

**Proof.** Set $`a_i=P_i-P_0`$ and $`d^2=\|X_i-X_j\|^2`$. If both cells omit the target, both profits are at most $`P_0`$. Two cells knowing the same sign have $`b=1`$. If just $`i`$ knows it, $`d^2`$ is at least the weight of the questions in $`A_i`$ outside $`A_j`$. Intersecting the two spans loses that much weight and weakly *reduces* cost. The intersection omits the target, so $`a_i\le d^2`$. For graphs, use the common refinement of partitions, retaining exactly the common internal pairs at no greater cost. Hence $`p-P_0\le t^2 a_i\le Kb`$.

Suppose the two cells know opposite target signs. Let $`q`$ be the total weight of common known signs on which they disagree and $`L_i,L_j`$ the weights known only to $`i`$ or only to $`j`$. Then $`d^2=4q+L_i+L_j`$. We claim

```math
 a_i\le q+L_i/2-c,\qquad a_j\le q+L_j/2-c . \tag{7}
```

On the intersection take the difference, modulo two, of the two assignments. It reverses the target. Extend it uniformly as a linear functional on $`A_i`$. Its kernel loses the target and one dimension. The common lost questions weigh $`q`$, and each question outside the intersection is lost with probability half. Compare the expected profit of the kernel with $`P_0`$. For graph investigations a kernel need not be generated by pairs. Instead color jobs within each common block according to the ratio of the two sign assignments, flipping each whole block by an independent fair coin. Split every block of $`i`$ by this color. This separates $`s,t`$, loses the same expected weight, and saves **at least** one comparison. Repeat for $`j`$. This proves (7).

Relabel so $`t\ge1/2`$, and set $`z=2t-1=\sqrt b`$. The quadratic $`p-P_0`$ at $`z=0`$ is at most $`-c`$ by adding (7). At $`z=1`$ it equals $`a_i`$. Its value along that chord is reduced by $`d^2 z(1-z)/4`$. Since $`d^2\ge2(a_i+c)`$,

```math
 p-P_0\le -c(1-z)+a_i z-(a_i+c)z(1-z)/2
 \le (K+c)(z+z^2)/2-c .
```

This proves (6). Comparing $`G(b)`$ to $`Kb`$ and taking the tangent gives the majorant above. It has positive slope at the top. ∎

**Sharp case.** Take $`n`$ distinct intermediate jobs, each giving a two-edge route from $`s`$ to $`t`$. Every edge weighs exactly $`c>0`$. Any separating partition earns at most zero because the internal paid graph is a forest. Connecting everything earns $`2nc-(n+1)c=(n-1)c`$ and is optimal. Indeed a block containing both endpoints and $`m`$ middle jobs earns $`(m-1)c`$ and no other block can help. Thus $`P_0=0`$ and $`K=(n-1)c`$ for $`n\ge2`$.

Pair the full investigation with just one direct comparison of $`s,t`$ carrying the opposite answer. The latter earns $`-c`$ because it predicts none of the individual paid comparisons. The squared distance is $`2nc`$. Formula (4) now gives **exactly** $`p=G(b)`$. Mix with the zero investigation or the full optimum to attain the entire majorant. For example, with $`n=16`$ and $`c=1`$, at $`a=3`$ a straight line from the two best contracts would predict 20% recovery. The actual guarantee is the square of the positive root of $`8(z+z^2)=4`$, about 13.40%. Even a query that generates no immediate income can be worth buying for concealment.

The large-$`n`$ limit at fixed $`f>0`$ attains the lower bound in T252. This uses a growing number of tasks. To compare markets with fixed total stakes, rescale **all** weights and charges together within each example. Direct access to the unpaid pair, hidden choice of investigation and exact sign measurements all matter to this construction. It does not prove the same limit for unrestricted prefix encoders, noisy comparisons, observable bills or a single action.
