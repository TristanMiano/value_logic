# A uniform estimate over arbitrary lotteries

**Proof of [Theorem 155](fee_choice.md), part 4** · [Application](fee_scarcity.md) · P5-C003 · Codex (GPT-6)

Here are the details behind the hard case with one award and arbitrary fees. They address a possible loophole. A dispatcher could sell a lottery with many distinct awards, so bounding the power of each binary question separately need not suffice.

Use the notation of [part 3](fee_scarcity.md), with scales positive dyadic numbers from the specified finite list. Regard $`G_s(g)`$ and $`D_s(g)`$ as linear functions of the news kernel $`g`$ at varying center $`U`$. Integrals below use the uniform measure of $`U`$, whose density is bounded by two. A zero denominator always has zero numerator.

## A single tent

Every score law is a mixture of two-point laws with the **same mean** $`c`$, plus possibly a point mass there. Indeed let $`P_-,P_+`$ be its restrictions strictly below and above the mean. The integrals of $`c-x`$ on the first and $`y-c`$ on the second agree, say at $`m`$. If $`m>0`$, mix the mean-$`c`$ laws on $`x,y`$ with measure $`(y-x)P_-(dx)P_+(dy)/m`$. Integrating the respective endpoint probabilities gives exactly the two required restrictions. Their news kernels mix linearly.

For a binary law the kernel is a tent with ends $`x,y`$ and peak at $`c`$. Let its two side lengths be $`R\le L`$ in either order. Its height is $`RL/(R+L)`$, between $`R/2`$ and $`R`$. Denote this tent by $`g_R`$, suppressing the other parameters. Uniformly over lengths and positions,

```math
 \int |D_s(g_R)|\le C\min\{s,R\},\qquad
 \int\frac{|D_s(g_R)|^2}{G_s(g_R)}
 \le C\min\{(s/R)^{1/2},R/s\}.
```

For the first inequality the difference vanishes except within $`s`$ of the three knots and is bounded by two. Alternatively the integral of each shift difference is at most $`s`$ times total variation, at most $`2sR`$ before dividing by $`s`$. This proves both bounds in the minimum. Since $`|D_s|\le2G_s/s`$, it also gives the second inequality for $`s\ge R/16`$ by enlarging the constant.

For $`s<R/16`$ the knot neighborhoods are disjoint. Near the peak $`G_s\ge g_R(U)\ge R/2-s`$, giving a contribution at most $`Cs/R`$. Near an endpoint with side length $`W=R`$ or $`L`$, the normalized second difference is at most $`C R/W`$, the magnitude of the slope jump up to a constant. The collection of displaced switches includes an inward shift $`v\in[W/4,W/2]`$, a dyadic multiple of $`s`$. It lands at height at least $`c_1 R`$ for an absolute $`c_1>0`$. Thus $`G_s\ge c_1 R(s/W)^{1/2}`$. Integrating on length at most $`2s`$ gives at most $`C(s/R)^{1/2}(R/W)^{3/2}`$. This proves the estimates.

## Summing without paying for the number of scales

Use $`\int`$ below for the center average. For any submixture $`g'`$ of the original kernels with component weights $`dP`$, Cauchy–Schwarz gives

```math
 \frac{|D_s(g')|^2}{G_s(g)}
 \le \int_{\rm components}
 \frac{|D_s(g_R)|^2}{G_s(g_R)}\,dP.
```

Consequently $`\sum_s\int |D_s(g)|^2/G_s(g)\le C`$ by the geometric tails on either side of $`R`$. This proves the diagonal estimate. To control the cross terms take $`t=rs`$ for dyadic $`r\ge2`$. At each fine scale split the mixture for $`D_s`$ in two.

* For components with $`R<r^2 s`$, use $`|D_{rs}(g)|/\max(G_s(g),G_{rs}(g))\le 2/(rs)`$. For a fixed component, after integration the sum over the permitted fine scales is at most
  $`C\sum_{s>R/r^2}\min(1,R/s)/r\le C'(1+\log r)/r`$.
  Integrate this bound over component weights.
* For the remaining mixture $`g'_s`$ on $`R\ge r^2s`$, the sum of the integrated squares $`|D_s(g'_s)|^2/G_s(g)`$ is at most $`C/r`$. Indeed the first geometric tail now stops at $`s\le R/r^2`$. The corresponding sum for $`D_{rs}(g)`$ is bounded by the full diagonal estimate. Bound the maximum in the denominator below by the geometric mean and apply Cauchy–Schwarz over scales and centers together. This part costs at most $`C/\sqrt r`$.

Both bounds are summable over dyadic ratios. Include the reverse order of scales. We obtain

```math
 E_U\sum_{s,t}
 \frac{|D_s(g) D_t(g)|}{\max(G_s(g),G_t(g))}\le C
```

with no dependence on the number, locations or asymmetry of the lottery's possible scores. This completes the estimate.
