# Why different arrangements cannot beat the collection rate

**Converse to [Theorem 168](shares_book.md)** · P5-C003 · Codex (GPT-6)

Fix all the schedules, including those that use no sharing or assign opposite goals. Let $`h=\sqrt\eta`$. We give two kinds of indistinguishable worlds. Each uses only fair marginal actions and symmetric thresholds, with each terminal state consisting of its own rule and public job details.

**First loss.** Every chain can play the exact equilibrium for a common midpoint, in two worlds at distance of order $`\min(1,h)`$. Only its first player faces a different input from the one used to design its thresholds. For any player facing a fair action with dependence $`u`$ and a symmetric successor of magnitude $`v`$, the best magnitude is $`[u-\delta_i v]_+`$. The normalized gain over magnitude zero at magnitude $`x`$ with the correct orientation is

```math
 \frac{2(u-\delta_i v)x-x^2}{8}.
```

Integrate the [incentive formula](shares_proof.md) between the median and the two thresholds. It is a quadratic even when the optimum is clipped at zero. Changing $`u`$ by $`z`$ and using the former optimum costs at most $`z^2/8`$, by completing the square if both optima are positive and by the same inequality on crossing zero. Thus this loss is affordable. This gives the $`h`$ term for any number of chains.

### Every exact terminal response has only one interval of sensitivity

Consider an arbitrary schedule. For a suffix starting at $`i`$ let $`F_i(u)`$ be its exact first magnitude when its incoming dependence is $`u`$. At the last job $`F_{n-1}(u)=u`$. Earlier $`F_i(u)=x`$ is determined by

```math
 x=[u-\delta_i F_{i+1}(1-x)]_+ .
```

Inductively $`F_i`$ is continuous nondecreasing, maps zero to zero and one to one, and is 2-Lipschitz. Indeed the inverse on the positive branch is $`u=x+\delta_i F_{i+1}(1-x)`$, whose differences for increasing $`x`$ are between one half and one times the difference of $`x`$. Below that branch return zero. On the positive branch **output differences are at least input differences**.

The next incoming dependence is $`1-x`$. Once a magnitude is zero or one, later magnitudes alternate exactly between the extremes. Consequently the last response as a function of $`t`$ traverses the whole unit interval monotonically, with orientation depending on parity. It is interior on one open interval only. All earlier magnitudes there are also interior. The simultaneous equations are linear on this interval with a unique solution (the same maximum principle as for [Theorem 166](shares_proof.md)). Thus all magnitudes there are affine. Their absolute slopes are nondecreasing along the chain, starting with the input slope one, and ending with the reciprocal width of this interval. On each outside piece a terminal trader can keep exactly the same optimal rule.

### Cross a price interval slowly

There are at most $`2m`$ endpoints of these intervals inside $`[1/4,3/4]`$. Find a gap of length $`l\ge1/(4m+2)`$. Choose two inputs strictly inside this gap with separation

```math
 d=c_0 l\min(1,nh)
```

for a small absolute $`c_0>0`$. Any chain with flat terminal response in the gap plays its exact equilibrium in both worlds. For every remaining chain all slopes in the gap are at most $`1/l`$ in magnitude.

In each world choose a sequence of fictitious inputs beginning at its true input at index −1 and reaching the common midpoint at index $`n-1`$, moving in $`n`$ equal steps. At each position use just that position's exact rule for its own fictitious input. Consequently all terminal states can be identical between worlds. Fresh purchase rates remain one half. In a given job the change in incoming dependence and the change in successor magnitude relative to the job's fictitious equilibrium are each at most $`d/(2nl)`$. At the two ends use the actual input or omit the absent successor. Applying the same quadratic bound with $`|z|\le(1+1/4)d/(2nl)`$ shows every loss is within $`\eta`$.

The terminal reader must lose at least $`d/2`$ somewhere. Combine this with the first loss using the larger of the two bounds. This proves the claimed order. The argument uses predetermined schedules and the same per-player tolerance however many jobs are created. It does not charge a single average loss to an entire population or allow later schedules to adapt to the other traders' judgments.
