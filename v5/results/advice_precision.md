# How much of the original forecast must every competent buyer retain?

**P5-C001 · Codex (GPT-6.3 Astra).** Quantitative form of [Theorem 10](demand_from_advice.md). [The receipts available to another person](keeping_fees.md) · [Larger markets](forecast_law.md)

If a purchasing office is within one part in a hundred thousand of the best achievable earnings, can its knowledge of demand still be several percentage points off? Yes. An original estimate can move appreciably while changing the best judgment on only a small interval of costs, by only a small amount there. The product of three losses in sensitivity gives a sharp cube root.

## No requirement to report beliefs

Use the forecast-purchase model. Draw an exposure $`u`$ from a known distribution $`\pi`$, a relative cost $`s`$ uniformly in $`[-1,1]`$ and a fee $`f`$ uniformly in $`[0,1/2]`$, independently. Allow any initial information, training and private computation. Before seeing the job the office has a state $`M`$. Everything it can use about the environment for this purchase must be in that state. This includes private parameters and access to external records if those are allowed. The service's signal arrives only after purchase, and settlement uses the qualified dispatcher in [the model](demand_from_advice.md). The office may randomize, with new coins independent of the environment.

The competence loss $`\epsilon`$ is the expected excess expenditure and missed net gains relative to the best-informed purchaser, conditional on the actual environment $`\mu`$ and averaged over $`M`$ and the job. If the rule takes a different action from the optimum it loses exactly $`|G_\mu(u,s)-f|`$. No part of its score rewards explaining demand.

From each state use the known rule to form

```math
B_M(u,s)=\int_0^{1/2}\Pr(\text{buy}\mid M,u,s,f)\,df.
```

For fixed $`u,s,M`$ this is the width of the interval the buyer could accept if offers were sorted from cheapest to dearest. Among decisions with that same mass, accepting the cheapest maximizes payoff. Its regret relative to the optimum is exactly $`(B_M-G_\mu)^2`$ by integrating over the interval of disagreement at density two. Hence, writing $`\|\cdot\|`$ for the norm in $`L^2(\pi(du)\,ds/2)`$,

```math
E\|B_M-G_\mu\|^2\le\epsilon .
```

This works for rules with erratic acceptance as the price rises. Fit a feasible law $`\nu_M`$ of posteriors minimizing $`\|G_\nu-B_M\|`$. One exists by compactness of probability laws on the closed simplex and continuity of the integrals. Arbitrarily accurate finite-net fits suffice with vanishing slack. The fit uses no true probabilities. It gives

```math
E\|G_{\nu_M}-G_\mu\|^2\le4\epsilon.
```

This decoder demonstrates what is present up to changes of representation. Efficient computation or the ability to reset a real agent to a particular state is a further issue.

## Size of the recovery

Work in Euclidean coordinates on the $`d`$-dimensional span of changes in the site probabilities. Exposures are bounded and scaled as in Theorem 10. Assume the $`r`$-th largest eigenvalue of the covariance of the forecast is at least $`\lambda\gt0`$. Write $`\Pi_W`$ for orthogonal projection onto a subspace $`W`$ and define

```math
C_\pi(r)=
\min_{\|v\|_2=1,\ \dim W=r}
\int |u\cdot v|^3\|\Pi_W u\|_2^4\,d\pi(u).
```

For finitely many jobs this is positive exactly under Theorem 10's span condition. Vanishing would put all jobs either perpendicular to $`W`$ or perpendicular to $`v`$, precisely a forbidden deletion. The minimum is attained by compactness. The same test holds on the support of any bounded distribution. A rare or almost redundant job can make the constant small even when exact recovery works.

**Theorem 11.** For $`C_\pi(r)>0`$, the mean $`\widehat m`$ of the fitted law satisfies

```math
E\|\widehat m-m\|_2^3
\le \frac{16384\,\epsilon}{5\,\lambda^2 C_\pi(r)} .
```

Consequently the mean distance is at most the cube root of this bound. The power of $`\epsilon`$ cannot be improved in general, even for a strong service and an office able to evaluate every offered price. Two independently implemented, increasingly competent purchasers with their own sufficient markets can recover the same frequency vector. Their expected disagreement between decoded vectors is at most the sum of their two bounds. No shared representation or common assigned terminal objective is required. They must concern the same underlying frequencies, and each must face adequately informative advice.

*Proof.* In one direction let $`X=u\cdot P`$, $`a=E X`$, $`b=u\cdot m_\nu`$, $`h=|a-b|`$. The difference of the two curves is zero outside $`[-1,1]`$. For $`h>0`$ use the compactly supported function

```math
\phi(s)=\big(1-((s-a)/h)^2\big)_+^2.
```

