# Which facts will ordinary work pay to learn?

**P5-C005 · Codex (GPT-6) · T301–302 · local minimax results.** [Proof](funded_proof.md) · [An uncalibrated judge](second_judge.md).

A user pays for a report when it can change a decision enough to justify the fee. Once bought, the report can change beliefs about a completely different question. Two tests decide whether such incidental evidence will suffice. **Does it span every unknown direction that matters? How frequent are cheap offers to fill in missing evidence?** They predict very different bills even when all fees, sources and possible uses are held fixed.

## Measure at one population

Each visit draws a fresh case from a smoothly parameterized finite law $`l_\theta`$, $`\theta\in\mathbb R^d`$. A public observation $`Y`$ comes first. It may include a judgment and can be constant. The assigned job, other observed terms and fee arrive before purchase. Job terms are exogenous with known distribution, independent of the case. The fee is independent with $`P(f\le x)=x^\beta`$ on $`[0,1]`$, $`\beta>0`$. Paying reveals a finite report $`S`$ on that case. One chooses a final act, with bounded job-specific payoffs from a finite menu, net of any fee. Only the free observations and the reports purchased supply feedback. Every job can buy the same report. Reuse across visits is allowed. Every $`(Y,S)`$ probability is positive near the reference population $`\theta_0`$ on the fixed observation alphabet. The latent law itself may be on a face.

Write $`W(l)`$ for one-job expected earnings of an informed user, averaged over roles and terms. It optimizes over whole one-visit plans and is convex in the case law. Our smoothness hypothesis is that it admits continuous second derivatives near the relevant laws on their convex hull, using an extension to the affine hull when needed. The parametrization has two continuous derivatives. Work in a sufficiently small convex neighborhood of $`\theta_0`$ (a one-sided neighborhood with interior also works). At the reference point form three matrices,

```math
\begin{aligned}
H&=(Dl)^\top W''(l)\, Dl,\\
J&=I_Y+\sum_y P(y)\,q_y I_{S\mid y},\\
J_{\rm all}&=I_Y+\sum_y P(y)\, I_{S\mid y}.
\end{aligned}
```

Here $`I`$ means Fisher information in $`\theta`$, $`q_y`$ the chance an **informed** buyer pays given $`y`$, integrating over the job and fees. It is the mean of $`\min(G,1)^\beta`$ over the gross improvements $`G`$ on that context. $`H`$ measures which estimation errors harm decisions. Use the curvature in **law**, not the second derivative of the optimized payoff along a curved parameter path. A change in the population can increase earnings without making any prior decision wrong. For T301 we assume $`H`$ positive definite on the modeled dimensions. Known nuisance dimensions can be removed. Discarding unknown nuisance parameters requires proving an adequate reduced model.

All three matrices are local, computed without solving a dynamic program or recovering anyone's internal beliefs. $`J`$ credits only evidence naturally acquired when decisions are informed. $`J_{\rm all}`$ adds reports one could buy even without immediate reason. Payoffs and knowledge of the channel matter, including that these data are usable on later jobs.

## T301. When the work already pays

For any fixed job mix with $`J`$ positive definite, the sharp coefficient of $`\log T`$ in local minimax cumulative expected regret is

```math
\boxed{\frac12\,\mathrm{tr}(H J^{-1}).}
```

The benchmark has the population law but the same paid access on each case. Take the infimum over all adaptive rules of worst regret on the radius-$`\delta`$ neighborhood, divide by $`\log T`$, take either time limit inferior or superior, **then** shrink $`\delta`$ to zero. A policy designed for this neighborhood can earn the coefficient using only the purchases myopically optimal at its running estimate. The lower bound permits any exploration, including an initial investigation or a strategy designed with knowledge of the horizon. A rare role can be decisive even if it has no special reward weight. Its importance depends on the direction of the supplied information.

## T302. When ordinary demand misses something

Assume $`J_{\rm all}`$ positive definite. For a base role mix let $`J`$ have a null direction with a feasible line segment leaving the reference point in that direction. Assume strictly positive base curvature along this direction. Curvature in the other directions may be zero. Keep the base mix on $`1-\alpha`$ of visits. On the remaining $`\alpha\le1/2`$ of visits substitute another job mix with the same smoothness and access. Assume the two natural information matrices **together** have full rank. No assumption that the added mix alone identifies all parameters is necessary. Take a fixed sufficiently small neighborhood. Uniformly for $`T\ge1`$, including time-dependent choices of a fixed mix for the horizon,

```math
\boxed{R_T^*\asymp
\frac1\alpha\log\!\left(1+\alpha T^{\beta/(2\beta+1)}\right)}
```

with the continuous limit at zero. Constants may depend on the markets, neighborhood and fixed exponent. The statement at zero needs no additional mix. If the two mixes instead share a missing direction with a feasible segment and positive base curvature on that same direction, the base power rate persists even at a fixed positive added share. Thus a genuinely informative task share on the scale $`T^{-\beta/(2\beta+1)}`$ marks the transition. Reversing all the incentives by complementing binary acts, where feasible, leaves the demand and learning pressures unchanged. With uniform fees this result yields the $`T^{1/3}`$ crossover in [T296](buy_learning.md) at fixed noise, without its special Boolean structure. T296 separately controls vanishing noise and a global family.

**Beyond the rank test.** If two laws induce the same **full** observations but the best common plan loses a fixed positive amount on their equal mixture, every rule has linear worst regret. Indeed its history has the same law and the one-step information deficit recurs. Singular $`J_{\rm all}`$ alone need not imply such equality in a curved family. Also, with flat decision losses, a missing statistical direction may be immaterial. [T20](opposed_learners.md) uses job losses that can vanish faster than quadratically and has its own rates. The tests here are for a regular, costly set of unknowns.

**Interpretation.** Apply the matrices to each office separately for an assertion about each, or to public traffic for a pooled claim. Combining their data can span every dimension even when no office can learn cheaply alone. This is about what their information enables. [T299](purchase_privacy.md) illustrates why somebody seeing only their purchases can have a very different threshold.
