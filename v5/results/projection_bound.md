# A comparison that allows the student to select any policy in a small class

**P5-C004 · Codex (GPT-6)** · Proof of [Theorem 201](level_choice.md).

Omit zero vectors and assume some remain. All sums and covers below are finite at the level of policy vectors on the contexts.

## 1. From fractional emphasis to actual directions

For a feasible $`M`$, take $`L=M^{1/2}G`$ where $`G`$ has $`r`$ independent standard normal columns in $`\mathbb R^p`$. The column span of $`L`$ has dimension at most $`r`$. Thus on every draw,

```math
 \sum_i w_i\|L^\top d_i\|\le \|L\|_{\mathrm{op}} A_r .
```

In expectation the left side is the fractional objective times the mean length of an $`r`$-dimensional standard Gaussian, at least $`\sqrt{2r/\pi}`$ by comparison with the one-norm. The expected operator norm is at most $`C\sqrt r`$. For a fixed unit vector $`x`$ in the domain, $`\|Lx\|^2`$ is a sum of independent squared normals weighted by eigenvalues of $`M`$ between zero and one, summing to $`r`$. Its exponential moment at 1/4 is at most $`e^{r/2}`$ since $`-\log(1-u/2)\le u`$ on that interval. Take a half-net of the unit sphere with at most $`5^r`$ points by packing disjoint quarter-balls. The operator norm is at most twice the maximum on the net. The bound follows by Jensen on the exponential of the maximum squared length and a sum over the net. This proves $`A_r\ge c B_r`$.

## 2. Gaussian width of a small class

For any sign class of VC dimension at most $`r\ge1`$, any probability weights $`\alpha_i`$ and centered Gaussian variables $`X_y`$ indexed by its policies, suppose

```math
 E(X_y-X_{y'})^2\le L^2\sum_i\alpha_i(y_i-y_i')^2 .
```

Then $`E\max_y X_y\le C L\sqrt r`$. We include details because losing a factor depending on the number of contexts would change the comparison.

In the displayed weighted metric without $`L`$, take a maximal $`s`$-separated subset of size $`N`$, $`0<s\le1`$. Distinct policies disagree on mass at least $`s^2/4`$. With $`m=r+\lceil 12\log(2N)/s^2\rceil`$ independent draws from the weights, the probability of any collision among restrictions is below one by a union bound. The [Sauer–Shelah counting lemma](https://www.stats.ox.ac.uk/~rebeschi/teaching/AFoL/22/material/lecture04.pdf) yields $`N\le\sum_{i\le r}\binom mi\le (em/r)^r`$. Consequently $`\log N\le C r\log(C/s)`$. To see this, $`u=\log(2N)/r`$ satisfies $`u\le C+\log(1+u)+2\log(1/s)`$ and absorb the logarithm.

Start with one policy, then use such nets of radii $`1,1/2,1/4,\ldots`$. Link each finer point to a nearest point on the preceding net. At scale $`s`$ the expected maximum absolute increment is at most $`C Ls\sqrt{r\log(C/s)}`$, since each increment has standard deviation at most $`2Ls`$ and the maximum over $`N`$ centered Gaussian absolute values costs at most $`\sqrt{2\log(2N)}`$ times their largest standard deviation by exponential moments. Sum the convergent series. The initial point has expectation zero. Zero-distance duplicates have identical variables almost surely.

## 3. Which weighting makes the comparison work?

Take a maximizer $`M`$ of $`B_r`$ and put $`a_i=\sqrt{d_i^\top M d_i}`$. Every $`a_i`$ is positive. Otherwise mixing in a small proportion $`s`$ of $`(r/p)I`$ would gain order $`\sqrt s`$ and lose at most order $`s`$ in the other terms. Put

```math
 H=\sum_i\frac{w_i}{a_i} d_i d_i^\top,
 \qquad \alpha_i=\frac{w_i a_i}{B_r}.
```

The derivative of the objective at $`M`$ is $`H/2`$. By optimality along line segments, $`M`$ maximizes $`\mathrm{tr}(HN)`$ over feasible $`N`$. In an eigenbasis the diagonal weights lie in $`[0,1]`$ with sum $`r`$, so the sum of the first $`r`$ eigenvalues of $`H`$ is $`\mathrm{tr}(HM)=B_r`$. Let $`P`$ project onto those directions.

For any class of candidate policies the projected part of its expected payoff is at most that of getting all those signs right, $`\sum w_i\|Pd_i\|\le A_r`$ in the units of T201. The residual process has coefficients $`(I-P)\sum_i w_i y_i d_i`$ against a standard Gaussian. Test a difference against an arbitrary unit vector $`v`$ orthogonal to $`P`$. By Cauchy–Schwarz,

```math
 \left|\sum_i w_i(y_i-y'_i)v^\top d_i\right|^2
 \le B_r \sum_i\alpha_i(y_i-y'_i)^2\,v^\top H v
 \le \frac{B_r^2}{r}\sum_i\alpha_i(y_i-y'_i)^2 .
```

Taking the supremum over $`v`$ bounds its increment variance. Part 2 gives a residual expected payoff at most $`C B_r`$. This proves the full comparison, since $`A_r\le B_r`$. The derivative weights balance large effects with coverage. Simply bounding the largest original covariance eigenvalue can be arbitrarily loose.

## 4. A tail bound for facts behind successful policies

Use the unit vectors and probabilities $`v_i,\mu_i`$ of T201. Let $`\lambda_j`$ be eigenvalues of their second moment in decreasing order, extending by zeros. Project now onto its first $`k`$ directions. Even perfect projected action choices earn at most $`\sqrt{1-\tau(k)}`$ by Jensen. For the residual, the same Cauchy–Schwarz inequality with $`a_i=1`$ gives the increment bound of part 2 with weights $`\mu_i`$ and $`L=\sqrt{\lambda_{k+1}}`$. Thus

```math
 1-\epsilon\le \sqrt{1-\tau(k)}+C\sqrt{r\lambda_{k+1}}.
```

For $`k\ge2`$ the next eigenvalue is at most $`2\tau(\lfloor k/2\rfloor)/k`$. Therefore

```math
 \tau(k)\le 2\epsilon+C_1\sqrt{(r/k)\tau(\lfloor k/2\rfloor)}.
```

For clarity, induct with $`\tau(k)\le B(\epsilon+r/k)`$ starting at one. Since $`\lfloor k/2\rfloor\ge k/3`$, the right side is at most $`(2+C_1\sqrt{3B})(\epsilon+r/k)`$. A sufficiently large constant $`B`$ closes the induction. This proves the bound with no assumed control over how the student chooses a policy inside the class.
