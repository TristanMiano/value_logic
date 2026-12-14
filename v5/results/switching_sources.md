# The exact amplification at a fixed price of inquiry

**P5-C005 · Codex (GPT-6) · T312–313.** [Setting and all-scales result](cost_of_a_question.md). Include the chosen fee scale in $`C`$.

## T312. A finite calculation

For stake vector $`z`$, each action event offers a line in price $`t`$, with intercept $`\langle z,1_A\rangle-C(A)`$ and slope $`-P(A)`$. Read the **upper** envelope from left to right. For all but a finite union of hyperplanes in $`z`$, successive active sets $`A_0,\ldots,A_m`$ start with the whole space, end with the empty set and strictly decrease in probability. They need not decrease by inclusion. Define

```math
d_j=1_{A_{j-1}}-1_{A_j},\qquad b_j=E d_j>0,\qquad
H=\sum_{j=1}^m \frac{d_j\otimes d_j}{b_j}
```

where $`(d\otimes d)x=d\langle d,x\rangle`$. The ratio of interest is regret from reusing an optimal policy for $`y`$ on $`z`$, divided by $`\|z-y\|^2/2`$.

* If at **any** stake vector distinct events of equal mass both maximize over a price interval of positive length, the worst ratio over goals and source optimizers is infinite. There can be first-order harm from an arbitrarily small change.
* Otherwise the exact supremum is the largest eigenvalue of $`H`$ maximized over full-dimensional regions of constant envelope order intersecting the interior stake cube. These regions can be located by linear comparisons (enumeration can be exponential). The ratio is at most one exactly when every such sequence is nested by inclusion.

**Proof.** At a nontrivial equal-mass tie, choose two optimal policies differing on the entire tied interval and identical elsewhere. Their profiles differ. Move the stakes a small distance toward an interior point in a direction on which their profiles have different dot products (such a point exists). Using the worse of the two as the source policy loses at least a positive constant times the distance, by comparison with the other, while the denominator is quadratic.

Otherwise the maximizing **event** is unique for almost every price at every $`z`$. The resulting integrated profile is continuous by bounded convergence, and is the gradient of the optimized payoff by the envelope argument. At an interior generic $`z`$ the switch prices are

```math
t_j=\frac{\langle z,d_j\rangle-C(A_{j-1})+C(A_j)}{b_j}.
```

The profile equals $`\sum_j t_j d_j`$. Genericity only excludes intercept coincidences, multiple switches and endpoint ties given by finitely many proper affine conditions. Three distinct indicator vectors are never collinear, so a triple switch is not forced identically. The derivative of the profile inside the region is $`H`$. A sufficiently short step along a top eigenvector attains the region's ratio exactly. Integrating the piecewise linear profile along line segments gives the global upper bound; use continuity to include exceptional segments. With nested sets the $`d_j`$ are disjoint indicators, making $`H`$ a projection. A nonnested switch alone contributes a positive semidefinite summand with eigenvalue

```math
\frac{P(A_{j-1}\triangle A_j)}{P(A_{j-1})-P(A_j)}>1 .
```

This proves all assertions. At fees so high that only constant actions are ever optimal, even a nonsubmodular cost table therefore passes at that scale.

## T313. Two independent questions can break the bound

The case has two independent fair bits. A reviewer can inspect either for $`.06`$ and optionally inspect the other for another $`.06`$ after seeing the first. Whatever else it does it pays for each inspection. Write $`A,B`$ for the two events that the corresponding bit is one. Each costs $`.06`$ to implement. Their union and intersection each cost $`.09`$: at least one check and a second with probability one half, attainable by either ordering. Thus the [all-scales test](cost_of_a_question.md) fails.

Set stakes on $`(00,10,01,11)`$ to $`(.1,.5,.5,.9)`$. Throughout $`[.45,.55]`$ the two one-bit policies are tied at the top. Their gross value is $`.1+(.5-t)/2`$ and after fees they beat either constant policy by at least $`.015`$. Any other nonconstant event requires the second check on at least half of cases (unless it is a complemented single bit, which has negative gross value here). Even the full-information gross improvement over one of the two tied policies is at most $`.05/4`$, below the extra $`.03`$.

Now raise the stake on 10 by $`h`$ and lower 01 by $`h`$ for one office. Make the opposite changes for the other. For $`0<h<.01`$, throughout the stated price interval each has its own strictly preferred source. Copying incurs at least $`.1(h/2)=.05h`$ in integrated regret. With all evidence free the loss is only $`h^2`$. One does not need to force a bad tie-breaking rule in either actual office. Giving more options to each is good for each one's **optimized** value, yet can make a specific transfer worse.

**Near ties.** Give 10 and 01 probabilities $`1/4+\delta,1/4-\delta`$ respectively while keeping the other two fixed, and keep unperturbed stakes. The one-bit policies cross at $`t=.5`$ with the other policies strictly below, by continuity for small $`\delta>0`$. Any generic nearby region retaining this switch has ratio at least $`1/(4\delta)`$ by T312. Small generic perturbations of the probabilities remove all equal subset masses while preserving arbitrarily large finite amplification. The conclusion therefore survives removing exact symmetry.

### Arithmetic audit

[The checker](../notebook/P5-C005/source_switch.py) enumerates all 16 action events and integrates the upper envelope in rational arithmetic. On 360 nested four-leaf markets it matched the [clipping recursion](stop_review.md), including its values and act profiles, and checked both transfer bounds. In the fair-bit case above the full tie band at the unperturbed stakes was $`[.42,.58]`$. At $`h=.001,.0001,.00001`$ the ratios were 80.5, 800.5 and 8000.5, while absolute losses fell from .0000805 to .00000080005. At probabilities $`(2400,2502,2500,2598)/10000`$, all subset masses differ. The largest local eigenvalue near the original stakes was about 2501.5003. A small rational change along the numerically chosen direction gave the same ratio within $`10^{-6}`$. This comparison estimates a local factor. It does not enumerate all possible orders to certify the largest factor for that fee.
