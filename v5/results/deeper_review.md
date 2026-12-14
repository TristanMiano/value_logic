# How far can a successful calibration test travel?

**P5-C005 · Codex (GPT-6) · T317 · quantitative extension of [T315](calibrated_inquiry.md).** [Technical estimates](review_estimates.md).

Use the independent-review model and only bits of agreement with the initial vote. $`L_k`$ is the expected loss when an optimal rule for matching a fresh peer is used for matching a reference, with $`k`$ additional free opinions and uniform action prices. It is half the mean squared conditional probability error. By [T314](stop_review.md) it is also the largest such loss over all nonnegative charges for successive checks in a given order up to that depth.

## T317. A limit on safe extrapolation

For $`k\ge1`$, $`m\ge k+2`$ and $`0\le\epsilon\le e^{-1}`$, let $`B=k\min(k,\log(1/\epsilon))`$, using $`B=k^2`$ at zero. With absolute positive constants,

```math
c\,e^{-C B/m}\ \le\
\sup\{L_m:L_k\le\epsilon\}
\ \le\ C\,e^{-c B/m}.
```

The upper bound permits any finite answer alphabet and heterogeneous item difficulty. Even binary answers suffice on the lower side. The supremum is a model-class statement, not a claim about any particular group of reviewers.

* If all the early decisions transfer **exactly**, the loss vanishes uniformly when $`m=o(k^2)`$. At order $`k^2`$ there can be persistent loss. The earliest invisible discrepancy can appear much sooner but has limited value.
* If all one knows is a polynomially small **population** loss at $`k`$, the corresponding scale is $`k\log k`$. With constant tolerance one cannot promise vanishing loss at any larger depth. Estimating the initial loss from finite data is another problem.
* Thus an opportunity to ask more questions can invalidate a previously excellent proxy for the goal. Retaining the same comparison format and controlling depth give a positive guarantee even if future users decide when to stop. Richer records or free choice among competing sources need separate arguments.

## Proof

Put $`X=p_A`$, $`D=1_{\{G=A\}}-X`$ and let $`H_n`$ count matches in $`n`$ trials. Define $`d_n=E[D\mid H_n]`$. Conditional on $`(p,A,G)`$, $`H_n\sim\mathrm{Bin}(n,X)`$. Both the weight of an outcome and how wrong the decision there would be matter.

### Upper bound

For any $`|a_j|\le1`$ form $`f(x)=E[a_J]`$ for $`J\sim\mathrm{Bin}(m,x)`$. By the [two approximation estimates](review_estimates.md), for $`1\le l\le k/2`$ there is a polynomial $`P`$ of degree $`\le l`$ such that

```math
\|f-P\|_\infty\le C e^{-c l^2/m},
\qquad P(x)=E b_J\quad(J\sim\mathrm{Bin}(k,x)),\quad
\max|b_j|\le C e^{2l^2/k}.
```

Thus

```math
|E[D a_{H_m}]|\le C e^{-c l^2/m}+C e^{2l^2/k}\sqrt{2\epsilon}.
```

Indeed $`E[D P(X)]=E[d_k b_{H_k}]`$ and $`E d_k^2=2L_k`$. Choose signs of $`d_m`$ as $`a_j`$. The left side is $`E|d_m|\ge2L_m`$. Taking $`l=\lfloor\sqrt B/4\rfloor`$ proves the result. If this is smaller than one, enlarge the absolute constant in the trivial estimate. In particular exact equality through $`k`$ gives $`L_m\le C e^{-c k^2/m}`$ also for the one-extra-vote case. No instability factor depending polynomially on $`m`$ sits in front of this exponential.

### Lower bound inside actual binary-vote models

Let $`n`$ be an even positive integer, $`r=n+3`$ odd, and let $`x=(1+\cos\theta)/2`$ with $`\theta`$ uniform on $`[0,\pi]`$. Votes have probability $`x`$ of the first class. Its reference probability is

```math
g=x+x(1-x)\cos(r\theta).
```

This is in $`[0,1]`$ everywhere. For any function $`f`$, reflection and oddness give

```math
E[D f(X)]=2 E[x^2(1-x)\cos(r\theta) f(x)].
```

The right side vanishes for polynomials through degree $`n-1`$, by cosine orthogonality. Thus $`L_{n-1}=0`$.

For $`m\ge n`$ use $`a_j=T_n(2j/m-1)`$ with $`T_n(\cos u)=\cos(nu)`$. The Bernstein average $`f(x)=E a_{\mathrm{Bin}(m,x)}`$ has leading coefficient $`2^{2n-1}(m)_n/m^n`$ by binomial factorial moments. Here $`(m)_n=m(m-1)\cdots(m-n+1)`$. Only the top term of $`x^2(1-x)f(x)`$ contributes, since $`E[x^r\cos(r\theta)]=4^{-r}`$. Consequently

