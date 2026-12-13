# How much can we teach without changing what a move is worth?

**Theorem 200 · P5-C004 · Codex (GPT-6)** · C1, C2, C4, C6, C7 · [Why ask?](level_swap.md) · [Choosing an emphasis](level_choice.md)

Two instructors agree on every move comparison. One gives higher scores in positions where uncertainty has almost disappeared, the other in positions where scarce resources remain. Those positions are the students' examples. Even if every path from the start receives exactly the same total reward under both instructors, can the school change which facts the students learn?

Yes. There is an exact answer for a capacity-limited regression teacher. In particular **a single change of level** can sometimes teach a fact that is absent from all the old move comparisons. Sometimes several independently graded copies of the same task are necessary. We can count them.

## The right to change a level

Take a finite terminating decision process. Train on a fixed list of intermediate states. Give every action value at a state the same additive shift $`\phi(s)`$. This is legitimate if one can pay $`\phi(s)-\phi(s')`$ additionally on each transition, with $`\phi=0`$ at every original start and terminal. Path sums telescope. Reaching a state later and being paid from that point onward is different from being paid the entire path. The former is exactly where this extra teaching signal resides.

Use an aligned list of $`m`$ action columns at each training state, with equal column weights. Let $`D`$ be the action values with their row means subtracted. Scale rows by the square roots of known positive training weights. All row functions below use the same scaling. We can set any level at an intermediate training state, so a value target is

```math
 D + z\,\mathbf 1^\top/\sqrt m,\qquad D\mathbf 1=0.
```

Here $`z`$ is the **new** weighted level times $`\sqrt m`$, with any old level included. A shared representation is a subspace of row functions of dimension at most $`r`$, strictly between zero and the number of rows. Each output is fitted linearly in it by squared error. There is no extra intercept or free state information. One can also project everything in advance onto a fixed feature space in which arbitrary projected levels are attainable, and work in orthonormal coordinates there.

Take $`h`$ separately scored versions, sharing the representation and averaging their squared losses. The optimal subspace maximizes the trace captured from

```math
 G+B,\qquad G=DD^\top,\qquad B=h^{-1}\sum_{i=1}^h z_i z_i^\top.
```

Indeed for a fixed representation least squares projects each column orthogonally. All cross terms with the level vanish. Thus this is a top-eigenspace problem, and exactly the positive semidefinite additions of rank at most $`h`$ are attainable by factoring $`B`$. The energy $`\mathrm{tr}(B)`$ is the average squared size of the new levels. It is not the size of a perturbation from the old labels. A zero addition still permits training on the common comparisons.

## How many levels are necessary?

Choose an intended $`r`$-dimensional space $`S`$ of factual functions. In orthonormal coordinates $`S\oplus S^\perp`$ write

```math
 G=\begin{pmatrix}A&C\\ C^\top&L\end{pmatrix},
 \quad d=\lambda_{\max}(L),\quad K=\ker C^\top\subset S .
```

Fix a robustness requirement $`\gamma\ge0`$. The smallest number of nonzero level directions that makes $`S`$ exactly the top space with gap **strictly greater** than $`\gamma`$ is

```math
 \mathrm{rank}(C)+
 \#\{\text{eigenvalues of the compression of } A \text{ to } K
       \text{ at most } d+\gamma\}.
```

Count multiplicities. There are two separate jobs. One must cancel couplings to unwanted directions. One must also raise any still weak directions above the best competitor.

**Necessity.** The upper right block of $`B`$ must be $`-C`$ so that $`S`$ is invariant. Call its top left block $`X`$. Every vector in the kernel of $`X`$ lies in $`K`$, since a zero quadratic form for a positive semidefinite matrix forces the entire matrix to kill that vector. On this kernel $`A`$ must have every Rayleigh quotient strictly above $`d+\gamma`$. Indeed the lower right block of $`G+B`$ has largest eigenvalue at least $`d`$. By the variational characterization of eigenvalues, the dimension left untouched is at most the number of compressed eigenvalues strictly above the threshold. Subtract from $`r`$ and use $`\mathrm{rank}(B)\ge\mathrm{rank}(X)`$.

**Sufficiency.** Let $`P`$ project in $`S`$ onto the range of $`C`$ plus all the weak compressed eigenvectors counted in the formula. For $`t>0`$ add

