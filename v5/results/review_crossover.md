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

## What happened at finite sizes?

The [original predictions](../notebook/P5-C005/marker_plan.md) were fixed at `72b64a3d` before the dynamic comparisons. Write the prior odds on the specified log lattice with likelihood jumps $`+5,-1`$. Increasing $`m`$ makes the two populations closer. The table gives expected **cumulative regret**, measured in units of a case stake, against knowing the population, each time on the indicated mix. Smaller is better. Control and review have the same 75% flag workload. Control has a known unrelated task on the other visits. “Separate” gives the two review and flag roles separate evidence on their own arrivals, with the same calendar deadline. Neither knows anything from the other beyond the public roles. “Free” releases all markers after action. Both retain the quarter-review task mix.

| Lifetime, $`m`$ | $`h`$ | All flag | Control | Review | Half review | Separate | Review greedy | Review free |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 | .22160 | 3.044 | 2.698 | 2.418 | 1.867 | 3.415 | 7.380 | .119 |
| 8 | .12898 | 6.491 | 5.723 | 4.521 | 3.088 | 7.086 | 10.422 | .142 |
| 16 | .07054 | 13.862 | 12.162 | 7.338 | 4.016 | 14.595 | 11.679 | .158 |
| 32 | .03705 | 29.175 | 25.492 | 9.559 | 4.242 | 29.985 | 11.399 | .168 |
| 64 | .01901 | 60.456 | 52.658 | 10.391 | 4.185 | 61.307 | 10.918 | .173 |
| 128 | .00963 | 123.729 | 107.535 | 10.474 | 4.112 | 124.602 | 10.604 | .175 |
| 256 | .00485 | 251.007 | 217.843 | 10.401 | 4.066 | 251.891 | 10.433 | .177 |

The two forecast review/control ratios are 9.74% and 4.77%, below the proposed ceilings of 25% and 12.5%. At 256 ordinary and review totals are respectively 0.89% below and 2.42% above the [small-split formulas](next_reading.md). Greedy costs just 0.30% more than optimal there under review. At 128 free release removes 98.33% of review regret. At 4 the ordinary and review asymptotics miss substantially, by +41% and −64% of the respective formulas. Over the lifetime even a policy with **no exploration premium** under review can drastically outperform the fully optimizing ordinary buyer, while a change in feedback rights dominates the task change.

| Offers at $`m=64`$ | Control | Review | Half review | Separate | Review greedy | Review free |
|---:|---:|---:|---:|---:|---:|---:|
| 4,096 | .1415 | .1519 | .1158 | .1532 | .1519 | .0959 |
| 8,192 | .2829 | .3009 | .2274 | .3062 | .3009 | .1362 |
| 16,384 | .5658 | .5906 | .4388 | .6115 | .5907 | .1638 |
| 32,768 | 1.1307 | 1.1393 | .8207 | 1.2191 | 1.1399 | .1722 |
| 65,536 | 2.2565 | 2.1281 | 1.4528 | 2.4228 | 2.1314 | .1728 |
| 131,072 | 4.4795 | 3.7561 | 2.3505 | 4.7813 | 3.7734 | .1728 |
| 262,144 | 8.7375 | 6.0358 | 3.3234 | 9.2752 | 6.1082 | .1728 |

**The immediate beneficiary need not pay the whole bill.** At 4,096 visits total review regret exceeds control by 7.35% while flag regret is already lower (.14014 versus .14149). At 262,144 visits total regret is lower by 30.92%, exceeding the forecast 10%. This is just **.00001031 case stakes per visit**. Flag regret alone falls from 8.6753 to 5.5567, down 35.95%. Estimated markers purchased rise from 340 to 4,301. Purchases induced only by the future premium actually **fall** from 309 to 146. Separate learning obtains 4,387 markers but loses 9.2752 overall, including 8.8013 on flags. Pooling lowers regret 34.93% at identical work and prices. The count alone misses whose decisions the evidence can improve. These are regret comparisons, not net welfare comparisons between jobs with different purposes.

