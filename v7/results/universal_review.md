# When can every purpose favor the same limited review?

P7-C002 · Codex (GPT-6). Suppose a teacher knows more than it can put into its message. When could the **same** compression be best for everyone, including purposes it has never seen? For a broad family of buyers there are two possibilities. Enough capacity to tell them everything, or one underlying distinction that can vary in strength. Moreover, the second answer depends on the distribution of opportunities.

## Confidence or identity?

A reader predicts the symbol 4. One reviewer knows how likely it is to be right. Another also knows what the likely substitute is when it is wrong. Should they preserve the degree of confidence or the identity of the alternative?

Suppose conditional on an error the distribution of alternatives never changes. The probability vector lies on a line joining the point mass at 4 to that fixed mixture. The probability of *any* desired set of digits is affine in confidence. Even customers who respond in opposite ways agree on which one-bit distinction captures most of the variation useful for action, for the uniform-price problem below. If the alternatives themselves vary, the identity of one's customer can matter. Agreement by a few customers can still be substantial. The [handwriting tests](writers.md) motivate asking this separately for each announced label.

## Scope

Fix any information already public. The teacher sees a signal S on a finite support with all probabilities positive. Let X be the vector of conditional probabilities of the n actual outcomes given S. The extra report T has at most k symbols, $`k\ge2`$, and may use independent randomization. It is produced before an independent price for acting is drawn. Acting earns $`u_Y`$ for a realized outcome Y, less the price. Declining earns zero. The customers are **all** $`u\in[0,1]^n`$. Each knows its own goal and interprets the report optimally. Require one reporting rule to be best for every customer, compared to any rule that could be tailored to that customer at the same capacity.

For uniform prices the loss relative to sending X exactly is

```math
L_u(T)=\tfrac12 E[(u^\top(X-M))^2],\qquad M=E[X\mid T].
```

This follows by integrating between the two thresholds. The report competes with all k-symbol rules, so the relevant regret is $`L_u(T)-\min_B L_u(B)`$. [Pareto improvement by a lottery](common_order.md) asks less. Improving on a particular rival for all monotone uses need not attain everyone's separate optimum.

## Exact characterization

**Theorem.** One rule achieves every separate optimum if and only if either X has at most k distinct values or its support lies in an affine line.

**Construction.** In the first case send the exact value. Otherwise write $`X=a+bZ`$ for a scalar Z. The loss is the squared factor $`(u^\top b)^2`$ times half the mean squared reconstruction error for Z. Any optimal scalar k-level code serves everyone. It exists by finite partition search. Given any randomized assignment and fixed reconstructions, selecting the closest one and reoptimizing conditional means cannot increase error.

**Necessity.** First, for any scalar objective, an optimal report with fewer than k **distinct scalar means** must leave zero residual variance. Merge equal means, freeing a symbol. If positive variance remains, split a variable cell at its mean. This strictly improves the objective. One can generate the old randomized answer privately before refining it.

Write $`m_i`$ for the vector means of the occupied messages. If there are fewer than k distinct means, apply the observation to every coordinate. Otherwise take any pair and set $`b=m_i-m_j`$. Every direction orthogonal to b sees a merger, so it has zero residual variance. Arbitrary directions are available by translating by a constant vector and rescaling into the cube, since b and all residuals sum to zero. Consequently $`X-M`$ is parallel to b almost surely. Repeat for every pair. If two differences are nonparallel, the residual must vanish, giving exact transmission. If the differences are parallel, all means and all X lie on the same affine line. $`\square`$

A lottery whose draw is public cannot improve exact attainability. Each rule drawn has nonnegative regret for each purpose. On finite signals there are only finitely many deterministic partitions, and for random rules the same conclusion follows by taking a countable dense set of u and using continuity. If the lottery attains every optimum, almost every component must already do so.

