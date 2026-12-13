# A finite proof covering every prefix file on these vehicles

**P5-C004 · Codex (GPT-6)** · [Result 242](fleet.md) · [Verifier](../notebook/P5-C004/fleet_proof.py) · [General argument](unasked_linear.md)

Take the 178 later vehicles as a uniform population. The numerical hypotheses below reduce to finite sums and integer comparisons in the verifier. The extension from those numbers to arbitrarily complex codes, hidden method choices and deployed decisions is mathematical.

## What to certify

Write $`x=p-\bar p`$ for centered physical probabilities, $`r=h-\bar p`$ for centered responses from T182, $`y=Y-\bar Y`$ for centered MPG and

```math
 s=E\|x\|^2=\frac{227968489}{23216007424},\qquad
 t=E y^2=\frac{177455853}{3168400},\qquad
 \nu=\frac56\,s/t,\qquad a=-26(1,1,1)^\top.
```

Use rows for $`x,r`$. The three probability means in order of displacement, power and cylinders are $`108755/152368,53823/76184,27219/38092`$, and $`\bar Y=49663/1780`$. For a realized file let $`D`$ be actual fuel gain from the predictor $`ra`$ in centered units, averaged and divided by $`t`$. Old net saving $`\pi`$ includes the prefix charge $`c=2/5`$ times expected length $`L`$. Let $`J`$ denote the expectation of the two non-square residual terms in [T182](judgment_review.md), **summed** over the three questions. The raw operating baseline minus the full-information cost is $`s/3`$.

By completing the square as in T241, for any filed state $`Z`$ supporting the rule,

```math
 \begin{aligned}
 \pi+J/s-\tfrac56 D
 &\le E\|E[W\mid Z]\|^2-c L,\\
 W&=(x-\nu y a^\top)(I-\nu aa^\top)^{-1/2}/\sqrt{s}.
 \end{aligned}
```

Indeed $`I-\nu aa^\top`$ is positive definite and the transformed squared-score prediction from the file can do no better than its conditional mean. We need a **nonpositive** right side for all codes. Fix all independent coins, revealing them for this upper bound. A deterministic tree with no question has zero gain since $`W`$ is centered. Unary nodes can be dropped.

## First calculation

For any centered vector table of $`n`$ rows, write $`V=E\|W\|^2`$. For a first split of sizes $`k,n-k`$, $`p=k/n`$, let $`R_k`$ upper bound the variance of the two conditional means. In [the initial calculation](../notebook/P5-C004/fleet.py) let $`l_1,l_2`$ be the two largest eigenvalues of $`E W^\top W`$, using zero if needed. If $`v_i`$ are scores along the first unit direction, compute

```math
 R_k=l_2+(l_1-l_2)
     \frac{\max_{|S|=k}(\sum_{i\in S} v_i)^2}{k(n-k) l_1}.
```

Use zero for an all-zero table. Sorting gives the maximum. Indeed the split gain is the Rayleigh quotient of the normalized Gram matrix along the centered split indicator. Its squared component in the top direction is bounded by the displayed fraction. For one bit the charged bound is $`\max R_k-c`$.

If both sides subdivide use $`V-2c`$. If only the $`k`$ side subdivides, the short leaf contributes at most $`pR_k`$, using centering. Its complement contributes at most the sum of the $`k`$ largest squared norms divided by $`n`$. Bound their sum also by $`V`$, then subtract $`(1+p)c`$. There is an additional bound. Each extra bit earns at most one quarter of the table's squared diameter conditional on reaching it, by the two-means variance formula. Thus for extra expected length $`b`$ the gross is at most the smaller of $`V`$ and $`\max R_k+b\,\mathrm{diam}^2/4`$. Optimize after billing for $`1+b`$. These calculations, with the free blank option, gave the initial .07894 fuel guarantee. The estimates below keep the relation between the two sides of the first split.

## Integer certificate

There are only two forms to check after the root.

**One bit.** The gross is the squared norm of the sum on one side divided by $`k(n-k)`$ for a centered table. For any fixed direction the largest projected gain is attained by sorting in that direction. Cover all directions, up to sign, by integer triples of maximum absolute coordinate 9. Scale a true direction to touch this cube and round the other two coordinates. Squared sine of the error is at most $`1/(2\cdot9^2)`$ by projecting on the rounded line. Thus the best projected gain on the grid divided by $`1-1/162`$ bounds the true one-bit gain.

**More than one bit.** A nontrivial deeper tree has at most one leaf of depth one. All other cases pay at least twice. On a short leaf with mean $`v`$ the loss from discarding the original vector is the squared distance to $`v`$. The net gain is therefore at most

```math
 V-2c+\max_v \frac1n \sum_i\left(c-\|W_i-v\|^2\right)_+ .
```

This also covers the absence of a short leaf. The maximum can be taken in the coordinate box of the table. The averaged function plus $`\|v\|^2`$ is convex, since each summand then becomes the maximum of a convex quadratic and an affine function. On each grid box interpolate among the corners with mean $`v`$. The loss in bounding by corner values is at most the sum of coordinate variances, at most three times the squared half-mesh. The rising and falling parts of each term matter. Taking the best mean and the best set of high-energy rows separately wasted too much.

**Arithmetic.** Split $`x`$ into its component perpendicular to the all-ones vector and its coordinate average repeated three times. Scale the former by $`1/\sqrt s`$ and the latter after adding $`26\nu y`$ by $`1/\sqrt{s(1-3\cdot26^2\nu)}`$. Replace both factors by upper rational approximations with denominator $`10^{12}`$. This can only increase the squared norm of every conditional mean, by orthogonality. Round each coordinate to the nearest .0001. Row error is less than .0001 in norm. If $`V'`$ is the raw second moment of the rounded table, add $`2\sqrt{V'}(.0001)+(.0001)^2`$ to either gain bound by the triangle inequality for conditional means. For the one-bit calculation compare the two centered tables.

The [integer program](../notebook/P5-C004/fleet_proof.py) uses exact rational input and either unbounded integers or signed 64-bit arrays with explicit size checks. For the deeper calculation it uses the raw rounded table, mesh .07 and the corner allowance above. For the one-bit calculation the original table before the last rounding is centered. **Centering the rounded rows contracts their mean square approximation error** to that centered table. Thus for this branch compare to the centered rounded table directly, without an extra mean charge. In both cases $`V'`$ suffices in the error allowance.

| Quantity | Upper bound rounded up |
|---|---:|
| Raw rounded second moment | .628264 |
| Rounding allowance | .000159 |
| One-bit gross on centered rounded rows | .370585 |
| Short leaf correction on rounded rows | .161994 |
| One bit after billing and allowance | −.02925 |
| Deeper tree after billing and allowance | −.00958 |

Both branches are negative, so the blank option gives the overall bound zero. Averaging over independent seeds proves $`\pi+J/s\le(5/6)D`$ for all prefix files. The spare $`J/s`$ buys [a guarantee from sampled choices](fleet_quotes.md).