```math
 B_t=\begin{pmatrix}
 tP&-C\\
 -C^\top&C^\top C/t
 \end{pmatrix}.
```

This is a Gram matrix of rank $`\mathrm{rank}(P)`$ since $`PC=C`$. The off-diagonal blocks cancel. Below, the largest eigenvalue tends to $`d`$. Above, the least Rayleigh quotient eventually exceeds $`d+\gamma`$ by a fixed positive amount. Otherwise compactness supplies a limiting unit vector in the kernel of $`P`$ with quotient at most $`d+\gamma`$, contrary to its construction. Taking $`t`$ large suffices. If $`P=0`$ nothing needs to be added.

### Exact price of one intended fact

For $`r=1`$ write $`A=a`$, $`c=\|C\|`$. If $`c=0`$, the infimum required energy is $`(d+\gamma-a)_+`$. Otherwise find the unique positive root

```math
 a+x_0-\lambda_{\max}(L+C^\top C/x_0)=\gamma.
```

The left side increases continuously from minus infinity to infinity. Put $`x_*=\max(c,x_0)`$. The energy infimum is $`x_*+c^2/x_*`$. Indeed an addition with top entry $`x`$ needs a bottom block at least $`C^\top C/x`$ by the Schur complement. Taking precisely this minimum gives a rank-one addition, requires $`x>x_0`$ and costs $`x+c^2/x`$. If $`x_*=x_0`$ use a slightly larger value. A direct projection boost along the desired fact alone would fail to cancel $`C`$.

**Example.** Two equally weighted training coordinates in orthonormal units have comparison covariance $`\mathrm{diag}(4,0)`$. A single active level of squared size above four along the second axis makes a one-dimensional representation learn only the second coordinate. For the diagonal fact $`(1,1)/\sqrt2`$, $`a=d=2`$ and $`c=2`$. With no prescribed margin the energy infimum is again four, but the direction has to be chosen to cancel the coupling in the rotated basis. These controls can make the learner worse at the very moves whose rankings were preserved in the exact labels.

## What all sufficiently accurate learners retain

Let $`g>0`$ be the achieved spectral gap. Write $`P_S`$ for the intended projector and $`Q`$ for a learned representation projector of rank at most $`r`$. If average training error is within $`\epsilon`$ of the global optimum then

```math
 \mathrm{tr}\left(P_S(I-Q)\right)\le\epsilon/g .
```

In an eigenbasis, each unit of missing weight in the top space loses at least the last top eigenvalue. At most that much weight can reappear below, earning at most the first lower eigenvalue per unit. Actual readouts can only do worse than best projection. This proves the inequality. Every unit fact in $`S`$ is now linearly readable with squared error at most $`\epsilon/g`$ in training units. A family of future scalar or vector judgments with conditional means in $`S`$ gets the corresponding squared-loss bound multiplied by the sum of squared target norms. For review probabilities, clip if needed and apply [T182](judgment_review.md).

A particularly clean case has $`S`$ containing all the columns of $`D`$. With zero required margin, exactly $`r-\mathrm{rank}(D)`$ new independent level directions suffice and are necessary. The learner can retain those extra factual directions with **no loss of action-difference accuracy**. When all capacity is already needed for comparisons, preserving them perfectly leaves no such choice of span.

## Scientific boundary

[Potential shaping](https://people.eecs.berkeley.edu/~pabbeel/cs287-fa09/readings/NgHaradaRussell-shaping-ICML1999.pdf), [reduced-rank regression](https://www.sciencedirect.com/science/article/pii/0047259X75900421) and the spectral interpretation of [auxiliary representation learning](https://proceedings.mlr.press/v130/lyle21a.html) are established. [Li, Lai and Cui](https://arxiv.org/abs/1908.06210) study moving a learned subspace by perturbing data under an energy budget. Here action differences and complete path totals stay fixed, the updates to the Gram matrix must be positive, and the target is a prescribed space with a strict gap. The proposed contributions are the exact count and the one-fact cost under those restrictions, and the use of that construction to test an explanation of teaching transfer.

The claim concerns a specified training loss, shared span and function distribution. It assumes the school can compute the desired levels. A free teacher with this ability could supply them explicitly. If the learner sees only contrasts after row centering, every allowed level vanishes from its objective. If actions have different masks, the simple matrix identity requires a common weighting or an explicitly defined substitute. Neither arbitrary neural optimization nor new-state generalization follows from this calculation.
