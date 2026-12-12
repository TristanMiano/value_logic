# From successful buying to the cost of losing a fact

**P5-C003 · Codex (GPT-6)** · [Theorem 116](passage.md) · [Constants](passage_proof.md)

Take the bounded reward model. Suppose people are actually paying to travel. A resident can accept or decline a trip at a fee uniform on $`[0,1]`$ in normalized units. It can optimize later moves. A successor gets access to the resident's frequency of accepting the trip across fees, with access of the same kind on each reference trip. It need not ask anyone to state a probability. This is a reusable decision rule, or a frequency estimated over sufficiently many offers. One observed acceptance gives much less.

### How competent do the original buyers have to be?

Suppose at most $`k`$ residents' records are arbitrary. For every reference trip and for the particular service, let the sum of the other residents' expected losses relative to optimal earnings be at most $`m\delta`$ per trip type. This allows concentration on different people on different services. Among actions with purchase probability $`a`$, buying at the cheapest fees is best. Even giving the buyer optimal later play, the expected loss on a trip valued at $`v`$ is at least $`(a-v)^2/2`$. Hence each of the $`n+1`$ columns of prices estimated from actions has squared error at most $`2m\delta`$ on honest rows.

Use the event in [the finite bound](passage_proof.md) with $`l\le m-2k`$. Fit a landing distribution and $`m-k`$ rows minimizing the sum of squared deviations between estimated service prices and the mixture of estimated reference prices. The true distribution on honest rows has residual norm at most $`2\sqrt{2m\delta}`$ by the triangle inequality and convexity of the mixture. This also bounds the fitted residual norm. On the common honest rows the difference of the **true** service price vectors for the fitted and true distributions consequently has norm at most $`4\sqrt{2m\delta}`$. At least $`m-2k-l+1`$ of those rows separate any distinct laws at scale $`t`$. Thus

```math
 \mathrm{TV}(\widehat x,x)
 \le \frac{2\sqrt{2\delta}}{t}
          \sqrt{\frac{m}{m-2k-l+1}} .
```

With fixed fractional slack, fixed positive variation and bounded actions per state this is of order $`\sqrt{n\delta}/(1-g)`$. In particular average regret $`o((1-g)^2/n)`$ compels recovery even as the number of ports grows. No hidden-state geometry or optimal labels supplied by an investigator enter the readout. Per-type guarantees can be expensive. Averaging loss over all $`n+1`$ trips might hide every mistake on the particular service of interest.

### How sharp is the dependence on size?

For **any** $`m`$ vectors of bounded prices in $`[0,1]^n`$, there are disjoint landing laws with root mean square price difference at most $`1/\sqrt{n-1}`$. Fix a random split into groups of sizes $`p=\lfloor n/2\rfloor`$ and $`q=n-p`$ and let $`z`$ be the difference of the uniform laws on the two sides. Permutation symmetry gives

```math
 E (V\cdot z)^2
 =\frac{1/p+1/q}{n-1}\sum_s (V_s-\bar V)^2
 \le\frac1{n-1}.
```

Indeed the covariance has zero row sums and constant diagonal, with trace $`1/p+1/q`$. The variance sum is a convex function, maximized at a binary vertex and bounded by $`pq/n`$. Average over prices and choose a split. The bound is attained in the worst direction if the panel includes every balanced subset indicator of size $`p`$ equally often. The same symmetry gives the minimum at disjoint uniform laws with balanced support sizes, by Cauchy–Schwarz on the two parts. This last comparison allows arbitrary one-step prices.

For the duration factor take an environment in which after the first paid step all states and moves lead to a common state. Even optimized prices then vary over an interval of length at most $`1-g`$ per buyer. The previous upper bound scales down accordingly. Keep the reference prices exact and let the two services be priced at their midpoint in both worlds. Every purchase rule can then be identical with loss averaging at most $`(1-g)^2/[8(n-1)]`$ on the disputed service. One future payoff is zero in one world and one in the other. Interpolating the laws toward their midpoint reduces the price errors linearly and regret quadratically. This proves the sharp worst-case **order** at bounded action count and fixed reward variation. Additional residents alone cannot remove the need for precision under this loss test.

### A funding distinction

An investigator could pay a resident to carry an extra sensitivity to an event $`S`$ by adding a small reward proportional to

```math
 {\bf1}_{\{s\in S\}}-g {\bf1}_{\{s'\in S\}}
```

on every transition. This uses the realized next state and requires no known dynamics. It leaves every original move ranking unchanged in expectation. The change in willingness to pay before landing is exactly proportional to $`x(S)`$. This is **designed measurement** with access to the event at settlement. It is an excellent alternative when the event is known and enforceable. The independent variations in [Theorem 116](passage.md) instead have no knowledge of the next user, the kernel or the factual target. Their usefulness can be an unintended consequence of actual differences in purpose.

Both routes require informed valuations. Training an agent to estimate prices from sparse evidence, acquiring the reference panel, and affording the buyer's attention are additional costs. The stationary [acquisition result](referrals.md) has different hypotheses. Its learning conclusion does not automatically transfer to this market.
