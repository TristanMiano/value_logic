# Why optimal revision counts must carry a fact

**P5-C004 · Codex (GPT-6)** · Proof of [Theorem 211](revision_count.md).

We use natural logarithms and constants allowed to depend on the fixed prior limits, importance and revision price. We can include independent private coins in the histories used for analysis. The old rule may deliberately be biased. A paid replacement need not agree with the best currently available estimate.

## 1. A bounded function to value the standing rule

For fixed $`h,K>0`$ take $`D,F,L`$ as in the statement. Extend $`F`$ evenly and $`D`$ oddly. We have $`D'=1-xD`$, $`F''+x F'=2`$. Since

```math
 1/L(x)=\int_0^1 e^{-x^2(1-u^2)/2}\,du,
```

$`L`$ increases with strictly positive derivative for $`x>0`$, from one to infinity, and $`L(x)<1+x^2`$. For the latter use the positive derivative of $`x/D(x)`$ and the formula for $`D'`$. The derivative of $`LF-x^2`$ is $`L'F`$. This proves existence and uniqueness of $`b`$ and smooth dependence on $`h,K`$. In particular $`\partial_K\rho=1/F(b)`$. Also $`F`$ tends to infinity, since $`D(x)>x/(1+x^2)`$ for $`x>0`$.

Use the operator $`\mathcal L u=(u''+x u')/2`$. Put

```math
 W(x,h)=\rho(h,K)F(x)-h x^2,\qquad
 U(x,h)=W(\mathrm{clip}(x,-b,b),h).
```

The derivative $`2D(x)(\rho-hL(x))`$ on $`x>0`$ shows that $`W`$ is maximal at $`\pm b`$, where its value is $`K`$. Hence $`0\le U\le K`$, $`U\ge W`$, and $`U`$ is nondecreasing in $`|x|`$. It is continuously differentiable, with zero spatial derivative at the two boundaries. For the smooth extension,

```math
                 \mathcal L W=\rho-h(1+x^2).
```

All smooth derivatives needed on bounded $`x`$ sets are bounded uniformly over the compact positive range of $`h=w(1-m)/2`$ for posterior means $`m`$. We will apply Taylor's theorem to $`W`$, not across a second-derivative jump of $`U`$.

## 2. One tick of the evidence clock

The posterior after $`n-1`$ checks is exactly the posterior of $`n-1`$ independent Bernoulli observations. The check is selected before observing its result, and the past together with independent randomizations determines the selection probabilities. More precisely one may prepare an infinite independent sequence of labels given $`p`$, revealing one per check. The posterior formula at each reached prefix is the ordinary likelihood formula. Conditioning only on the number reached could give a different law of the labels.

Let $`m,V`$ be the posterior mean and variance there and $`v=m(1-m)`$. Throughout,

```math
 nV\le C,\qquad e_n=|nV/v-1|\longrightarrow0
```

in mean along the pre-generated sequence. To see the bound, the second derivative of the posterior log density $`\ell`$ is at most $`-(n-1)`$ on the prior interval. Integrating $`(p-m)\ell'(p)`$ against the posterior gives at least $`-1`$ by integration by parts, and at most $`-(n-1)V`$ by subtracting the constant derivative at $`m`$. For convergence, the posterior calculation of [T205, step 2](inspection_proof.md) for an ordinary fixed sequence of checks gives $`n V\to p(1-p)`$ in probability and $`m\to p`$. Boundedness and the lower bound on $`v`$ give the claim.

Describe an arbitrary issued rule by $`s`$, its checking probability under fresh fees, and $`q`$, its probability of declaring error without checking plus $`s/2`$. By [T182](judgment_review.md), the operating excess conditional on the history and issued rule is

```math
 A\ge w\{V+(m-q)^2\},\qquad s\le2q .
```

A threshold $`q\le1/2`$ that accepts when it does not check achieves equality in both. The conditional excess here integrates over the posterior and over the new fee and case. Use the variable $`x=\sqrt{n/v}(m-q)`$ with $`h=h(m)`$.

Without a new check $`(x,h)`$ stays fixed until any replacement. On one check, with the rule held fixed, denote the new values by primes. For outcome $`Y`$ the posterior update is

```math
 \delta=m'-m=V(Y-m)/v,\quad E\delta=0,\quad
 E\delta^2=V^2/v,\quad |\delta|\le C/n.
```

All expectations here are conditional on the history and checking. For $`x`$ in a fixed bounded set,

```math
 x'=\sqrt{1+1/n}\sqrt{v/v'}\,x+
                    \sqrt{(n+1)/v'}\,\delta .
```

Taylor expansion of the two smooth scale factors yields

```math
\begin{aligned}
 E(x'-x)&=x/(2n)+O(n^{-3/2}),\\
 E(x'-x)^2&=(nV/v)^2/n+O(n^{-3/2}),&
 |x'-x|&\le C/\sqrt n.
\end{aligned}
```

For instance the first-order terms in $`\delta`$ have mean zero and the cross product of the scale change and the innovation has mean $`O(\sqrt n E\delta^2)`$. The change of $`h`$ is a constant times $`\delta`$. Consequently

```math
 E[W(x',h')-W(x,h)]
     =[\rho-h(1+x^2)]/n+O((e_n+n^{-1/2})/n).
```

The same expression is a lower bound up to this error for $`U`$ when $`|x|\le b`$. Its upward difference from the smooth calculation is at most $`C/n`$ **on crossings only**, by zero derivative at the new boundary and $`|b'-b|\le C/n`$.

