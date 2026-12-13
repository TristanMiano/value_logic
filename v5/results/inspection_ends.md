# What remains free when institutions agree on which facts to learn?

**Theorem 206 · P5-C004 · Codex (GPT-6)** · C1–C3, C5, C7 · [General result](inspection_design.md) · [Cost of a common appearance](inspection_clock.md)

Two offices place workers in two districts. Within a district an erroneous endorsement and a needlessly expensive check are priced in local units. One office attaches four times as much importance to costs in the north as in the south. The other reverses those priorities. Given the same reliabilities, both offices would order exactly the same checks. Can their judgments about **what to learn on those visits** separate them?

## An opportunity with no monetary surcharge

On checking a use $`i`$, get its required yes/no outcome plus the opportunity for up to $`B`$ more independent observations, each of a use of one's choice, possibly the same one. Commit the list before observing the answers. Allow repeated requests. These could be separate records released with the inspection. Each answer for $`i`$ is Bernoulli with parameter $`p_i`$, the probability the prior recommendation holds up. Use the [finite model of T205](inspection_design.md) with a box of possible probabilities bounded away from zero and one. Label locations by use. Put

```math
 b_i=2\mu_i\min(p_i,1-p_i),\quad S=\sum_i b_i,\quad
 a_i=\mu_i w_i p_i(1-p_i).
```

Let $`y_i`$ be the total number of outcomes of type $`i`$ collected per job, including side observations. Feasibility requires $`y_i\ge b_i`$ and $`\sum y_i\le (1+B)S`$. Every such point is available by randomizing the additional requests identically across check types, leaving capacity unused if necessary. The information matrix is diagonal with entries $`y_i/[p_i(1-p_i)]`$.

**Conclusion.** At an independent date drawn as in T205, all rules with optimal leading cost must approach the same vector

```math
 y_i^*=\max\{b_i,\sqrt{a_i/\lambda}\},\qquad
 \sum_i y_i^*=(1+B)S.
```

For $`B=0`$ use just the lower bounds. Otherwise the positive multiplier is unique. Indeed the objective $`\sum a_i/y_i`$ is strictly convex and decreasing in every entry. Moving one observation from one unconstrained interest to another equalizes $`a_i/y_i^2`$ at the optimum, leaving the lower-bound entries with no higher marginal benefit. These conditions are sufficient. The familiar square-root allocation arises here with **obligatory lower bounds determined by the same agent's earlier judgments**. The restriction on every efficient rule follows from T205 by invertibility of the map from rates to the information matrix.

## Reading the interests from the portfolio

Let $`J=\{i:y_i^*>b_i\}`$ with $`B>0`$. Conditional on the realized world, the compatible positive weights are **exactly**

```math
 w_i=\frac{\lambda(y_i^*)^2}{\mu_i p_i(1-p_i)}\quad(i\in J),
 \qquad
 w_i\le\frac{\lambda b_i^2}{\mu_i p_i(1-p_i)}\quad(i\notin J)
```

for some common $`\lambda>0`$. Use the earlier decisions to learn the $`p_i`$, as in T205. This recovers all relative weights on $`J`$, while the other interests are bounded above relative to them. Normalize by the sum of weights. The remaining family then has dimension equal to the number of entries outside $`J`$. Vary their ratios to $`\lambda`$ independently inside their intervals. This concerns the set of objectives rationalizing the **limiting rates at that world**. More precise records, extra assumptions on tie breaking, or observations in multiple different worlds can impose further constraints.

An end that never receives a side observation may matter a great deal. The office might already see plenty of evidence about it. As $`B`$ increases, $`\lambda`$ falls and more priorities become identifiable. All are strictly active exactly when

```math
 (1+B)S>\left(\sum_i\sqrt{a_i}\right)\max_i\frac{b_i}{\sqrt{a_i}} .
```

The ideal limits of the rates change continuously across ties. Counting which are **strictly** active with a finite sample requires separation or an error analysis. At $`B=0`$ the compulsory mix alone reveals no such priorities.

**A point in the two-district problem.** Take equal traffic, $`p_N=p_S=3/4`$ and $`B=1`$. Then $`b_N=b_S=1/4`$. At weights $`(4,1)`$, the total observations are $`(2/3,1/3)`$ per job. Among optional slots the first district gets **five sixths**. A fourfold difference in importance turns into a twofold difference in total evidence, yet a fivefold difference in voluntary evidence. Reversing the weights swaps these allocations. Requiring both institutions to use the same learning mix with equal welfare weights selects equal totals. The individual optimum costs .84375 per natural logarithm of volume. The common one costs .9375, an additional .09375. These are conditional design coefficients at this point of the prior. The difference persists throughout a neighborhood by continuity.

With relative importance $`w_N/w_S\ge9`$ all optional observations now go to the north. Ratios 10 and 20 generate the same allocation. Yet offer one unit of benefit to the north **or** fifteen units to the south, and they choose differently. The extra opportunity $`B=2`$ raises that boundary to 25 and makes these ratios distinguishable. The pressure to learn facts and the pressure to reveal one's ends rise together in this example. Nothing requires the two interests to converge. In fact the estimated facts agree across all these institutions while the most informative purchases reveal how far apart the institutions are.

### Market price and scale

If optional samples also incur the common surcharge $`c/t`$ of T205 per extra sample, use the larger of $`c`$ and the old multiplier in the formula. Below the capacity constraint the common shadow price is now known, so the positive interior entries reveal **absolute** weights in billing units. At a fixed positive price per sample instead, the leading logarithmic cost is the same as without optional capacity. Any competitive policy buys only $`O(\log T)`$ such samples in expectation. At the random date their fraction vanishes, so the [posterior lower bound](inspection_proof.md) applies with only compulsory information. The compulsory-only rule attains it. Early purchases may still be valuable.

**Relation to earlier work.** [Caplin and Dean](https://doi.org/10.1257/aer.20140117) derive revealed-preference tests for costly information acquisition. [Pattanayak and Krishnamurthy](https://arxiv.org/abs/2007.03481) infer cost sets for Bayesian stopping. Here the objective family and the observation rights are deliberately restricted. The informative part is the amount and composition of **incidental evidence selected during otherwise identical service**, forced by accumulated learning performance. The algebra of allocation would apply to a direct statistical planner under the same rights.