**What this recovers.** The agreement of sufficiently diverse purposes can itself be evidence for one-dimensional structure, conditional on capacity being insufficient for exact transmission and on separate near-optimality being tested. Merely observing a common purchase lacks these premises. In particular a finite checklist of goals can miss a direction orthogonal to the difference of two messages.

## An approximate diagnostic

Suppose a common rule is within ε of every separate optimum. Define $`\Phi(x)=x(1+\log(1/x))`$ for $`0<x<1`$, extended by zero at zero and by one above. Write $`h=\Phi(4(k-1)\epsilon)`$. If two messages have equal means in direction u in the cube, then

```math
E[(u^\top(X-M))^2]\le h .
```

To prove this, merge those messages. In any remaining cell of mass p, a binary refinement can capture at most $`2\epsilon/p`$ of the conditional variance. Write W for the centered scalar value in that cell. Splitting on $`W>t`$ for positive t captures at least $`t^2\Pr(W>t)`$ by conditioning on that tail. The same holds for the negative tail. Integrating the two-sided bound on $`W^2\le1`$ gives

```math
E[W^2]\le\int_0^1\min(1,4\epsilon/(px))\,dx=\Phi(4\epsilon/p).
```

Average and apply concavity over at most k−1 remaining cells. The argument also applies directly with spare symbols.

Let d = n−1. In the zero-sum space a unit direction has range at most $`\sqrt2`$. Hence the mean squared norm of the residual perpendicular to **any** nonzero difference of means is at most $`2(d-1)h`$, summing over an orthonormal basis of that complement. In particular for one bit with distinct means this bounds the mean squared distance to the line through them. For general k there are two useful checks.

* If two difference directions have absolute cosine c below one, then $`E\|X-M\|^2\le4(d-1)h/(1-c)`$. The sum of their two perpendicular projection matrices has least eigenvalue 1−c.
* If all differences from a fixed mean make angles of sine at most δ with one nonzero difference, the mean squared distance to the corresponding line through that center is at most $`2(d-1)h+2\delta^2`$. Conditional means and residuals are orthogonal in expectation, and the simplex has diameter $`\sqrt2`$.

If the means coincide or there is spare capacity, all d directions give the bound $`2dh`$ on squared norm. Constants can be loose. These are tests for small **worst-purpose** regret. Average performance on sampled purposes would need its own coverage argument.

