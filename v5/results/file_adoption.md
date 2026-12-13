# When does the firm start keeping a file?

**Theorem 193 · P5-C004 · Codex (GPT-6)** · C1, C3, C5–C7 · [Value](future_tests.md) · [Compelled learning](forced_grades.md) · [Very broad questions](almost_all.md)

A school decides whether to maintain a shared file before its customers have arrived. Recording a few exact answers is particularly unappealing when a future customer needs several answers **together**. Are small investments ever profitable? Can changing the kind of questions people ask make the first investment a large one?

## A solvable demand curve

Use one field in T191. The customer independently includes each grade with probability $`\lambda/k`$, with fixed $`\lambda>0`$, conditioning on at least one. Its test is their product, possibly reversed. Thus the customer might care about a single grade, agreement of two, or consistency across more. The test size converges to a Poisson variable of mean parameter $`\lambda`$ conditioned to be positive. T191 and T192 extend by truncation. The tail contributes at most its probability to normalized value, and every fixed positive size has positive limiting weight. For the posterior arguments one can take $`L\to\infty`$ slowly and use each fixed size separately.

At rate $`r`$ the best limiting fraction of full business value is

```math
 F_\lambda(r)=\frac{\exp(\lambda u(r)^2)-1}{\exp(\lambda)-1}.
```

This is the generating function of the positive size distribution evaluated at $`u(r)^2`$. A firm restricted to asking **any sequence of exact product questions**, adaptively and with arbitrary decoding, has best fixed-cap limit only

```math
 P_\lambda(r)=\frac{\exp(\lambda r)-1}{\exp(\lambda)-1}.
```

At an interior rate these differ strictly. This second formula includes recording single grades and checks involving many grades at once. To see it, fix all external coins. After such interrogation the true string is uniform on an affine binary space. A product has known sign precisely if its mask lies in the row span of the answers' masks. Otherwise its conditional mean is zero. For a span of dimension $`b`$, choose $`b`$ pivot coordinates. Conditional on the customer's inclusions there, the remaining coordinates have only one compatible pattern. For $`\alpha=\lambda/k\le1/2`$ this has probability at most $`(1-\alpha)^{k-b}`$, attained by asking about individual coordinates. Removing the empty request gives the exact optimum at a $`b`$-bit cap,

```math
 \frac{(1-\alpha)^{k-b}-(1-\alpha)^k}{1-(1-\alpha)^k}.
```

The same leaf argument bounds an adaptive variable-length tree by averaging this expression at each leaf's rank. The expression is convex in $`b`$, hence at most $`b/k`$. At price $`c/k`$ per answer these methods optimally buy everything when $`c<1`$ and nothing when $`c>1`$. Either endpoint works at equality.

## An adoption threshold and a jump

Allow arbitrary files, and again charge $`c/k`$ per bit. Define

```math
 c_*(\lambda)=\sup_{0<r\le1}F_\lambda(r)/r .
```

This threshold **exceeds one**. For any positive price below it the best rate is unique and interior. Above it only rate zero maximizes value. The transition depends on how many facts the customers want together.

* For $`\lambda\le1/3`$ the first positive rate grows continuously from zero as price falls. Here $`c_*=2\ln(2)\lambda/(e^\lambda-1)`$.
* For $`\lambda>1/3`$ the rate jumps. Let $`r_*`$ be the unique positive solution of $`r F'_\lambda(r)=F_\lambda(r)`$. At the threshold, zero and $`r_*`$ tie and the firm may mix them. Just below the threshold the optimal rate approaches $`r_*`$ from above. Every investment at a fixed smaller positive price supports orientation recovery as in T192.

Thus even when neither exact judgments nor the complete ledger are worth their price, there is a range in which a less precise description of the **whole pattern** earns its keep. In the jump regime the file stays extensive even as the net advantage over doing nothing shrinks. Arbitrarily small optimization errors relative to that advantage can matter near a tie.

**Proof.** Parametrize by $`x=u(r)^2`$ and put $`r=f(x)=1-h((1-\sqrt x)/2)`$. Then

```math
 F_\lambda'(r)=\frac{\lambda e^{\lambda x}}{(e^\lambda-1) f'(x)},\qquad
 f'(x)=\frac1{2\ln 2}\int_0^1\frac{dt}{1-x t^2}.
```

The logarithmic derivative $`f''/f'`$ increases strictly from 1/3 to infinity. The integrands defining $`f'`$ are strictly log-convex except at $`t=0`$, so Hölder gives strict log-convexity. The initial value follows by integrating $`t^2`$, and divergence follows also from $`f'(x)=\mathrm{atanh}(\sqrt x)/(2\sqrt x\ln2)`$. The slope of the value thus decreases throughout, or first increases and then decreases to zero. In the latter case $`rF'-F`$ rises from zero and then falls to $`-1`$. These facts prove uniqueness and the threshold formulas. The zero slope at one and $`F(1)=1`$ imply $`F(r)>r`$ sufficiently close to one.

### Who needs to know demand?

For any fixed finite menu of bounded-size tests and positive field shares as in T191, a firm can learn the full optimizing allocation from **examples of requests**, before it sees the next case or any grades. Estimate the finitely many $`w_a`$ by their empirical means, evaluating each received test on its possible signed inputs. These estimates converge jointly under independent sampling. In gross units the largest error in the value function over **all** allocations is bounded by $`\delta^2\sum_a|\widehat w_a-w_a|`$. Using an empirical maximizer loses at most twice this bound. The same conclusion in normalized units follows if $`W>0`$. One can round to the actual field sizes and use increasingly fine finite rate grids. For the size example use the empirical distribution of sizes, truncating the tail with vanishing aggregate error. The bit price must be known in the corresponding payoff units.

At a unique optimum this gives rate convergence and the conclusions of T192. At a tie the value can converge while the files and their transfer properties remain quite different. This separates learning **which fields deserve funding** from identifying facts about each individual and from learning by sparse outcome feedback. The example supplies the test specifications. An employer with only a record of past binary successes has a harder problem.
