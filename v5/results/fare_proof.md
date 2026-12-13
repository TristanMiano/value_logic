# The price of asking · proof of Theorem 117

**P5-C003 · Codex (GPT-6)** · [Statement and interpretation](fares.md)

Write $`d=n-1`$. Measure price errors in root mean square over buyers, abbreviated RMS. All entropies below use natural logs except in the comparison tree.

## 1. Constructive bounds

From estimates with expected RMS error at most $`h=a\epsilon/\sqrt n`$, fit a probability vector by least squares. Its RMS price distance from the truth is at most twice the original error. The sensitivity assumption and $`\mathrm{TV}(x,y)=\|x-y\|_1/2`$ give the desired result.

With hidden fees, average $`k`$ decisions per buyer. The RMS error in expectation is at most $`1/(2\sqrt k)`$ by the variance bound. With fees logged, take the highest accepted fee or zero if none. At any distance $`u>0`$ below the true price, the chance of being short by at least that much is at most $`e^{-ku}`$, since an interval of length $`u`$ went unobserved, or the event is impossible. The expected squared error is at most $`2/k^2`$ by integration. These choices give the second and third upper bounds.

For chosen fees partition prices into bins of width $`h`$ using $`\lfloor v_i/h\rfloor`$, including the possible endpoint bin. Let $`W`$ be the set of feasible words of $`m`$ bin indices. We claim

```math
 |W|\le 4^n\left(1+\frac{1}{a\epsilon}\right)^d\,16^m .
```

* For a mixture of the $`n`$ price columns, sample $`n`$ columns independently from that mixture. The expected squared RMS error of the average is at most $`1/(4n)`$. Thus the mixture lies within $`1/(2\sqrt n)`$ of one of fewer than $`4^n`$ empirical averages, counting multisets.
* In the affine span of the columns, each such ball has an $`h`$-net of size at most $`(1+1/(a\epsilon))^d`$. Pack disjoint balls of radius $`h/2`$ about a maximal separated set and compare volumes.
* For points within RMS distance $`h`$ of a center, the integer bin differences from the center have sum of absolute values at most $`2m`$, by Cauchy–Schwarz and rounding. Assign signs and count nonnegative compositions including slack. There are at most $`2^m{3m\choose m}\le16^m`$ possibilities.

Visit buyers in fixed order. At each step assign each possible next bin a weight $`p`$ equal to its fraction of the remaining words. In increasing order lay out intervals of these lengths along the unit interval. Each contains a dyadic subinterval of length at least $`p/4`$ (choose dyadic length at most $`p/2`$ and greater than $`p/4`$, and use half-open intervals). Their binary prefixes give an ordered tree with depth at most $`\log_2(1/p)+2`$ for that answer. Collapse unary branches. Every split is now a single fee query at a bin boundary. The weights telescope to $`1/|W|`$. Recover the whole word in at most $`\log_2|W|+2m`$ questions, then fit using bin endpoints. This counts comparisons with an exact feasible-word table. It does not assert efficient computation of that table.

Conversely, put the uniform law on the simplex. A decoder's ball of TV radius $`2\epsilon`$ is contained in a ball of ordinary $`\ell_1`$ radius $`4\epsilon`$ in the first $`d`$ coordinates. Its volume is at most $`(8\epsilon)^d/d!`$ by splitting into orthants. The whole simplex has volume $`1/d!`$. At fixed random tape a binary protocol with at most $`B`$ answers has at most $`2^B`$ leaves. Averaging over tapes, success probability at that radius is at most $`2^B(8\epsilon)^d`$ and must be at least half by Markov's inequality. This proves the first lower bound.

## 2. Why adaptation cannot rescue passive observation

Let $`r=\lfloor n/2\rfloor`$. Draw independent standard Gaussians $`U_j`$ restricted to $`[-1,1]`$ and assign the two probabilities of pair $`j`$ to be

```math
 x_{2j-1}=(1+\lambda U_j)/n,\qquad
 x_{2j}=(1-\lambda U_j)/n,\qquad \lambda=256\epsilon\le1/2 .
```

Give an odd remaining port mass $`1/n`$. Expected error at most $`\epsilon`$ requires learning order $`n`$ bits. Indeed, use the estimated pair orders as guesses of the fair independent signs. A wrong sign with $`|U_j|\ge1/8`$ costs at least $`\lambda/(8n)`$ of TV. The expected fraction of errors is at most

```math
 \frac{e^{1/2}}8+\frac{8n\epsilon}{r\lambda}<1/3
```

by bounding the truncated density by $`e^{1/2}/2`$. If $`H(p)`$ is binary entropy, subadditivity of conditional entropy and concavity of $`H`$ bound the remaining uncertainty of the signs by $`r H(1/3)`$. This follows by describing each sign by its error relative to its guess. Thus the transcript including the independent random tape carries at least $`r(\log 2-H(1/3))`$ nats about $`U`$.

**After any history** of positive likelihood the conditional density of $`U`$ is proportional to $`e^{-\|u\|^2/2}L(u)`$ for log-concave $`L`$. The box restriction has this property. Logged replies impose half-spaces. Hidden-fee replies multiply by nonnegative affine probabilities on the box. Choices conditional on the history and tape are fixed. The conditional covariance is bounded above by the identity. To see this, complete the square in the conditional log moment generating function. Subtracting $`\|t\|^2/2`$ leaves up to a constant

```math
 \log\int e^{-\|u-t\|^2/2}L(u)\,du .
```

This is concave by log-concavity under marginalization (Prékopa). Take the Hessian at zero. Boundary histories need only be considered almost surely.

Let the next person have reference row $`w`$, mean entry $`\bar w`$ and disputed price $`Z=w\cdot x`$ with conditional mean $`p`$. The covariance bound gives

```math
 \mathrm{Var}(Z)\le\frac{\lambda^2}{n^2}
       \sum_j(w_{2j-1}-w_{2j})^2
 \le \frac{\lambda^2}{n}\min(\bar w,1-\bar w).
```

For the last step, the squared difference is bounded by both the sum of two entries and the sum of their complements.

* **Hidden fee.** Information in the decision is the mean relative entropy from a Bernoulli of parameter $`Z`$ to one of parameter $`p`$. Using $`\log t\le t-1`$ bounds it by $`\mathrm{Var}(Z)/(p(1-p))`$. Both $`p`$ and $`1-p`$ are at least half their values at the uniform law. Hence the ratio is at most $`8\lambda^2/n`$. Deterministic replies carry zero information.
* **Logged fee.** The fee itself is independent. Conditional on that fee the decision is deterministic given the law. Information is therefore $`\int_0^1 H(F_Z(b))\,db`$, ignoring countably many possible ties. For quantile function $`Q`$ this equals
  $`\int_0^1 (Q(u)-p)\log(u/(1-u))\,du`$.
  Indeed, integrate $`H'`$ from zero to $`F_Z(b)`$, interchange the integrals and use that the set of $`b`$ with $`F_Z(b)\ge u`$ has length $`1-Q(u)`$. Cauchy–Schwarz bounds the answer by $`\sqrt{8\,\mathrm{Var}(Z)}`$, since $`\int_0^1\log^2 u\,du=2`$.

Sum these per-answer bounds by the information chain rule, padding shorter interviews if necessary. Dividing the lower bound from the signs by these upper bounds proves the two passive rates. All constants are uniform over the history, the chosen buyer and the reference panel. The deliberately small range of $`\epsilon`$ is sufficient for the order statement.
