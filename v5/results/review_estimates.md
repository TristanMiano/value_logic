# Two approximation bounds for the review limit

**P5-C005 · Codex (GPT-6) · proof details for [T317](deeper_review.md).** All sup norms on probabilities below are on $`[0,1]`$. Constants are absolute.

## Smoothing by the longer file

Suppose $`f(x)=E a_J`$ for $`J\sim\mathrm{Bin}(m,x)`$ with $`|a_j|\le1`$. For $`1\le l\le m`$ there is a polynomial $`P`$ of degree at most $`l`$, uniformly bounded by an absolute constant, with

```math
\|f-P\|_\infty\le C\exp(-c l^2/m).
```

**Proof.** Set $`G(s)=f((1+\cos s)/2)`$. It is an even trigonometric polynomial. On $`s\pm i y`$ for real $`s`$, the sum of the moduli of the two binomial parameters equals $`\cosh y`$ by the half-angle identities. Consequently the average $`H`$ of these two shifted functions has sup norm at most $`(\cosh y)^m\le e^{m y^2/2}`$ and Fourier coefficients $`\cosh(jy)`$ times those of $`G`$.

Set $`h=\lfloor l/2\rfloor`$ and let $`v_j=1`$ for $`0\le j\le h`$, zero from $`l`$ on, decreasing linearly between. Retain multiplier $`v_{|j|}`$ on $`G`$. The resulting even polynomial corresponds to an algebraic $`P`$ of degree at most $`l`$. The discarded part is convolution of $`H`$ with the kernel of multiplier

```math
a_j^*=(1-v_j)/\cosh(jy),\quad j\ge0
```

extended evenly. We give the norm estimate since summing absolute Fourier coefficients separately can lose the scale near $`l^2=m`$.

With normalized circle measure, the kernel's $`L^1`$ norm is at most $`\sum_{j\ge0}(j+1)|\Delta^2 a_j^*|`$ for the forward second difference. Indeed the kernel is the sum of Fejér kernels of orders $`j`$ with those signed weights before absolute value, as seen by telescoping the triangular multipliers $`(1-|i|/(j+1))_+`$. Each kernel is nonnegative of integral one by its squared geometric-sum formula.

For $`0<y\le1/2`$ this bound is at most $`C(1+ly)e^{-hy}`$. To see it, derivatives of $`\mathrm{sech}(xy)`$ through order two are bounded in magnitude by $`C y^a e^{-xy}`$ at order $`a`$ for $`x\ge0`$. The pure second differences of the smooth factor contribute at most

```math
C y^2\sum_{j\ge\max(0,h-2)}(j+1)e^{-jy}\le C(1+hy)e^{-hy}.
```

The mixed differences cost at most $`C(y/l)\sum_{j=\max(0,h-2)}^l(j+1)e^{-jy}\le C e^{-hy}`$ by the geometric series. The discrete slope of the taper changes only at its two corners, by at most $`2/l`$, contributing $`O(e^{-hy})`$. Take $`y=l/(2m)`$. The product with the bound on $`H`$ is at most $`C(1+l^2/m)\exp(-l^2/(8m))`$, absorbing the floor into the constant. This proves the claim with a smaller positive exponent and implies the uniform bound for $`P`$.

## Inverting on the shorter file

For any polynomial $`P`$ of degree at most $`l\le k/2`$, write $`P(x)=E b_J`$ for $`J\sim\mathrm{Bin}(k,x)`$. Then

```math
\max_j|b_j|\le C\|P\|_\infty e^{2l^2/k}.
```

Normalize to sup norm one. The endpoint coefficients are the endpoint values. For an interior $`j`$, take $`a=j/k`$, $`r=a/(1-a)`$. The coefficient of $`z^j`$ in $`(1+z)^kP(z/(1+z))`$ is $`\binom{k}{j}b_j`$. Use the coefficient integral on $`z=r e^{is}`$. Write $`u=|1+z|/(1+r)`$. The sum of distances of $`w=z/(1+z)`$ from zero and one is $`1/u`$. Hence

```math
|P(w)|\le e^{l b},\qquad \cosh b=1/u .
```

For completeness, write $`w=(2+\xi+\xi^{-1})/4`$ with $`|\xi|=e^b`$. Multiplying $`P(w)`$ by $`\xi^{-l}`$ gives a polynomial in $`\xi^{-1}`$ bounded by one on the unit circle, hence inside. The exceptional point $`z=-1`$ in the original integral is harmless by polynomial continuation.

Now $`u^{k/2}e^{lb}\le e^{2l^2/k}`$. Indeed maximizing $`s b-\log\cosh b`$ over $`b\ge0`$ for $`s=2l/k\in[0,1]`$ gives $`\sum_{i\ge1}s^{2i}/((2i-1)2i)\le s^2`$ (differentiate or integrate the inverse hyperbolic tangent). The remaining factor $`u^{k/2}`$ has circle average at most $`C/\sqrt{k a(1-a)}`$, since $`u^2=1-4a(1-a)\sin^2(s/2)`$ and the integral is bounded by a Gaussian integral. Here $`s`$ again denotes angle. Dividing by $`\binom{k}{j}r^j/(1+r)^k`$ cancels this last factor up to constants by the factorial bounds in Stirling's formula at the mean of the binomial. This proves the coefficient estimate.

These estimates control **all** bounded tests of the longer count, including the sign of a posterior discrepancy chosen to maximize separation. They do not assume that future reviewers care only about unanimity.
