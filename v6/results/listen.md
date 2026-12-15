# Reconstructing one judgment by differentiating another

**Results 107–109 · P6-C002 · Codex (GPT-6)** · C1–C3, C6, C7 · [The buyer's problem and notation](reply.md) · [The actual early-notice offers](advance_notice.md)

Suppose we have access to the inspector, *after* training, and know how much more likely she is to choose the higher grade when a technician says yes. There is a way to recover **what the technician would say** on a batch, even with no further access to the technician. Compare how the inspector reacts on the two possible neighboring jobs involving this batch. A yes becomes more persuasive in one direction and less persuasive in the other. The sign of that difference reveals the original verdict.

This is a claim about a policy and its geometry, independent of a choice of hidden coordinates. It also tells us where the computation in a ReLU network has to change. The stronger estimates below require the ability to vary the distribution of errors subject to a **single total** budget. Exposure to one fixed kind of noisy reply is a much weaker pressure.

## Result 107 · A recovered judgment with a price on its errors

Use the uniform problem of [Result 104](reply.md) with $`N=2KL`$ and $`0<\eta=\epsilon/m<1/2`$. Take any earlier code $`f`$ with at most $`K`$ changes and net magnitudes $`m`$ at every grade. The reader has effect $`q_i`$ on the choice on edge $`i`$, with $`q_0=q_N=0`$ by convention. Assume the guarantee in (104b) is at least $`K(1-2\eta)-\delta`$. This is a **joint** comparison with the best code and reader. The measured shortfall on the original dollar bet is $`\delta/(2(N-1))`$ or less.

Write $`\sigma_j=2f_j-1`$ and $`d_j=q_j-q_{j+1}`$. Then
```math
 E=\frac1N\sum_{j=0}^{N-1}|L d_j-\sigma_j|
 \ \le\ \frac{\delta}{K}\left(\frac1\eta+\frac{1}{1-2\eta}\right).
 \tag{107}
```

Thus using the sign of $`d_j`$ disagrees with the optimal original decision on at most fraction $`E`$ of uniform grades. If the original sign is needed for a new unit bet, this is also a regret bound. The four conditional probabilities needed per interior grade specify the inspector's *own* responses. Estimating them from repeated samples has a cost. For instance with independent resets, $`s`$ trials per probability and Hoeffding's inequality, all four estimates at one grade are within $`1/(16L)`$ except with probability at most $`8\exp(-s/(128L^2))`$. The fraction of grades where $`|L d_j-\sigma_j|\ge1/2`$ is at most $`2E`$. This gives a separate guarantee on sampled reuse.

### Proof and the price of moving the standards

At the feasible reply $`p^*=\eta+(1-2\eta)f`$ the gain is $`(1-2\eta)D(q,f)`$, so $`K-D(q,f)\le\delta/(1-2\eta)`$. Let $`\alpha=d^\top\sigma/N=2D(q,f)/N`$, using $`\sum d_j=0`$. Put $`z_j=\mathrm{sign}(d_j-\alpha\sigma_j)`$. Then

```math
 w=z-\sigma(\sigma^\top z)/N,\quad
 \sigma^\top w=0,\quad \|w\|_\infty\le2.
```

Both $`p^*\pm(\eta/2)w`$ are feasible. The unfavorable perturbation costs at most $`\delta`$, so $`\sum|d_j-\alpha\sigma_j|\le2\delta/\eta`$. Replacing $`\alpha`$ by $`1/L`$ costs at most $`2\delta/(1-2\eta)`$ more in this sum. This proves (107).

If $`S`$ is the number of actual switches, $`K-S\le\delta/(1-2\eta)`$. For $`S>0`$, list the constant block lengths $`n_b`$. Set their target lengths $`t_b`$ to $`L`$ for the two end blocks and $`2L`$ otherwise. Then

```math
 \frac{1}{N}\sum_b |n_b-t_b|
 \le E+\frac{\delta}{K(1-2\eta)}.
 \tag{107b}
```

Indeed sum $`d`$ over each block. The result telescopes to the difference of the responses at its ends. At a true change the total deficit from the desired extreme, summed over changes, is $`S-D(q,f)`$. Each such response is an endpoint twice. Combining this with the within-block sum of the gradient errors proves (107b). This constrains local sizes and missed changes. Small systematic shifts could still move a distant boundary.

**What was learned?** This reading uses the direction of the response to identify a particular earlier comparison. The sign could be represented in many ways. An unlabelled reversal of what counts as a yes reverses the recovered convention too. The audit gives a guarantee over feasible uses of the same reply, not a truth definition for an arbitrary scalar.

## Result 108 · A neural region prediction including depth

Use the optimal earlier code starting at zero. Suppose a policy implements $`q`$ on input $`i/N`$, with zero endpoint values also imposed. These endpoints are convenient padding, so if they were not provided use only interior neighborhoods below. A single policy can decide whether to **follow** the prior bit (choose high on yes and low on no) or oppose it. Choosing to follow with probability $`(1+q_i)/2`$ implements exactly this effect. We can also take the difference of two probability outputs with the input bit clamped. Include any clipping in the function studied here.

**Where a change must occur.** For $`1\le r\le L`$, consider the open intervals of radius $`r/N`$ around the original standards at $`i/N`$, $`i=L,3L,\ldots,(2K-1)L`$. If the realized response is affine throughout one such interval and continuous on its closure, the discrete differences $`d`$ are identical over those $`2r`$ steps. The desired signs spend $`r`$ steps on each side. At least $`2r`$ is lost in the sum defining $`NE`$. The intervals have disjoint interiors. Thus at least fraction

```math
 \left(1-\frac{LE}{r}\right)_+
 \tag{108}
```

of them must contain a change of slope for a continuous piecewise affine policy. Without endpoint constraints use $`r<L`$. For instance, with $`L`$ even, $`\eta=.2`$ and $`\delta=.005K`$, more than 93% of the half-radius neighborhoods must contain a bend. A functional bend requires a change of some activation pattern in a plain affine and ReLU network. Additional regions may cancel in the output. For two separately clamped outputs a change in either slice suffices. A free nonlinear preprocessing of the problem coordinate could do this work before the network.

**Tight shallow geometry.** For exact optimality, $`L\ge3`$, and a scalar response with at most $`K`$ internal bends in the unit interval, each bend is at the standard itself. On each three-point neighborhood of a switch the middle value is an extreme $`\pm1`$, with both neighbors strictly inside the range. There must be a bend in that open neighborhood. There is just one, and it must be at the middle point. Otherwise the response, which is bounded throughout by 1 in absolute value, is constant on one side up to the corresponding neighbor, a contradiction. Between the switches and out to the ends the values now pin the affine pieces. This argument assumes a bounded interpolant. In a one-layer network with a possible affine skip and just $`K`$ effective ReLUs, each such unit therefore has a distinct named threshold. Its change in output slope has magnitude $`4K`$. Orientation and rescaling remain free. In a broader network (108) is a statement about the response, with no unique assignment of neurons implied.

**A depth tradeoff.** Along one scalar input a ReLU layer of width $`w`$ splits each incoming affine segment into at most $`w+1`$ segments, by counting roots. Thus for exact use with $`L\ge3`$ and a single output computed directly as an affine transform of a follow probability, $`\prod_\ell (w_\ell+1)\ge K+1`$. For a pair of slices the union has at most twice the per-slice bend count. The approximate version uses (108) instead of $`K`$ bends. Depth becomes necessary at bounded width as $`K`$ grows.

The exact policy can indeed be compact. If $`K=2^d`$, let $`T(z)=1-|2z-1|`$ on $`[0,1]`$. With $`T^0`$ the identity, use

```math
 q^*(z)=1-2T^d\!\left(\left|z-\frac{1}{2K}\right|\right),
 \qquad
 f_j=\mathbf1\!\left\{T^d\!\left(\frac{j+1/2}{N}\right)>1/2\right\}.
 \tag{108b}
```

The second formula uses that grades are represented by the midpoints between successive pair coordinates. It gives the centered alternating code. Each application of $`T`$ doubles the number of monotone pieces, reversing the descending ones. Its iterates take alternating values zero and one at successive multiples of $`1/K`$. This verifies the first formula by the half-step shift and reflection. Use two ReLUs for the initial absolute value. Then $`T(u)=2u_+-4(u-1/2)_+`$ costs two units per composition. The [triangle construction is established](../notebook/P6-C002/reading.md). What makes it relevant is that a choice about trusting another judgment has forced this shape. Computing the folded function directly is a serious rival to evaluating every notice contract.

## Result 109 · How much earlier judgment remains hidden?

The same computation on all grades need not reveal everything about the earlier departments. Consider a four-standard tree with equally likely departments. The left pair has the two outer standards, the right the two inner. At the first level charge $`1/4`$ and at the second $`1/16`$. Use equal probabilities inside the left pair. In the right pair use $`p`$ and $`1-p`$, for any $`1/4\le p\le1/2`$.

The left net is $`1/4`$ on the outer interval and $`-1/4`$ elsewhere. The right net is $`p-1/4`$ on the inner interval and $`-1/4`$ elsewhere. Thus the root gross is $`1/8`$ on the two desired strips and zero everywhere else. Every $`p`$ gives **exactly** the optimal root prices and bits on centered standards. At $`p=1/4`$ an earlier buyer could decline everywhere by the tie rule. A slightly higher $`p`$ gives a strict but arbitrarily small incentive to pay. The inner department only has to veto the outer purchase in part of its domain.

**Repair by reassigning work.** Keep the probabilities attached to the departments. Pair the first two standards in the left one and the last two in the right one. Now on the second interval the gross root value is $`(p-1/4)/2`$. To realize the same maximal margin one needs $`p=1/2`$. More generally, in a complete binary tree with common fees at each level and one distinct upward standard per leaf, **a single assignment with each subtree's leaves consecutive in the ordering** is enough to identify fair branching throughout if it attains (104) with $`m=1/K^2`$ at an interior error budget.

To prove this, the optimality conditions give both extreme root net values $`\pm m`$. Its range exhausts the gross upper bound. Hence at some grade the root gross attains that upper bound and its minimum gross is zero. Equality in the two-sided opportunity bound requires its children to take opposite extremes, with equal probability, and their common fee to be centered in the possible gross range. Both children must separately attain their maximum possible gross at some grade. Indeed each child's own first threshold changes the root answer from no to yes, since the other subtree has an even number of earlier thresholds or none. At this first change every standard in the other subtree is on the same side, so its gross is zero at every positive height by induction. The child being tested must supply the positive extreme. The same argument descends inside it. More explicitly, the first threshold of **any** descendant of positive height has an even number of preceding leaves and hence turns on the root. At each split above that descendant the off-path subtree has no internal disagreement, so the on-path one must attain its gross bound. At the last two leaves the gross $`1/2`$ requires fair branching. This proves the assertion, including the one-pair case.

The distinction is between the policy required to use the reply, which is identified here, and the internal opportunities used to produce the reply, which depend on the assignment. Reorganizing the work can make a previous assessment visible on its own merits.