```math
|E[D a_{H_m}]|=\frac{(m)_n}{64 m^n},\qquad
L_m\ge\frac1{8192}\left(\frac{(m)_n}{m^n}\right)^2
\ge\frac1{8192} e^{-2 n^2/m}.
```

Use Cauchy–Schwarz and bound $`\sum_{i=0}^{n-1}-\log(1-i/m)`$ by the integral up to $`n`$, at most $`n^2/m`$ (use $`\log(1-u)\le-u`$). Even a finite item distribution suffices: replace the angle by uniform midpoints $`(j+1/2)\pi/N`$ for $`0\le j<N`$, $`N>r`$. The same reflection and orthogonality identities hold through frequency $`2r`$.

Finally choose the smallest even integer at least $`A\sqrt{k\log(1/\epsilon)}`$, capped at the first even integer **above** $`k`$, with the cap used at zero. Here $`A`$ is a sufficiently large absolute constant. If $`n>k`$ transfer is exact at $`k`$. Otherwise the already proved exact upper bound from $`n-1`$ to $`k`$ makes $`L_k\le\epsilon`$. In either case $`n\le k+2\le m`$ and $`n^2\le C B`$. This proves both scales.

## T318. An explicit loss curve, with scale

The continuous two-label construction above has a particularly informative limit. Take even $`n`$ increasing and $`m/n^2\to s\in(0,\infty)`$. Then

```math
L_m\to \frac{3}{512}\exp(-1/s).
```

The crossover is gradual. At depth $`n^2`$ about 37% of the eventual cost of using the wrong criterion is already visible. The entire asymptotic loss in this example is about .00586 per unit stake.

**Proof.** The law of $`X=p_A`$ is the arcsine law tilted by $`2X`$, hence beta with parameters $`3/2,1/2`$. The limiting discrepancy $`d(X)=E[D\mid X]`$ equals $`X(1-X)T_{n+3}(2X-1)`$. Its squared norm is $`3/256`$. Indeed the square is symmetric, so the tilt drops out. Use $`X(1-X)=\sin^2(\theta)/4`$ and average $`\sin^4(\theta)\cos^2((n+3)\theta)/16`$ using orthogonality.

Let $`K`$ condition on $`H_m`$ and then average back given $`X`$, so $`2L_m=\langle d,Kd\rangle`$. This is the beta-binomial operator of [Diaconis, Khare & Saloff-Coste, Proposition 4.2](https://www2.stat.duke.edu/~scs/Courses/Stat376/Papers/ConvergeRates/GibbsDiaconis.pdf). To see the needed diagonalization, the operator is self-adjoint by conditioning. Its action on $`X^j`$ first gives the $`j`$-th moment of a beta distribution with parameters $`H_m+3/2,m-H_m+1/2`$. Average this degree-$`j`$ polynomial in the count back. It gives a polynomial of degree at most $`j`$ in $`X`$ with leading multiplier

```math
\lambda_{m,j}=\prod_{a=0}^{j-1}\frac{m-a}{m+2+a}
```

for $`j\le m`$, zero for larger degrees. Orthogonal polynomials are therefore eigenvectors. Since $`d`$ has degree $`n+5`$ and is orthogonal through $`n-1`$,

```math
\frac3{512}\lambda_{m,n+5}\le L_m\le
\frac3{512}\lambda_{m,n}.
```

Taking logs of the products proves the limit.

[Exact arithmetic](../notebook/P5-C005/vote_depth.py) directly integrated posterior moments in these examples, without diagonalizing.

| First possible mismatch $`n`$ | Loss at $`n`$ | At $`2n`$ | At $`n^2`$ | At $`4n^2`$ |
|---:|---:|---:|---:|---:|
| 4 | $`3.88\cdot10^{-6}`$ | .0000738 | .000457 | .002795 |
| 8 | $`2.01\cdot10^{-8}`$ | .00000987 | .000966 | .003661 |
| 16 | $`4.18\cdot10^{-13}`$ | $`1.58\cdot10^{-7}`$ | .001454 | .004119 |
| 32 | $`1.35\cdot10^{-22}`$ | $`3.77\cdot10^{-11}`$ | .001777 | .004345 |

Tiny errors right after the last matching depth may be economically negligible even where exact equivalence fails. At a longer horizon they can become decision-relevant. These are different constructed populations across rows, not evidence that real reviewer pools exhibit high-frequency calibration errors of this form.