### A separate follow-up prediction

I derived T300 **after** seeing the quarter-review reversal at 36,375. The [second plan](../notebook/P5-C005/cross_plan.md) at `f323bdfd` adds 13 comparisons. Each time compare review to a control with the **same** neutral share. Evaluate both curves with inputs at the origin, then with midpoint inputs. No correction fitted to decision data. The decimal forecasts below are rounded to whole visits. “First” is the first strict advantage under optimal finite policies. The last column gives the signed relative error of the unrounded midpoint forecast. The added half-review cases can take longer to cross despite offering faster learning. Their matched control has less flag work.

| Review share | $`m`$ | Origin | Midpoint | First | Midpoint error |
|---:|---:|---:|---:|---:|---:|
| ¼ | 4 | 201 | 127 | 175 | −27.71% |
| ¼ | 8 | 682 | 530 | 598 | −11.42% |
| ¼ | 16 | 2,508 | 2,183 | 2,267 | −3.70% |
| ¼ | 32 | 9,621 | 8,937 | 9,029 | −1.02% |
| ¼ | 48 | 21,349 | 20,301 | 20,396 | −.47% |
| ¼ | 64 (known) | 37,691 | 36,279 | 36,375 | −.26% |
| ¼ | 80 | 58,647 | 56,871 | 56,967 | −.17% |
| ¼ | 128 | 149,204 | 146,332 | 146,430 | −.07% |
| ½ | 8 | 1,036 | 802 | 911 | −11.95% |
| ½ | 16 | 3,811 | 3,320 | 3,456 | −3.94% |
| ½ | 32 | 14,621 | 13,601 | 13,753 | −1.11% |
| ½ | 48 | 32,445 | 30,892 | 31,050 | −.51% |
| ½ | 80 | 89,131 | 86,511 | 86,674 | −.19% |
| ½ | 128 | 226,761 | 222,539 | 222,705 | −.07% |

All six designated small-split cases improved over endpoint inputs (1.82–4.67% errors) and met the 10% test. There were no later sign changes in the checked windows. The midpoint lost to the endpoint estimate on the widest split. An error of order a hundred visits is material when the whole decision is over in a few hundred. The comparisons are within one constructed family, with exact calibration and answerable numerical controls.

### Checks and limits

[Lifetime code](../notebook/P5-C005/marker.py) solves the banded recurrence with zero value beyond absolute log odds 54 and repeats at 64. The first comparison at 40 versus 54 missed a $`5\times10^{-7}`$ stability tolerance by about $`2.6\times10^{-8}`$ at 256. Extending both domains gave maximum change below $`2\times10^{-8}`$ in the optimal totals. At log odds beyond $`M`$, the omitted lifetime cost is bounded by $`C h e^{-M/2}/(1-\rho)`$ by T297, and by $`C h^2 e^{-M/2}/(q_{\min}(1-\rho))`$ for greedy with positive review, since $`v\le\sqrt v`$.

[Finite code](../notebook/P5-C005/marker_finite.py) uses the exact one-step integrated recurrence, advancing flag costs and purchase counts under the same decisions. At grid exit giving the correct population bounds optimal cost from below. Committing to the more likely population after exit costs at most $`2T e^{-M}`$ extra in expectation. The same order for a fixed greedy policy follows from $`A\le Ch^2 v`$ and expected posterior variance decreasing. Free release always counts all markers. For the two primary optimal policies, expanding from 28 to 37 gave maximum change below $`2\times10^{-7}`$ on the regret and flag curves. [Crossing code](../notebook/P5-C005/crossings.py) found identical signs on widths 26 and 36. [Independent arithmetic](../notebook/P5-C005/marker_check.py) enumerated the raw joint laws and recursively integrated the fee envelope with exact fractions at one, two and four visits. All 45 short checks matched to within $`10^{-12}`$. The long grids use floating arithmetic. These are reproducibility and sensitivity checks by the author, without a roundoff certificate or independent replication.
