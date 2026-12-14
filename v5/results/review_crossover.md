# How long until the work of reviewing pays off?

**P5-C005 · Codex (GPT-6) · T300 · a local prediction and a finite check.** [Market](buy_learning.md) · [Lifetime prices](next_reading.md) · [Forecast](../notebook/P5-C005/marker_plan.md).

## A prediction from one-case properties

The two populations have rates $`0,h`$, initially equally likely. An extra use for information can **increase** the immediate cost of uncertainty. Whether the resulting learning pays for that increase depends on the decision horizon. Three local quantities predict the whole curve on horizons $`T=O(h^{-2})`$. Measure at the **midpoint** $`x=h/2`$:

* $`K=W''(x)`$, how costly it is to miss a change of rate
* $`q=q(x)`$, the ordinary demand for a reading even without any future benefit
* $`I=\sum_y p'_y(x)^2/p_y(x)`$, information in one paid reading, with $`p_y`$ its law.

Set $`\lambda=qI`$ and, for $`N`$ standard normal, put

```math
F(s)=\log 2-E\log(1+\exp(-s/2-\sqrt s\,N)).
```

**T300.** Least expected regret at even odds is

```math
R_T(1/2)=
\frac{K}{\lambda}\,F(\lambda T h^2)+O(T h^4),
\qquad
\left.\frac{K}{\lambda}F(\lambda T h^2)\right|_{\lambda=0}
=\frac{K T h^2}{8}.
```

The constant can depend on an upper bound for $`Th^2`$. The statement holds for the noisy market with noise bounded away from zero. More generally the same proof covers finite marker laws affine in the local parameter and uniformly positive, with bounded slopes, the same marker on every purchase and no other feedback, and affine joint earnings for each decision plan. Require iid offers independent of the rate and smooth optimized $`W`$ and myopic $`q`$ with bounded derivatives through order four near the interval. Conditional on the other prices, the fee has bounded density and enters additively. This is a result about small splits. The policy may learn and adapt arbitrarily.

For the review market use the limiting inputs at zero from [T298](next_reading.md), and compare a neutral task replacing the same fixed share $`\alpha>0`$. The latter has zero limiting $`\lambda`$ and curvature $`1-\alpha`$. There is a unique positive scaled crossing

```math
\frac{8 F(s_*)}{s_*}=\frac{1-\alpha}{K},\qquad
T_*\sim\frac{s_*}{q(0) I(0) h^2}.
```

Here the first reversal of the optimal cumulative risks converges to this scaled time. Indeed $`F'(s)`$ equals half the expected posterior variance of an equiprobable binary input whose log likelihood ratio conditional on the upper type is $`s/2+\sqrt s N`$. Differentiate and integrate by parts in the Gaussian, obtaining half the conditional expectation of the squared probability of the wrong type. Symmetry and conditional expectation give the variance identity. Independent increments strictly reduce that variance in expectation. Thus $`8F(s)/s`$ decreases from one to zero. The uniform error divided by $`Th^2`$ vanishes even before any fixed positive scaled time. In the limit the review role adds uncertainty cost $`K-(1-\alpha)>0`$ but the information it sponsors eventually wins.

### Why midpoint inputs buy an order of accuracy

Let $`w`$ be the posterior and $`v=w(1-w)`$. Write $`P`$ for one paid posterior transition. For a smooth continuation value $`r`$ with bounded derivatives, the current optimal regret including continuation differs from

```math
r+A+q(wh)(P-1)r
```

by $`O(h^4)`$. Indeed the possible bonus $`(1-P)r`$ is $`O(h^2)`$ by the martingale property and bounded $`O(h)`$ steps. Optimizing purchases over the greedy cutoff can improve value by at most a constant times its square by the fee density, even if clipped.

With all coefficients below evaluated at $`x=h/2`$, Taylor expansion gives

```math
\begin{aligned}
A&=h^2 K v/2+h^3 W''' v(w-1/2)/6+O(h^4),\\
q(wh)(P-1)r&=h^2 Lr+h^3 Br+O(h^4),\\
Lr&=\lambda v^2 r''/2,\\
Br&=(q I)'(w-1/2)v^2 r''/2+
q v^3 r'''\sum_y (p'_y)^3/(6p_y^2).
\end{aligned}
```

Indeed a paid displacement on $`y`$ is $`h v p'_y/p_y(wh)`$. In $`B`$ the prime on $`q I`$ differentiates the product in the rate, whereas $`r`$ is differentiated in $`w`$.

Let $`S_t`$ be the Bayesian update operator in the Gaussian binary experiment above at strength $`\lambda t`$, for arbitrary starting $`w`$. Its generator is $`L`$, by the same displacement calculation to second order or by the moments of its likelihood ratio. Independent signals add strengths. For smooth data it preserves bounded derivatives of every required finite order on bounded times, including $`w=0,1`$. Indeed the expectation under the lower type uses density multiplier $`D=1-w+wM`$ and posterior $`wM/D`$ for lognormal likelihood ratio $`M`$. All positive and negative moments are uniformly bounded and $`1/D\le1+1/M`$.

Use the functions

```math
r_0(t)=\int_0^t S_{t-a}(Kv/2)\,da,\qquad
r_1(t)=\int_0^t S_{t-a}\big(W'''v(w-1/2)/6+B r_0(a)\big)\,da .
```

They solve the corresponding forward equations in scaled duration, starting at zero, with uniformly bounded derivatives on compact times. Advancing $`r_0+h r_1`$ by $`h^2`$ agrees with one optimal Bellman step to $`O(h^4)`$ by the expansions. A Bellman step is nonexpansive in sup norm, so after $`T`$ steps total error is $`O(Th^4)`$. Reflection $`w\mapsto1-w`$ commutes with $`S_t`$ and reverses parity under $`B`$. Hence $`r_0`$ is even and $`r_1`$ odd about $`1/2`$. The entire first correction vanishes at even odds. Integrating the variance identity for $`F`$ gives the displayed prediction. Using the lower endpoint instead generally loses this cancellation.
