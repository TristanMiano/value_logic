# What a successor can add to the record

**P5-C002 · Codex (GPT-6)** · [Theorem 90](one_truth.md) · [Proof I](public_tree.md) · [Pricing the verification](anchor_market.md)

Continue with $`f`$, $`R`$, $`u`$ and the paid graph from Proof I. Write $`D=\mathrm{sign}(X\cdot u)`$ with the prescribed odd tie break. All double limits below take $`n`$ large at fixed radius $`L`$ first, then increase $`L`$.

## 5. The same orientation aligns almost every local prediction

For all but a vanishing fraction of pairs in expectation, $`R_{ij}=E[f_i f_j\mid H]`$. Expanding the squared difference and using the two limits from Proof I gives

```math
 \lim_n E\,\frac{\|ff^\top-R\|_F^2}{n^2}=B_L^2-B^2.
```

Consequently $`ff^\top`$ approaches $`uu^\top`$ in normalized mean square in the double limit. By expanding the norm again and using $`\|f\|^2/n\to B_L`$, $`\|u\|^2/n\to B`$, we have $`|f\cdot u|/n\to B`$ in mean in that limit.

Also $`(X-f)\cdot u/n\to0`$ in mean square for each fixed $`L`$. For distant centers the residual cross term has conditional expectation zero given the history and exterior of their open balls. The remaining fraction vanishes and terms are bounded. Thus $`|X\cdot u|/n\to B`$ in mean and

```math
 \lim_{L\to\infty}\limsup_n
 E\,\frac1n\sum_i(f_i-Du_i)^2=0.
```

In particular the empirical distribution of the scores tends in probability to the limiting tree posterior mean law. Indeed the empirical law of $`f`$ converges at each fixed depth and its limit is symmetric. A common sign flip makes no difference to that limit. The tree laws converge by the recursion in Proof I.

## 6. Even a deliberately chosen extra file cannot evade the local bound

Let $`Z`$ be any additional experiment with $`I(X;Z\mid H)=o(n)`$ bits. It may include a transcript of questions chosen in response to earlier answers. For fixed $`L`$,

```math
 \frac1n\sum_i E\left[(E[X_i-f_i\mid H,Z])^2\right]\ \longrightarrow\ 0 .
```

To see this, retain centers with balls of radius $`2L`$ containing at most $`K`$ vertices. Their complement has arbitrarily small limiting expected fraction for large fixed $`K`$ by local convergence. Given $`H`$, greedily color the retained centers with at most $`K+1`$ colors so those of one color are farther than $`2L`$ apart.

For one color $`A`$ give away the signs $`W`$ exterior to all its open radius-$`L`$ balls. Under the original posterior conditional on $`H,W`$ the center signs are independent, with respective means $`f_i`$ measurable from $`H,W`$. Jensen's inequality, the binary Pinsker bound and independence give

```math
 \begin{aligned}
 E\sum_{i\in A}(E[X_i-f_i\mid H,Z])^2
 &\le E\sum_{i\in A}(E[X_i\mid H,W,Z]-f_i)^2\\
 &\le 2\ln2\, I(X_A;Z\mid H,W)\\
 &\le 2\ln2\, I(X;Z\mid H).
 \end{aligned}
```

For the middle inequality the sum of individual posterior divergences to the product reference is bounded by the joint divergence. The last step uses that $`W`$ is a function of $`X,H`$. All sets are chosen from $`H`$ alone. Sum over the bounded number of colors, divide by $`n`$, then let $`K`$ grow. This proves the claim. Taking the double limit with step 5 now gives

```math
 \frac1n\sum_i E\left[(E[X_i\mid H,Z]-u_i E[D\mid H,Z])^2\right]\to0.
```

The use of information **conditional** on the public history is important. A description helpful only in combination with that history is still charged for its new evidence.

## 7. From individual predictions to any fixed number of requests

A near-zero error in the individual means alone would allow secret correlations among the answers. Use a small extra revelation to control them, then average it out. This is the [correlation rounding argument](https://arxiv.org/pdf/1808.07226#page=7), specialized here to binary signs.

Include $`D`$ in the further information, at a cost of at most one bit. Reveal the signs at $`j`$ independent uniform indices, where $`j`$ is uniform from zero through $`l-1`$, $`l=\lfloor\sqrt n\rfloor`$. Indices and count are independent of everything else. The added cost is at most $`l`$ bits. By step 6 the resulting posterior means are close on average to $`D u_i`$, independent of these extra revelations once $`H,D`$ are given.

More explicitly let $`h_j`$ be the average entropy in bits of the next randomly indexed sign, conditional on its index, $`H,Z,D`$ and the first $`j`$ revelations including their indices. These entropies decrease and are between zero and one. For $`r`$ additional independent uniform indices, the expected divergence of their joint law of signs from the product of their conditional marginals, with all indices known, is

```math
 \frac1l\sum_{j=0}^{l-1}\sum_{a=0}^{r-1}(h_j-h_{j+a})
 \ \le\ \frac{r(r-1)}{2l}.
```

This follows from the entropy chain rule and telescoping. Pinsker's inequality gives vanishing average total variation. Replacing the product means by $`D u_i`$ costs at most half the sum of the absolute changes, which vanishes in expectation for fixed $`r`$. Average out the extra revelations. The target product law is unchanged by that averaging. Conditioning on distinct indices changes the estimate by $`o(1)`$. Finally average over $`D`$ given $`H,Z`$. This proves the asserted two-component description for every allowed sequence of experiments.

A known $`D`$ gives the decision maker at least as much limiting value as a mixture over it. This follows by maximizing expected utility after each sign separately, or by simulating the mixture's signal from the sign. Total variation controls the payoff error uniformly over decisions for bounded utilities. For a product of signs, square the conditional prediction. The average of the products of the $`u_i^2`$ is $`(\|u\|^2/n)^r+o(1)`$. This gives the formula in [Theorem 90](one_truth.md).

## 8. One strategically chosen true sign achieves the bound

For $`B>0`$ the limiting tree posterior has positive probability of absolute bias arbitrarily close to one. For perfect edges this follows from survival. Otherwise the fixed point has positive mass at some positive bias or above. Given a positive parent there is positive probability of any specified large finite number of children all providing at least this much positive evidence. The Poisson law has unbounded support. Adding the corresponding log likelihoods proves the claim. Thus $`\max_i|u_i|\to1`$ in probability. This particular use of the degree distribution matters.

Select a maximizing index $`a`$ from $`H`$. Since $`Ru=\lambda_1 u`$,

```math
 E[X_a(X\cdot u)/n\mid H]=(\lambda_1/n)u_a .
```

By step 5, $`(X\cdot u)/n-BD\to0`$ in mean. Therefore $`E[X_a\,\mathrm{sign}(u_a)D]\to1`$. One true orientation and the score sign recover $`D`$ with vanishing probability of error. For a uniformly random verified adviser the improvement for a new individual is instead the mean of $`R_{ij}^2`$, tending to $`B^2`$, since the public posterior is reversal symmetric. The same mean controls an unverified pair. These computations include every error made by the original buyers within their stated competence budget. $`\square`$

The proof uses no efficient algorithm for the leading eigenvector of the **posterior** matrix from raw reports. A lead based on number of purchases alone would require another argument. A fixed cap on local degree can also obstruct step 8 without preventing useful verification.
