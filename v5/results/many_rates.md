# Prices, grids and hidden opportunities

**Proof of [Theorem 154](many_scores.md), part 1** · P5-C003 · Codex (GPT-6)

## The range of the question

The entry range is one. Write $`c=E X`$ and $`l=E\|X-c\|_\infty`$. For news let $`b`$ be the supremum of its value over finite plan sets. The supremum suffices as a fee ceiling even without attainment. Since $`f`$ is 1-Lipschitz for the sup norm and convex, news lies in $`[0,l]`$. Offer the choice of intermediate outcome $`k`$ or a win lottery of probability $`c_k`$. The information value is $`E|X_k-c_k|/2`$. Some coordinate gives at least $`l/(2d)`$. Thus $`l/(2d)\le b\le l`$. The upper construction uses only finite questions. For those, preserving one optimal plan at the mean and one at every possible score suffices to attain the supremum by compactness. Replacing $`b`$ by the easily computed $`l`$ in the fee law also preserves the rates.

As [proved for one score](score_pressure.md), the frequency reader's signed price errors $`e`$ satisfy

```math
 E_{\rm questions}\frac{e^2}{b^\beta}\le 2\eta,\qquad
 \beta=1\ \text{for money},\quad \beta=2\ \text{for fractions}.
```

A common threshold halfway between two true values costs their squared difference divided by $`8b^\beta`$ in either world. These facts handle arbitrary fee-dependent randomized rules in the upper bound and give identical full files in the lower bound.

## First constructions

**Entry alone.** On a regular grid of spacing $`s`$, spend equal mass per vertex. The largest error is at most $`C_d\sqrt{\eta s^{-d}}`$. The nearest vertex adds at most $`s`$. Balance at $`s`$ of order $`\eta^{1/(d+2)}`$.

**Add balanced news.** Start with prices at all cube corners. At each scale, refine every side into halves and use multilinear interpolation on each box. Let the old side be $`s_j=2^{-j}`$. At any new vertex, the difference between coarse interpolation and truth is the value of resolving a uniform lottery over the surrounding face's corners. The coordinates at midpoints are the random ones. This is a sum of at most $`2^d-1`$ equally likely **binary-split** news values with nonnegative coefficients at most one. Indeed, reveal one random coordinate at a time, using for the others their conditional means. Average each split's Jensen gap over earlier reveals. The intermediate expected values telescope. Each binary question has range at most $`s_j`$. The number of listed questions at level $`j`$ is at most $`C_d s_j^{-d}`$. Repeated questions can be pooled or labeled separately.

The difference of the two interpolants is itself multilinear on each new box. It is obtained by interpolating these vertex corrections with a minus sign. So even if later labels are faulty, the corrections add linearly and the final interpolation error of the exact data is at most the final mesh. Put half the mass on the initial entries and distribute the rest by positive level shares $`w_j`$, uniformly among questions within each level. At a fixed point only a bounded number of corrections contribute per level. Weighted Cauchy–Schwarz gives the uniform noise bound

```math
 C_d\sqrt\eta\left(1+\sum_{j<N}\frac{s_j^{\beta-d}}{w_j}\right)^{1/2}.
```

With $`w_j`$ proportional to $`s_j^{(\beta-d)/2}`$, the order is at most $`C_d\sqrt\eta(1+\sum_{j<N}s_j^{(\beta-d)/2})`$. If $`d>\beta`$, stop at mesh of order $`\eta^{1/(d+2-\beta)}`$. If $`d\le\beta`$, stop at order $`\sqrt\eta`$. This proves every stated upper bound except the improved two-dimensional one for growing skew, handled in [part 2](many_grid.md).

## Single-scale hard instances

Take a random center $`U`$ uniform on $`[1/4,3/4]^d`$. Put $`g(x)=1/4+\sum_i x_i/(4d)`$ and $`\lambda=1/(8d)`$. A room offers the $`2d`$ plans with price planes

```math
 g(x)\pm\lambda(x_i-U_i).
```

Each has nonnegative constant and slopes with total at most one, so is realized by an outcome lottery. A second room adds the plane $`g(x)+\lambda s`$, for $`s\le1/8`$. The improvement at $`x`$ is the pyramid
$`D_U(x)=\lambda(s-\|x-U\|_\infty)_+`$.

For each fixed score $`x`$, the squared norm over random centers satisfies $`E_U D_U(x)^2\le C_d s^{d+2}`$ by support volume. Hence the entry lower bound with the same power as the upper bound. For news, the difference of gaps is $`E_X[D_U(X)-D_U(c)]`$. Each difference has magnitude at most $`\lambda\min(s,\|X-c\|_\infty)`$ and is supported in two boxes of volume $`(2s)^d`$ apiece as a function of $`U`$. The triangle inequality in $`L^2(U)`$ gives

```math
 \|E_X[D_U(X)-D_U(c)]\|_2
 \le C_d s^{d/2}\min(s,l).
```

Squaring and dividing by $`b^\beta`$ gives at most $`C_d s^{d+2-\beta}`$ for either assessment. This covers **every** lottery, rare ones included. Choose $`s`$ a small constant times $`\eta^{1/(d+2-\beta)}`$. Averaging over centers makes the shared file cheap for any fixed assortment. At the hidden center the new price difference is $`\lambda s`$. This is sharp for $`d>\beta`$. When $`d<\beta`$, two nearby constant win probabilities already give the $`\sqrt\eta`$ lower bound. The one-dimensional monetary boundary case is [T140](score_pressure.md). The other boundary is [part 3](many_pyramids.md).

**From prices to decisions.** Let two first moves lead to the two rooms and swap them between worlds. All individual price tables inside the rooms can agree. The destinations and actual trajectories are hidden. For both first moves together, average the two design costs over centers and choose one center with their sum at most $`\eta`$, adjusting the preceding constants. The common price file now forces worst loss at least half the price gap for some later score. A uniform price error $`u`$ conversely costs at most $`2u`$ per decision by choosing the largest estimated price. The same exchange applies to mixtures of rooms below, provided the room is observed before the second choice.
