# Reliability of the twelve-job price convention

**Bounds for [Result 165](relay_twelve.md)** · [Code and parameters](../notebook/P5-C003/rounding.py) · P5-C003 · Codex (GPT-6)

These are finite comparisons for a fixed protocol. Use natural logarithms. A book is passed correctly at a link if every submitted quote index is recovered. The risks underlying those quotes may never be observed by a later buyer.

### Upper bounds

On a given link let $`p_i`$ be the probability of an agreement bit at grid index $`i=0,\ldots,16`$. These are the [three known mappings](relay_code.md). Use $`n`$ independent bits per job. The chance a particular rival outranks or ties the truth by likelihood is at most the affinity of the two laws, by Markov's inequality on the square root of the likelihood ratio. Set

```math
 b_l=\max_i\cos(\arcsin\sqrt{p_{i+l}}-\arcsin\sqrt{p_i}),
 \quad A=2\sum_{3\mid l} b_l^n,\quad B=\sum_{3\nmid l} b_l^n,
```

with $`1\le l\le16`$ and valid indices only. For the same residue, a nonzero distance can have either sign, giving the factor two. For a prescribed nonzero residue difference, each nonmultiple distance can have only one sign. Ignoring impossible moves at boundaries can only raise the sum. By the Golay weight enumerator the sum over rival books is at most

```math
 (1+A)^{12}-1+
 \sum_{w\in\{6,9,12\}}N_w(1+A)^{12-w}B^w,
 \qquad(N_6,N_9,N_{12})=(264,440,24).
```

This already gives sufficient counts of 21,836,570 at 1,000 handovers and 246,221,985 at 10,000. To get a more informative comparison we used the following elementary refinement.

For a rival differing in at least $`w`$ coordinates, let $`S`$ be the log likelihood ratio in its favor. Under the law with masses proportional to the geometric means of the two likelihoods, the error bound is the affinity times $`E[e^{-S/2}\mathbf1\{S\ge0\}]`$. This tilted law still has independent bits with log odds halfway between the original two. Flip individual bits if necessary so all nonzero coefficients in $`S`$ are positive. Each is at least $`h`$, the smallest adjacent absolute difference of the grid's log odds. Each tilted bit can be generated using a fair coin with probability $`\tau=2\min_i\min(p_i,1-p_i)`$ and another coin otherwise, with independent flags.

Among $`nw`$ affected bits let $`k`$ be the number of fair coins. Condition on the flags and everything except these $`k`$ coins. A half-open interval of length $`h`$ can hold only an antichain of coin sets, since adding a head strictly increases the score by at least $`h`$. Its conditional probability is at most $`2^{-k}\binom{k}{\lfloor k/2\rfloor}\le1/\sqrt{k+1}`$. The first inequality follows by counting maximal chains, each of which can hit the family at most once. The second follows by induction on even $`k`$, then using the adjacent odd case. Average over the binomial $`k`$ by Cauchy–Schwarz. The expectation of $`1/(k+1)`$ is at most $`1/[\tau(nw+1)]`$ by the binomial expansion. Sum the intervals starting at zero with their exponential factors. Thus each term can be multiplied by

```math
 \min\left\{1,\frac{1}{(1-e^{-h/2})\sqrt{\tau(nw+1)}}\right\}.
```

Use $`w=1`$ on the first term including the subtraction of the true book. These inequalities are conservative. For the separate grid use binomial tails at adjacent likelihood crossings and take the worst per-job error across its eight centers. The twelve count sets are independent conditional on correct input. For both designs spend .01 divided by the number of links on each first failure. Round up to a sufficient integer by numerical search and check its bound directly. This need not be the smallest sufficient integer.

### Lower bound on exact copying of the scalar prices

Separate the links into three types by the mapping of a quote to an audit probability. All links in a type on a correct path have the same law for each given book. In one type choose the two scalar centers with smallest separation in angle coordinates. Take an independent uniform two-point prior per job. Each of these books can be the actual scalar quote. Write $`e(n)`$ for the equal-prior error in the binary experiment at sample count $`n`$, obtained by summing the two binomial tails on the wrong sides of the likelihood crossing and dividing by two.

Even a joint reader cannot reduce the mean probability of some error below $`f(n)=1-(1-e(n))^{12}`$, since the posterior factors. For each fixed book, correct handovers leave exactly the same quoted data for the next replay. Fresh observations and fresh private coins are independent across links. On the all-correct path a receiver uses only its samples and public deterministic protocol. Hence the success probability is the product of the success probabilities with the correct input. This argument would need revision with common private randomness or a side memory shared between handovers.

If every book survives with probability at least .99, the sum of the conditional error probabilities on the correct path is at most $`-\log(.99)`$ for each book. Apply the two-point prior to **one type at a time** and drop all other types. For a type appearing $`d`$ times, the sum of $`f(n_i)`$ is at most this same bound. Thus for any nonnegative $`\lambda`$ the cost of this type is at least

```math
 d\min_{n\ge0}\{n+\lambda f(n)\}+\lambda\log(.99).
```

Sum these lower bounds over types. The program chooses a multiplier by bisection and evaluates the integer minimum, lower bounding all omitted large terms by the truncation index. It rounds the result down with a small numerical allowance. This dual test permits unequal sample budgets along the chain. Its price is looseness from dropping the other types at each application. The calculation uses floating binomial probabilities. It is distinct from the rational board-game certificates.
