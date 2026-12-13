# Adjusting the amount of numerical precision each judgment carries

**Completion of [Theorem 175](stake_noise.md)** · [Cut calibration and notation](noise_cut.md) · P5-C003 · Codex (GPT-6)

It remains to estimate a number when $`r>4/5`$. Set $`A=h\min(n,1/\gamma)`$, of order $`B_n`$ in the theorem, and take $`m`$ equally spaced cell centers in the known input interval. Fully strengthened chains already give error $`O(A+1/m)`$ by counting the positive answers, including arbitrary errors on cuts within the allowed margin. This suffices when $`nh`$ exceeds a small absolute constant or $`1/m=O(A)`$. A single balanced chain gives $`O(nh)`$, enough for bounded $`m`$.

In the remaining regime we need **overlapping numerical responses**. The following details justify that they can be produced while respecting the share cap. Write $`D_j=D_j^{(0)}`$. Fix a large absolute constant $`K`$ and assume $`m>K`$. In each chain use the initially strengthened sequence until the first $`k`$ such that $`D_k\le K/m`$, stopping in any case at $`n-1`$. Use the [balanced tail and terminal correction](noise_cut.md). The test of $`D_k`$ involves only the first $`k-1`$ shares, unchanged at the junction.

### Two bounds on the resulting schedules

There exist absolute constants $`b_1,b_2>0`$ such that

```math
 D_n\ge b_1 K/m,\qquad
 \sum_{j=0}^{n-1}D_j\le b_2\big(\min(n,1/\gamma)+Kn/m\big).
```

At a crossing $`D_k\ge K/(2m)`$ by the ratio bound. If there was no crossing it is larger still. For the rest the first ratio is at least $`1/2`$ and at most $`1/r`$. Subsequent ratios in the balanced tail correspond to the recurrence with roots one and $`d_0\le1/4`$. Starting at 1 and any first ratio $`v\in[1/2,5/4]`$ the normalized sequence is

```math
 1+(v-1)(1+d_0+\cdots+d_0^{j-1})
```

at step $`j\ge1`$. It stays between $`1/3`$ and $`4/3`$. Reducing the share at termination can only raise the last term and multiplies the previous one by at most $`5/4`$. Hence all tail determinants are comparable to $`D_k`$. The first bound follows. For the second use the strengthened sum bound before the junction and the tail estimate thereafter. When no crossing occurred there is just one remaining position.

### Reading the useful interval without being told which one it is

Take a small absolute $`b>0`$, for instance .002. All suffix determinants are at most three. Thus the same backward induction as for the sign works with $`y_{n-1}\le b`$ for upper bounds and $`y_{n-1}\ge-b`$ for lower bounds, provided $`nh`$ is sufficiently small. Indeed the induction at any index uses at most $`3b+O(nh)`$, small compared with the minimum target. At the input we have the sharper implications

```math
 \begin{aligned}
 y_{n-1}\le b &\ \Longrightarrow\ t-c\le D_n y_{n-1}+E,\\
 y_{n-1}\ge-b &\ \Longrightarrow\ t-c\ge D_n y_{n-1}-E,
 \end{aligned}
 \qquad E=C_1(A+Knh/m).
```

Choose $`K`$ large enough that $`b b_1K\ge 2`$. We may assume $`E<1/(2m)`$. Otherwise, taking the bound on $`nh`$ sufficiently small after fixing $`K`$, we have $`1/m=O(A)`$ and use the fully strengthened sign design from the beginning.

The nearest center is within $`1/(4m)`$ of the true input. At that center a reading above $`b`$ or below $`-b`$ would contradict the corresponding one-sided bound. Find **any** chain with $`|y_{n-1}|\le b`$, and report $`c+D_n y_{n-1}`$. Both inequalities hold there, so the error is at most $`E`$. This proves the desired order. The [lower construction](noise_response.md) applies to all fixed shares, including designs that choose entirely different strengths and positions in every service.

The constants in this existence argument are conservative. In particular, the chosen numerical width $`b`$ is only a proof device. No small market performance forecast follows from these order bounds.