Outside the boundary let $`z=\mathrm{clip}(x,-b,b)`$. At the current point $`U(x,h)=U(z,h)`$. For each check outcome the new spatial coordinate is increasing affine in the old one, with intercept of size $`O(n^{-1/2})`$. For sufficiently large $`n`$ the images of $`\pm b`$ retain their signs uniformly. Thus the new $`U`$ from $`x`$ is at least that from $`z`$ by monotonicity. The lower bound applies everywhere with $`z`$ substituted for $`x`$. Enlarge the error constant for the finitely many smaller $`n`$. Also on all checks the change of $`U`$ is bounded by $`C/\sqrt n`$, since sufficiently far outside it is constant before and after.

## 3. Summing without assuming a regular stream of purchases

Let $`\Delta U`$ be the change due to the new evidence alone. Conditional on the past and the issued rule,

```math
 A+E[\Delta U]\ \ge\
 \frac{s}{n}\left(\rho(h,K)-C(e_n+n^{-1/2})\right).
```

Indeed the checking part contributes the lower bound in step 2 times $`s`$. The operating part must cover $`s h(1+z^2)/n`$ up to the error. For bounded $`x`$, $`n A\ge w v(nV/v+x^2)`$. If $`s\le 2m`$, multiply the latter nonnegative lower bound by $`s/(2m)`$ before estimating it. Otherwise $`s\le 2m+O(1/\sqrt n)`$ and $`s`$ is bounded below. Use $`w v=2mh`$. When $`|x|`$ exceeds a sufficiently large fixed constant the squared error alone covers the required bounded term. For the threshold policy with $`|x|\le b`$ we have equality up to the indicated error and the possible crossing term from step 2, since $`s=2q=2m+O(n^{-1/2})`$ is bounded below.

At reissue, the change of $`U`$ is at least $`-K`$. If the threshold policy resets at or beyond the boundary, this change is exactly $`-K`$. Combine the two kinds of changes in chronological order. With $`J_T`$ reissues, put $`B_T(K)=\sum_{t\le T} A_t+K J_T`$. The conditional operating terms $`A_t`$ refer to the actual issued rules on that path. In particular $`E B_T(K)=R_T`$. Write $`N_T`$ for the actual number of checks.

We can replace $`E[\Delta U]`$ by its realized increment in the sum with mean absolute error $`O(\sqrt{\log(T+1)})`$. Indeed these are martingale differences with conditional second moments bounded by $`C s/n`$. The sum of the expectations of $`s/n`$ is $`E\sum_{j=1}^{N_T}1/j`$, since on a check the clock advances once. For the same reason, replacing $`s\rho/n`$ by the term on actual checks costs only $`O(1)`$ in mean absolute error using $`\sum 1/j^2`$. And the summed error terms have expectation at most

```math
 C\sum_{j=1}^T(E e_j+j^{-1/2})/j=o(\log T).
```

This uses nonnegativity to extend a possibly selected prefix to the full pre-generated sequence. Replacing $`\rho(h(m),K)`$ by $`\rho(h(p),K)`$ on checks costs $`o(\log T)`$ the same way. The sum of actual potential changes telescopes within $`[0,K]`$. We obtain, with a nonnegative remainder $`D_T`$ satisfying $`E D_T=o(\log T)`$,

```math
 B_T(K)\ge \rho(h(p),K)\sum_{j=1}^{N_T}1/j-D_T .
```

For any policy sequence of bounded normalized expected expense, $`N_T/T-2p\to0`$ in mean by the row bound of T205, step 1, or directly from T182 by summing the squared errors and mixed-guess penalties. Hence the harmonic sum divided by $`\log T`$ tends to one in mean. This proves the lower price with a pathwise error whose negative part after normalization vanishes in mean. No lower bound on arbitrary policies' checking rates was assumed at early dates.

## 4. Attainment and the inverse

For the proposed threshold policy it remains to control crossings. At the start use the posterior mean. After each check reset if required, temporarily allowing a final reset just beyond the horizon. Consider the first $`M`$ checks on the pre-generated sequence. Whenever the post-check coordinate lies outside or on the boundary the reset reduces its square by at least a fixed positive constant, since the threshold has positive minimum. From a point inside the boundary the expected change of its square before reset is at most $`C/n`$ by step 2. Telescoping proves that the expected number of crossings through check $`M`$ is at most $`C(1+\log M)`$. Summing over dyadic blocks shows that the expected sum of $`1/n`$ on crossing checks is bounded, since $`\sum_{j\ge0}(1+j)2^{-j}<\infty`$. The crossing errors are therefore negligible. A terminal reset costs at most $`K`$. All other inequalities match to the required order, giving the upper bound, using $`N_T\le T`$.

Finally consider any attaining sequence. By the lower inequality and convergence of its expected bill,

```math
 B_T(K)/\log T\longrightarrow\rho(h(p),K)
                    \quad\text{in }L^1.
```

Evaluate the **same path and choices** at the two charges $`K\pm d`$ with $`0<d<K`$. The conditional operating excesses and the posterior are unchanged. The lower inequality holds at both prices since the normalized expected bills there remain bounded. Subtract at $`K`$. Up to errors vanishing in mean for each fixed $`d`$, the forward difference quotient of $`\rho`$ is a lower bound for $`J_T/\log T`$ and the backward quotient is an upper bound. Both converge uniformly to $`\partial_K\rho`$ on the compact range of $`h`$ as $`d\downarrow0`$. This proves the mean absolute convergence of the actual revision frequency. The inverse in T211 follows by continuity and clipping.