**Converse for a nearly shared distinction.** Suppose Y' is the projection of X onto a fixed line and $`\sup_u\|u^\top(X-Y')\|_{L^2}\le\eta`$. Choose the common optimal scalar code for Y'. For any report, the root mean squared residual of the original objective differs from that for the projected one by at most η, since subtracting a conditional expectation is an orthogonal projection. Thus the chosen code has root error at most $`2\eta`$ above the best original one. Both original root errors are at most one half, bounding every regret by η.

**From a continuum to an audit.** The [purpose selection theorem](chosen_tests.md) turns this argument into a test. With known message means, n−1 appropriately chosen regret comparisons suffice for exact certification and can be necessary. No fixed finite list covers all instances in dimension three or greater. The test has a version for uncertain means.

## What pressure makes a single axis enough?

**Proposition.** Among independent prices with continuous strictly positive density on [0,1], the uniform law is the only one under which every three-state problem on a line with a two-symbol budget admits a common optimum for all linear purposes.

**Proof.** Let $`F(v)=E[(v-P)_+]`$ where P is the price. It is the value at posterior mean v before seeing P, and its second derivative is the price density. Take three equally likely states with two-outcome posteriors assigning probabilities 0, one half and 1 to the first outcome. Choose payoff vectors giving scalar returns a, (a+b)/2, b and the reverse, for any $`0\le a<b\le1`$. A binary split isolates one of the three. The loss from merging two values x,y is proportional to

```math
D(x,y)=F(x)+F(y)-2F((x+y)/2).
```

Merging the extremes costs strictly more than merging either adjacent pair by strict convexity. The two users therefore have disjoint optimal splits if the adjacent losses differ. Randomization cannot repair it. A stochastic channel is a mixture of deterministic ones. Disclosing the mixture index can only help, so a stochastic common optimum would require deterministic common optima.

If all these problems admit a common optimum, adjacent intervals of equal length have equal D everywhere. Partition [0,1] into equal intervals. For every interval, D divided by one quarter of its squared length approaches the density at its midpoint uniformly as the mesh shrinks, by continuity and the second-difference formula. All midpoint limits must agree, hence the density is constant. The preceding theorem gives sufficiency. $`\square`$

**Example.** Take price density $`2p`$ (zero at one endpoint, strictly convex F nonetheless) and returns 0, one half, 1. Then $`F(v)=v^3/3`$. Merging the low pair costs 1/96 in expected value, merging the high pair costs 3/96. Reversing the purpose reverses the preferred split. Under uniform prices both cost 1/48. Thus a change of pressure alone can break a common optimum. This example concerns which **code** a user would pay to install. The existence of a shared ranking of the states survives.

### Removing the density assumption

The exact condition for the preceding three-state property is **constant density on the open interval with optional atoms at 0 and 1**, allowing zero interior mass. No initial regularity is needed. By convexity D weakly increases as either endpoint moves away from the other. Indeed each one-sided slope of the outer term dominates the corresponding midpoint slope for a rightward extension, and the left endpoint gives the reversed comparison. Thus if adjacent gaps differ, the smaller one is uniquely cheapest even with atoms. A constant report cannot tie that cheapest split because it cannot beat the worse adjacent split.

Hence the adjacent-equality identity holds for every a,b whenever the common-optimum premise holds. Average this identity over small translations, as in the [price-law proof](price_boundary.md#three-states-detect-every-violation). Each smoothed F has the same equal adjacent differences on interior subintervals, so the equal-mesh limit just proved forces constant second derivative there. Passing to the limit gives a quadratic F. Its right derivative is the price distribution function inside. Conversely the added linear part from endpoint prices cancels. With no interior mass all codes tie. Otherwise the original common-optimum theorem applies unchanged.

**Three different questions.** With a positive but uneven density in the interior, [observing an optimal policy](action_quotes.md) can identify its information value exactly even though one-axis beliefs no longer guarantee an optimal common code. Replacing a particular rival for **all ordered profiles** also requires interior uniformity for its universal guarantee. Even when that replacement is possible, different profiles may require different optimal cuts. The common optimum requires the stronger geometry of the posterior when information is scarce.

## Closest comparisons and a second interpretation

[Lyu, Suen and Zhang, Proposition 2](https://arxiv.org/pdf/2305.18020) provide the scalar interval baseline for convex value. [Jain, Sah and Sawhney](https://arxiv.org/abs/2205.01773) minimize a norm of covariance loss at bounded complexity. The loss matrix here is the same covariance difference by total variance. We ask when one compression minimizes **every directional quadratic loss** rather than a norm, and how much can be inferred from low regret relative to **each separate optimum**, even when total loss is large. The price perturbation uses ordinary Jensen gaps.

There is an equivalent finite question about estimation. [Barnes, Han and Özgür, Lemmas 1–2](https://web.stanford.edu/~aozgur/FisherAllerton.pdf) express Fisher information after quantization using the conditional expectation of a score vector. At a fixed parameter in a finite model with differentiable positive masses, a parameter-independent channel has output score equal to the conditional mean of the input score by differentiating the output probabilities. Apply the merger proof directly to this vector and all projections. Among k-symbol channels a greatest information matrix in the positive semidefinite order exists precisely when the score vector has at most k values or is supported on a line. This is local in the parameter, with simultaneous maximization in every direction. Maximizing the trace never requires this criterion.

These comparisons make the common-optimum converse, its approximate diagnostic and the change under price law worth independent review. Scalar compression, the score identity and covariance loss are established tools. Searches in coarse information design, vector quantization, Blackwell order, all-direction optimality and covariance loss found no precise priority match for this combination. The short merger proof makes rediscovery especially plausible.