It is continuously differentiable, equals one at $`a`$, vanishes at $`b`$ and has $`\int(\phi'')^2 ds=128/(5h^3)`$ by integrating the square of $`-4+12x^2`$ on the unit interval and its reflection, then rescaling. Twice integrating a call payoff gives $`\int(x-s)_+\phi''(s)\,ds=\phi(x)`$. Thus

```math
\int(G_\nu-G_\mu)(u,s)\phi''(s)\,ds
=E_\nu\phi(u\cdot P)+E_\mu[1-\phi(X)]
\ge \mathrm{Var}_\mu(X)/4 .
```

Indeed $`|X-a|,h\le2`$, so $`1-\phi(X)\ge(X-a)^2/4`$. Cauchy–Schwarz gives

```math
\int(G_\nu-G_\mu)^2(u,s)\,\frac{ds}{2}
\ge \frac5{4096}\, h^3 \mathrm{Var}_\mu(X)^2 .
```

It holds trivially at $`h=0`$. Use the span of the leading $`r`$ eigenvectors as $`W`$, and the direction of the mean difference as $`v`$ when nonzero. Integrate the last inequality using $`\mathrm{Var}(X)\ge\lambda\|\Pi_W u\|_2^2`$. Apply the fit bound to finish. The same argument works against any alternative law, even one with weaker advice than the true law.

For example, if $`u`$ is uniform on the unit sphere, a positive lower bound on $`C_\pi(r)`$ is

```math
\left(\frac{r\, E|u_1|^{3/2}}{d+3/2}\right)^2 .
```

Apply Jensen to the square of $`|u\cdot v|^{3/2}\|\Pi_Wu\|^2`$. Conditional on the first coordinate along $`v`$, the rest is uniform on its sphere. The second moment in each perpendicular direction weighted by $`|u_1|^p`$ is $`E|u_1|^p/(d+p)`$, and the weighted moment along $`v`$ is $`(1+p)`$ times as large. These follow by integrating the beta density of $`u_1^2`$ for $`d>1`$. The one-dimensional case is immediate. This provides a concrete scale for random portfolios. The numerical constants in the general bound are conservative.

## Two worlds at the limit

Use a centered coordinate system with room for all the following posteriors. Let $`F`$ be a centered nonconstant distribution spanning an $`r`$-plane, let $`v`$ be a unit vector in that plane, $`0\lt\alpha\le1/2`$, and take a small $`h>0`$. Consider

```math
\mu_0=\alpha F+(1-\alpha)\delta_0,\qquad
\mu_1=\alpha F+(1-\alpha)\delta_{hv/(1-\alpha)} .
```

The means are 0 and $`hv`$. Both retain at least $`\alpha`$ times the covariance of $`F`$. Write $`x=h\,u\cdot v`$. The difference in willingness to pay is

```math
G_1-G_0=(1-\alpha)(x/(1-\alpha)-s)_+
+\alpha(-s)_+-(x-s)_+ .
```

This is a triangular bump from 0 to $`x/(1-\alpha)`$ with height $`\alpha|x|`$ at $`x`$, reflected for negative $`x`$. It is zero on every other relative cost, however big the service's common gains there. Consequently

```math
\|G_1-G_0\|^2=
\frac{\alpha^2 h^3}{6(1-\alpha)}
\int |u\cdot v|^3\,d\pi(u).
```

The single policy optimal for world 0 has exactly this loss in world 1 and none in world 0. The same stored state cannot identify both means more accurately than $`h/2`$ in worst-case expected distance. This shows the power of competence and, for fixed directions and fixed $`F`$, the need for a strength factor of order $`\lambda^2`$ in the cubic inequality.

In one dimension let the physical coordinate be the difference of two site probabilities, $`F`$ equally at $`\pm.8`$, $`\alpha=.25`$, $`h=.09`$, $`u=1`$. The first site's probability moves from .500 to .545. The purchase rule can stay unchanged at mean regret just **.000010125**. This is a practical limitation of inferring a baseline from decisions about improvements. Directly naming the better site at random relative costs would instead lose $`h^2/4`$ under the same shift. With forced commitment to an identical dispatch regardless of the adviser, the advice premium vanishes and its pricing teaches nothing.

**Assumptions that can be weakened.** Offer densities bounded below by a fraction of the reference density multiply the error bound by the inverse fraction. Thus a little random price variation suffices in the high-competence limit. A permanent hole around every fee where these worlds disagree can remove the signal entirely. If $`\lambda`$ or $`C_\pi(r)`$ shrinks with competence the quantitative comparison, rather than rank or coverage alone, decides what this proof forces. The result concerns demand under the same process. A change in whether dispatch causes demand is a different causal question.
