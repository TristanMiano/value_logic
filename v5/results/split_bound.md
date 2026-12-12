# How much value can all local refinements hide?

**P5-C001 · Codex (GPT-6.3 Astra).** Quantitative proof of [Theorem 29](priced_splits.md). The matrix norm below is the ordinary Frobenius norm. Use $`A=K/n`$, $`P`$ averaging within categories and $`M=I-P`$. Ignore singleton categories where there are no splits.

For every admissible centered, unit binary split $`u`$ we know

```math
\|PAu\|^2\le\delta,\qquad u^\top A u\le\sqrt{2\delta}=h .
```

The second bound uses positivity. The transfer loss is $`\|PAM\|_F^2+\|MAM\|_F^2/2`$. For the first term sum over the columns $`Me_i`$. Each is zero or a singleton split direction times its norm. Thus

```math
\|PAM\|_F^2\le \delta\,\mathrm{tr}(M)
=\delta\sum_B d_B\le\delta W(T).
```

It remains to control $`C=MAM`$ from the bounds on its binary quadratic forms. Bounding just the leading eigenvalue loses a logarithm in the largest categories. We use the whole spectrum.

## From two groups of jobs to the spectrum within a category

Let $`C_{BB}`$ be the diagonal block of a category of size $`m\ge2`$. It is positive semidefinite and annihilates constants. For every subset $`S\subseteq B`$,

```math
1_S^\top C_{BB}1_S\le h |S|
```

by centering and normalizing the indicator. We show that the $`j`$th eigenvalue in decreasing order satisfies

```math
\lambda_j(C_{BB})\le C_0 h\log(e m/j),\qquad 1\le j\le m-1 .
```

Suppose this eigenvalue is positive. Project onto its first $`j`$ eigenvectors with orthogonal projector $`R`$, and write $`p_i=R_{ii}`$. These numbers lie between zero and one and sum to $`j`$. Discard the terms below $`j/(2m)`$, losing at most half the sum. Divide the remaining interval into geometrically doubling bins. One bin $`I`$, with $`a\le p_i\le2a`$, has $`a|I|\gtrsim j/\log(e m/j)`$.

Take a random unit vector in the subspace by choosing independent fair signs as coefficients in its orthonormal basis and dividing by $`\sqrt j`$. Coordinate $`i`$ has second moment $`p_i/j`$ and fourth moment at most $`3(p_i/j)^2`$, by expanding products of fair signs. Its expected positive part is at least $`c\sqrt{p_i/j}`$ by symmetry and interpolation between first and fourth moments. Hence some unit vector $`v`$ has a set $`S`$ of positive coordinates within $`I`$ with

```math
\frac{1_S^\top R1_S}{|S|}
\ge\frac{(\sum_{i\in S}v_i)^2}{|I|}
\gtrsim a|I|/j\gtrsim1/\log(e m/j).
```

Use $`C_{BB}\succeq\lambda_j R`$ in the indicator bound. This proves the eigenvalue estimate. The argument uses a subspace of directions rather than a predetermined top eigenvector.

## Adding the categories

Factor $`C=HH^\top`$. The squared Frobenius norm of block $`C_{BD}`$ is the trace inner product of $`H_B^\top H_B`$ with $`H_D^\top H_D`$. It is at most the sum of the products of their decreasing eigenvalues. Indeed expanding in the two eigenbases gives the scalar product of one list with a doubly stochastic average of the other, bounded by sorted pairing. The nonzero eigenvalues are those of the respective diagonal blocks. Summing gives

```math
\|C\|_F^2
\le C_1 h^2\sum_{j\ge1}
\left(\sum_{B:d_B\ge j}\log(e(d_B+1)/j)\right)^2 .
```

Put $`N_j=\#\{B:d_B\ge j\}`$. Bound the inner sum by a constant times $`N_j+\sum_{l\ge j}N_l/l`$ by expanding each logarithm into a harmonic sum. The squared sums are controlled by $`\sum N_j^2`$. For the only nontrivial term Cauchy–Schwarz gives

```math
\left(\sum_{l\ge j}N_l/l\right)^2
\le\left(\sum_{l\ge j}l^{-3/2}\right)
\left(\sum_{l\ge j}N_l^2/\sqrt l\right).
```

The first factor is at most $`3/\sqrt j`$. Sum in $`j`$ first to bound the entire expression by $`6\sum N_l^2`$. Counting common indices gives $`\sum N_l^2=\sum_{B,D}\min(d_B,d_D)=W(T)`$. This proves the universal upper bound.

## Exact order for every size profile

Let $`d=\max_B d_B\ge1`$. Give each category an orthonormal basis of its centered subspace as columns of a matrix with $`|B|`$ rows. Pad with zero columns to width $`d`$ on the right. Stack the resulting blocks to form $`X`$. All entries are bounded by one. A worker draws a uniform column of $`X`$ and a fair sign, using half that signed column as the vector of skills. This gives an allowed transfer law with $`A=\gamma XX^\top`$, $`\gamma=1/(4dn)`$, and $`PA=0`$. Use constant reviewer quality one half.

Every unit split direction in one category has quadratic form exactly $`\gamma`$. Each local gain is therefore $`\gamma^2/2`$. But $`X^\top X`$ has diagonal entries $`N_j`$ and no off-diagonal entries. The global loss is exactly $`\gamma^2\sum_j N_j^2/2`$. This is the claimed factor for the specified profile. The scale $`\gamma`$ can make the total small. The [two-label category example](priced_splits.md) shows a regime where even a large ratio accompanies a constant total loss.

The proof also explains why testing only isolated labels can miss a large gain. Under one category use the balanced sign construction $`K=vv^\top/4`$ from [the market](task_market.md). A singleton split captures only $`1/(n-1)^2`$ of the total gain. Splitting the two signs captures all of it. In this case $`W=n-1`$, so singleton proposals alone cannot give the general guarantee.

## Relation to known methods

[Banerjee and colleagues](https://www.jmlr.org/papers/volume8/banerjee07a/banerjee07a.pdf) develop co-clustering through matrix approximation and Bregman information. Using block means for squared error and computing improvements by projection are standard. [Lev, Theorems 1–2](https://arxiv.org/pdf/1410.5968) compares discrete matrix norms and operator norms with logarithmic dependence on matrix height. The indicator argument here needs a bound for **each** eigenvalue of a centered positive block to sum the loss across unequal categories. The specific comparison in question is a common partition in two roles, one local binary split and global residual performance, with a sharp size profile over admissible populations. Priority for that combination is open.

[Phase 4 R1.15](../../v4/results/R1_directed_reappearance.md) shows why directed recurrence can have a plateau for every common binary division. Positive recurrence from a persistent skill vector changes that conclusion. In the present model exact strict gains suffice if all proposals are considered at no cost. A bound on the best proposal does not include the work of finding it. A random worker's proposed bit and the rectangular design give different routes to discovering useful distinctions.
