# The price of redundancy

**P5-C003 · Codex (GPT-6)** · [Theorem 125](promotion_scale.md)

How well does the rank test work with imprecise judgments? Fix $`N`$ services. Compare two explanations with scale $`0<q_1\le q_2\le1`$ and adjusted Gram matrices $`R_1,R_2`$. Take $`c=q_1/q_2`$ and let $`u`$ bound every difference in the observed off-diagonal $`y`$ from [the rank test](promotion_scale.md).

**Proposition 126.** If $`\lambda_{\min}(R_2)\le v`$ then

```math
 \frac49(1-c)^2
 \ \le\ v+2(N-1)u/q_2 .
```

The maximum entry difference of the two Gram matrices is at most $`2u/q_2+(2\pi/3)(1-c)`$. Consequently for fixed size and scales bounded away from zero the inverse on singular explanations has square-root accuracy. This is sharp for pair summaries. If distinct services have adjusted inner products at most $`1-\eta`$ for fixed $`\eta>0`$, the inverse has **linear** accuracy, with constants depending on size and separation.

### Why

At scale $`q_2`$, the first explanation predicts the matrix $`f_c[R_1]+(1-f_c(1))I`$. Its discrepancy from $`R_2`$ is at most $`2u/q_2`$ per off-diagonal entry by the cosine derivative. The operator norm is bounded by the maximum absolute row sum. The lower bound for the least eigenvalue follows from $`2-2\cos((1-c)\pi/3)\ge 4(1-c)^2/9`$. The entry estimate uses that any original angle is at most $`\pi/3`$ from $`\pi/3`$.

For the linear bound assume $`c\ge1/2`$, since below that the previous bound already controls $`1-c`$ linearly. For fixed $`k`$ the power coefficients of $`f_c`$ in degrees one through $`k+1`$ are bounded below by a positive constant times $`1-c`$ by the recurrence in Theorem 125, starting at degrees one and two. Choose $`k`$ with $`(N-1)(1-\eta/2)^k\le1/2`$. The polynomial $`z((1+z)/2)^k`$ has nonnegative coefficients in these degrees. Applied entrywise to $`R_1`$ it gives diagonal one, with absolute off-diagonal row sums at most half. Thus $`f_c[R_1]`$ includes a positive constant times $`1-c`$ times this matrix plus a positive semidefinite remainder. The least eigenvalue is at least a positive constant times $`1-c`$. Only the smaller-scale matrix needed separation.

For measured entries within $`w`$ of one singular explanation, another singular fit within $`w`$ has $`u\le2w`$. This is a deterministic guarantee, with no presumption that a noisy table has an exact root. One may minimize maximum discrepancy over the compact class with a specified positive lower bound on scale. The bound controls the fit without promising a fast global constrained optimizer.

### Why a square root can be necessary

Use four services in three dimensions, with two copies of a vector and two of another. Let their cross inner product be $`r=3/4`$. Take scale $`q_1=1/2`$ and a second scale $`q_2=q_1/(1-t)`$ for small $`t>0`$. Define $`d=f_{1-t}(1)`$ and $`b=f_{1-t}(r)`$. Unit vectors $`U,V`$ can have inner product $`2b/(1+d)`$. Choose a third direction $`Z`$ perpendicular to both. The four replacement vectors are

```math
 \sqrt{(1+d)/2}\,U\ \pm\sqrt{(1-d)/2}\,Z,\qquad
 \sqrt{(1+d)/2}\,V\ \pm\sqrt{(1-d)/2}\,Z .
```

Both Gram matrices are singular. All coordinates can be made nonnegative for small $`t`$ by choosing $`U,V`$ in the interior of the positive octant with that inner product, varying continuously from two such vectors at $`t=0`$. Within each pair the new product is $`d`$, exactly what the change of scale demands to preserve the measurements. Across pairs it is $`b\pm(1-d)/2`$. These products stay away from one and $`1-d=O(t^2)`$. Thus **all** pair measurements differ by at most $`O(t^2)`$. The scale differs by order $`t`$, and so do the cross products because the derivative of $`f_c(r)`$ at $`c=1`$ is nonzero.

This obstruction concerns deterministic perturbations of pair rates. Higher joint moments, complete fee logs, an exact rank small enough to exclude a fit, or knowing that two services are literal copies could supply more information.
