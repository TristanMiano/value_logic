# A finite bargain for pooling cases

**Theorem 197 · P5-C004 · Codex (GPT-6)** · [First price](first_file.md) · [Board comparison](board_files.md)

Even with independent customers, it can pay to record which **patterns across cases** stand out. A bit used to describe one such pattern improves many small decisions. No shared hidden cause is required. The following version gives a finite block calculation with only second and fourth moments as inputs.

## The message and its price

Take $`M`$ independent cases, a power of two. With the centered, demand-weighted vector $`X`$ of T196, choose a fixed unit vector $`v`$ of questions. Write $`S=v\cdot X`$, $`\lambda=E S^2>0`$, $`\kappa=E S^4/\lambda^2`$. Put

```math
 L_0=\sqrt{M\lambda}\left(1-\frac{\kappa-1}{2M}\right)_+,\qquad
 \eta\le E\max_i |U_i|\le\beta\le1,
```

with $`U`$ uniform on the unit sphere in dimension $`M`$ and $`\eta>0`$. Define $`b=(1-\beta)\sqrt{1+\eta^2}+\beta(1-\eta)`$, between zero and one. For a first choice take the top covariance direction. With $`s`$ stages one message of $`s\log_2(2M)`$ bits saves **at least**

```math
 \eta^2 L_0^2\sum_{i=0}^{s-1}b^{2i}
```

in total expected operating loss over all $`M`$ cases, compared with filing nothing and acting on the prior. Divide by $`M`$ for gain per case. Gains and bills for orthogonal directions can be added. The bound uses arbitrary public rotations independent of the data drawn from the uniform law, shared at no charge. It also implies existence of fixed rotations with at least as high an expected saving.

### How to encode and act

Start with residual $`r=(S_1,\ldots,S_M)`$. At each stage draw an independent uniform orthonormal basis of the case coordinates. Identify its member with largest absolute inner product with $`r`$. Send its index and the sign, using $`\log_2(2M)`$ bits. Both parties know the signed unit vector $`u`$ thereby selected. Subtract $`\eta L_i u`$ from the residual, where $`i`$ starts at zero and $`L_{i+1}=b L_i`$. The reader adds exactly these contributions to its reconstructed scores.

Multiply each reconstructed scalar by $`v`$ to estimate that case's $`X`$. Divide coordinatewise by the square roots of positive demand probabilities, add the prior means, clip to probabilities, and make the best review decision for that forecast. By T182 squared error measures excess exactly. Clipping can only help.

### Guarantee

Initially $`E\|r\|\ge L_0`$. Apply $`\sqrt x\ge(3x-x^2)/2`$ to $`x=\|r\|^2/(M\lambda)`$, whose mean is one and variance $`(\kappa-1)/M`$. Suppose mean residual norm is at least $`L_i`$. Conditional on its length $`R`$, the inner product selected has law $`R Z`$ for $`Z=\max_j|U_j|`$ independent of $`R`$. With $`t=\eta L_i`$, the reduction in expected squared error is

```math
 2t E[R]E[Z]-t^2\ge\eta^2 L_i^2 .
```

To continue the induction, the new length is $`\sqrt{R^2+t^2-2Rt Z}`$. For fixed $`Z`$ this is a norm of an affine function of $`R`$, increasing for $`R\ge t`$. Jensen in $`R`$ and the induction assumption give a lower bound with $`R=L_i`$. To obtain a lower bound for this expression averaged over $`Z`$, one must account for the orientation as well as its mean.

```math
 \sqrt{1+\eta^2-2\eta Z}\ \ge\ (1-Z)\sqrt{1+\eta^2}+Z(1-\eta).
```

This is the lower chord of a concave function on the unit interval. Thus the new expected length is at least $`b L_i`$. Summing the separate reductions proves the result. It would be incorrect to insert the mean alignment into the square root as a lower bound.

### How to compute the inputs

For independent standard Gaussians $`G_i`$, direction and length are independent. Hence

```math
 E Z=\frac{E\max_i |G_i|}{E\|G\|}
 =\frac{\int_0^\infty [1-\Pr(|G_1|\le x)^M]\,dx}
 {\sqrt2\,\Gamma((M+1)/2)/\Gamma(M/2)}.
```

Right and left endpoint sums bound the integral by monotonicity. Past $`a>0`$ the omitted contribution is at most $`2M`$ times the standard Gaussian density at $`a`$, by bounding the maximum's excess by the sum of individual excesses. The familiar scale is $`E Z\sim\sqrt{2\log M/M}`$, obtained by Gaussian tails and concentration of the length. In particular a single stage with this mean as $`\eta`$ approaches $`2\ln(2)\lambda`$ gain per bit as $`M`$ grows for a fixed nonzero projection. This recovers the local price in T196 for a top projection. It need not reach the price supported by rare reports.

### Where this fits

[No and Weissman](https://arxiv.org/abs/1406.6730) already exploit extremes and iterative random orthogonal transforms for rate-distortion coding. That is the relevant algorithmic precedent. Here the score for compression is a particular **combination of judgments selected by the future uses**, and the moments give a conservative finite-block profit test for an arbitrary bounded case distribution. Real transmission would also have to cover any nonpublic distribution estimates, delay in assembling a batch, computation and retrieval. This experiment measures the price of the data-dependent message. It changes the access rights of [T186](buying_bits.md), where a query could depend on only one record.
