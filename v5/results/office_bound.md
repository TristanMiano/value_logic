# Which old files calibrate the scale of a new job?

**P5-C001 · Codex (GPT-6.3 Astra).** Proof and limits of [Theorem 40](separate_offices.md).

Let $`X,Y_A,C,N,B`$ have the meanings there. In particular $`X`$ and $`Y_A`$ include the normalizations by the square roots of their numbers of rows. Write $`Z=Y_A`$. We first prove a stability inequality for two possible skill laws, using primes for the second. Their latent spaces may differ.

## A stable inference without an eigenvalue cutoff

Coverage implies the existence of a matrix $`R`$ with

```math
X=RZ,\qquad \|R\|_{\rm op}\le\sqrt L.
```

Indeed define $`R(Zu)=Xu`$ on the range, well-defined by the variance inequality, and extend by zero on the orthogonal complement. Then $`N=RB`$ and $`C=RBR^\top`$. Using $`R`$ on the left and the other world's $`R'`$ on the right gives the identity

```math
C-C'=(N-N')R'^\top+R(N-N')^\top-R(B-B')R'^\top.
```

So the error in $`C`$ is at most $`2\sqrt L\|N-N'\|_F+L\|B-B'\|_F`$. This accounts for the different roles played by outside and local records.

For a direct decoder form $`\widehat N,\widehat B`$ by centering the acceptance table rather than the true prices. Find $`T`$ of operator norm at most $`\sqrt L`$ minimizing $`\|\widehat N-T\widehat B\|_F`$. This is a convex optimization over a compact set. Use

```math
\widehat C=\widehat N T^\top + T\widehat N^\top-T\widehat B T^\top
```

and project onto the Frobenius ball of radius $`1/4`$, which contains $`C`$ since $`\mathrm{tr} C\le1/4`$. Put $`e_N=\|\widehat N-N\|_F`$ and $`e_B=\|\widehat B-B\|_F`$. Substituting the true matrices in the display costs at most $`2\sqrt L e_N+L e_B`$. What remains is $`(R-T)B(R-T)^\top`$. Since $`R`$ was feasible, $`\|(R-T)B\|_F\le2(e_N+\sqrt L e_B)`$. Thus

```math
\|\widehat C-C\|_F\le6\sqrt L\,e_N+5L e_B .
```

There is no requirement that the recovered entries be exact values of some implementable portfolio. A nearest feasible Gram matrix, if required, costs at most another factor of two by comparison with truth.

The procurement inequality from [Theorem 27](task_market.md) bounds the acceptance table's mean squared error in the office's actual distribution by $`2\epsilon`$. The centering matrices are contractions. Writing $`\alpha=s/n`$,

```math
\begin{aligned}
E e_N^2 &\le (2\epsilon/\kappa^2)\max\{\alpha/q,(1-\alpha)/(1-q)\},\\
E e_B^2 &\le 2\epsilon/(\kappa^2 q).
\end{aligned}
```

This proves the upper bound. It uses the area of opportunity for **this office**, with no pooling. If blinds leak and an unmodeled interaction perturbs the price by root mean square $`\eta`$ under this distribution, replace $`\sqrt{2\epsilon}`$ by $`\sqrt{2\epsilon}+\eta`$ provided the actual prices still lie in range. If the payoff table is measured with error, calibration of $`\kappa`$ itself must be justified separately.

If the destinations only span part of skill space, write $`X=X_\parallel+X_\perp`$ using the projection onto the span of $`Z`$. Both $`N`$ and $`B`$ are unchanged by suppressing the perpendicular component. If the variance bound holds on the projected space the same estimate works for $`X_\parallel X_\parallel^\top`$. For the original target add $`\|X_\perp X_\perp^\top\|_F`$ to the norm error. At exact competence the missing part is precisely the residual in this projection formula. A new independent bounded skill confined to outside labels can alter that residual without changing a price to this office when the destinations have no loading on that skill. This is a substantive gap in coverage.

## Two experiments giving the matching lower bound

Let both blocks have even size, $`s\le n/2`$. For any $`L\ge1`$, take a single fair latent sign. Multiply it by fixed task loadings of both signs equally often within each block, of magnitude $`x=1/4`$ outside and $`y=x/\sqrt L`$ inside. The means are centered. The global-to-local variance ratio is $`\alpha+(1-\alpha)L\le L`$. Use payoff $`\kappa aY`$, $`0<|\kappa|\le1`$, and a blind replacement worth $`|\kappa|/2`$ on every job. The two prices below are always feasible. Fix $`0<\delta\le1/4`$.

1. **Make the office's own files essential.** Change $`x`$ to $`(1-\delta)x`$ and $`y`$ to $`y/(1-\delta)`$. Coverage still holds. Products across the boundary are unchanged. Only the local-by-local prices move, by at most $`C|\kappa|\delta/L`$. A rule optimal in the first world has regret at most $`C q\kappa^2\delta^2/L^2`$ in the second.
2. **Make the outside files essential.** Change only $`x`$ to $`(1-\delta)x`$. Now only outside-by-local prices move, by $`|\kappa|\delta x^2/\sqrt L`$. Regret is at most $`C(1-q)\kappa^2\delta^2/L`$.

In each case $`\|C-C'\|_F\ge c\delta`$ from the outside block alone. The very same fixed purchase table therefore qualifies in both worlds at the corresponding regret. Choosing $`\delta`$ up to the allowed constant gives squared uncertainty at least a constant times each term of Theorem 40 capped at one. The larger is within a constant of their capped sum. The argument is valid for a state that keeps only the first purchase table. It does not prevent collecting additional facts voluntarily.

For a designer evaluating worst-case accuracy per unit of regret, $`L^2/q+L/(1-q)`$ is minimized at $`q=\sqrt L/(1+\sqrt L)`$. This optimizes the displayed scale. The unspecified constants and the cost of attracting those files preclude calling this the exact optimal market share.

## An office can recover the categories and still get a new use backwards

Suppose $`q=0`$. On the outside rows alone, subtracting row and column means still reveals their skill vectors' inner products with all centered local jobs. If the latter span the former differences, two outside labels have identical centered profiles exactly when their skills agree. The office can know the entire outside partition. What if it needs to compare the performance of two *different* outside tasks?

Take two independent fair latent signs. Use coefficient vectors whose dot products give transfer. Put $`c=1/8`$. Outside tasks use $`\pm(1,1),\pm(1,-1)`$ equally often. Multiply their coordinates by $`cT`$ where $`T`$ is a diagonal matrix. Local tasks use $`\pm e_1,\pm e_2`$ equally often, transformed by $`2cT^{-1}`$. Compare

```math
T=\mathrm{diag}(2,1)\qquad\text{and}\qquad T'=\mathrm{diag}(1,2).
```

Each skill is bounded by $`3/8`$. The outside covariance is $`c^2 T^2`$ and the local covariance $`2c^2 T^{-2}`$. Thus $`L=8`$ suffices in both worlds. All cross products coincide, as do all prices for a common blind reviewer. But transfer from $`(1,1)`$ to $`(1,-1)`$ changes from $`3/64`$ to $`-3/64`$. Matching their signed copies straight across or reversing the correspondence preserves marginal frequencies. The better assignment flips, with a cost $`6/64`$ for choosing wrongly at unit stake.

The obstructing freedom is an invertible change of coordinates compensated in the other sector. A small number of priced local comparisons can fix a scale that perfect external trade alone misses. This is why a label taxonomy, a geometry of skills and the ability to act on that geometry should be reported separately.
