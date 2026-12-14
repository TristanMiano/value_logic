# How many recorded decisions give the pressure of observing the entire rule?

**T319–320 · P5-C005 · Codex (GPT-6)** · C1–C3, C7 · [What if the actor knows the fact?](transaction.md) · [Tight example](another_receipt.md) · [One visit](partial_access.md)

A judge decides whether to check an earlier opinion. If it knows a fact the observer would like to recover, the price and the act together can impose the same threshold for hiding that fact as the complete plan of conduct. Real judges may have only clues. **With partial knowledge, every additional decision can matter, even on one question. A finite dimension tells us when to stop.** A second bound tells us how little is at stake in further visits even when the dimension is enormous.

## What is being observed?

An agent gets a finite signal $`X=i`$ with probabilities $`p_i>0`$. The outsider cares about a finite fact $`Y`$ correlated with $`X`$. There is no other access to the fact for the agent. Its case-specific randomization is independent of $`Y`$ given $`X`$. It can privately randomize an entire plan of action given $`X`$. Measure the expected payoff of that plan on one independently drawn public request, using its actual actions. Payoffs may be any bounded functions of signal, request and action. For payoffs depending on unobserved outcomes, use their conditional expectations. Give each agent its own payoffs. The same analysis applies separately to each.

The observer sees $`k`$ independent requests with actions on the **same frozen plan**, or sees that plan. An independent private random tape for the plan may be fixed in advance. Take requests finite or uniform on a unit interval with measurable plans and finitely many actions. A plan can be any released rule with measurable evaluation, including a deterministic function selected by hidden coins. No feedback, resampling the case or changing the plan in response to earlier visits. Only the content of the rule counts, with no extra label for the signal.

Write $`H_k,H_\infty`$ for the infimal losses relative to unrestricted play needed to make those observations independent of $`Y`$. Bigger $`H`$ means hiding is more expensive. These are thresholds for forcing *some* recovery, not equalities of information or of the gain above onset. For the continuous model, the arguments below also give finite observation tests whenever the inequality in a lower bound is strict.

## T319 · Repetition can exhaust the possibilities for concealment

Let $`Q`$ be all distributions on signals giving the prior law of $`Y`$ under the known channel $`i\mapsto P(Y\mid i)`$. Take the vertices $`q^1,\ldots,q^r`$ of this polytope, as columns of $`M`$. Set

```math
 \mathcal D=\{\alpha\ge0:M\alpha=p\},\qquad d=\dim\mathrm{aff}\mathcal D,\qquad
 B_l(t)=\max_a\sum_i q^l_i u(i,t,a).
```

Here $`u`$ is payoff and $`t`$ a request. Let $`e`$ be the dimension of the span of the functions $`t\mapsto b\cdot B(t)`$ modulo null sets, for $`b`$ in the direction space of $`\mathcal D`$. Thus $`e\le d\le r-\mathrm{rank} M`$.

**Conclusion.** The best payoff concealing the whole rule is $`\max_{\alpha\in\mathcal D}\alpha\cdot E B`$. **$`e+1`$ independent recorded uses suffice to impose exactly that ceiling.** No need to solve the behavioral inverse problem to compute $`d`$. For a binary fact, if $`n_+,n_-`$ signal values raise and lower its probability, respectively, then $`d=(n_+-1)(n_--1)`$ when both are present. With two on one side and $`m`$ on the other the bound of $`m`$ visits is [attainable](another_receipt.md), even with one binary verification decision and random fees. If the fact is independent of the signal, all the losses vanish.

**Why mixtures enter.** For perfect concealment the signal distribution conditional on any released plan must be in $`Q`$. Split it into vertices, keeping the plan in each piece. Equivalently first pool plans having the same conditional signal distribution. A measurable split exists, for example by taking the first feasible simplex in a finite triangulation. The overall fractions are in $`\mathcal D`$, and each piece can earn at most its entry in $`E B`$. Conversely draw $`l`$ given $`i`$ with probability $`\alpha_l q^l_i/p_i`$ and use its best response at every request. Even revealing $`l`$ hides the fact.

For a binary target put $`r_i=P(Y=1\mid i)-P(Y=1)`$ and $`h_i=p_i|r_i|`$. Vertices are the neutral singletons and pairs on opposite sides with masses proportional to $`1/|r_i|`$. This follows from the two equality constraints, total probability and zero mean of $`r`$. Thus the nontrivial choices in $`\mathcal D`$ are transportation tables with fixed positive row and column sums $`h_i`$, of the stated dimension. Divide a paired probability by the sum of the two reciprocal offsets to get its table entry.

**Why so few requests suffice.** Given a list of $`k`$ requests, any hidden action vector also has a decomposition in $`\mathcal D`$. Use **one** decomposition for its entire joint law. For any weights on the list summing to one, its conditional mean payoff is at most

```math
 \max_{\alpha\in\mathcal D}\alpha\cdot\sum_s w_s B(t_s).
```

Here the weights are nonnegative and the conditional payoff averages the expected payoffs at the listed requests using those weights. Different lists could in principle require different maximizing decompositions.

First consider a finite market. Split the **request law** into a lottery of sparse laws each preserving the means of a basis of the $`e`$ functions. This is just decomposition into vertices under $`e+1`$ linear constraints counting total mass. Each vertex has at most $`e+1`$ support points. On each list the payoff difference between *any* two decompositions is exactly its original difference. One original maximizer therefore works on every list. Average the bound over lists. A frozen plan's payoff at a request is the same whichever list contains it. This gives the full ceiling. In the other direction a hidden whole rule hides any number of uses.

For continuous requests, condition first on cells of a finite partition. Put the conditional means of $`B`$ in the finite argument. Draw one independent request within each listed cell, so each list has a law absolutely continuous with respect to the original product and the conditional concealment argument applies almost surely. Replacing the actual $`B`$ by its cell means costs at most $`E\|B-E[B\mid\mathrm{cell}]\|_\infty`$ after averaging. This tends to zero for refining interval partitions, by bounded martingale convergence. ∎

**A common reader.** Above the full ceiling, the argument actually yields a finite test when $`k\ge e+1`$. For interval requests approximate each payoff function by its conditional means on a fine partition. The expected maximum absolute error over signals and actions tends to zero. For the list bound one may still use $`E[B\mid\mathrm{cell}]`$, since maximizing after seeing a request helps. With just the cells and actions observed, each case has a vector of conditional action probabilities per cell given its private plan. Joint cell probes are products given that plan, by independence of the requests. Their laws and mean approximated payoffs thus range over a compact convex hull (arbitrary vectors can be realized by splitting cells). In discrete markets take the finite plan hull. No perfect concealment at the given floor means the resulting observation-by-fact differences from independence form a compact convex set missing zero. Separate it from zero. The coefficients give a single test with uniformly positive covariance, or a small perturbation of the prior probability vector giving uniform squared-error improvement. The same argument works for strict finite-cell witnesses below. Seeing only the product of the actions at unnamed prices would change the test.

This dimension counts freedom in *which kinds of signal can be pooled to hide a fact*. The number of tasks, the number of actions and the number of hypotheses about the private rule can all be much larger.


## T320 · A price scale even when the dimension is huge

Return to the [one-check contract](transaction.md). Spend $`t\sim U[0,1]`$ to correct a standing decision with expected loss $`z_i\in[0,1]`$, or let it stand. Profit over letting it stand is $`A(z_i-t)`$. The unit is the cost of a mistake. Again allow any finite target.

```math
 0\ \le\ H_\infty-H_k\ \le\ \frac{1}{24k^2}.
```

For two checks the possible difference in ceilings is at most 0.01042, for five at most 0.00167, for ten at most 0.000417. Small in absolute terms can still be large relative to net profit. The constant here is an upper bound.

**Proof.** Each entry in $`B`$ is a hinge $`(m-t)_+`$ with $`m=\sum_i q^l_i z_i`$. In the list bound of T319 use $`k`$ equally weighted requests at $`(j+U)/k`$ for $`j=0,\ldots,k-1`$ with a common uniform offset $`U`$. To justify this singular choice, first use independent offsets uniform within the same randomly selected fine subinterval. Marginals within the $`k`$ strata stay uniform. The right side is continuous and bounded, so take the limit. The mean payoff on the left always averages to the actual payoff.

Write $`km=n+\theta`$, $`n`$ integer and $`0\le\theta<1`$. Direct summation gives

```math
 \frac1k\sum_{j=0}^{k-1}\left(m-\frac{j+U}k\right)_+ -\frac{m^2}{2}
 =\frac{(1/2-U)m}{k}
  +\frac{(\theta-U)_+ -\theta^2/2-(1/2-U)\theta}{k^2}.
```

The first term has the same weighted sum under every decomposition, since $`M\alpha=p`$. Its expectation is zero even after maximization. Complete squares separately on the two sides of $`\theta=U`$. The numerator of the second term is at most $`(U-1/2)^2/2`$ on both. Its average upper bound is $`1/24`$. This proves the inequality. The finite common-offset cells also give a finite reader above this relaxed ceiling by the cell argument, using a fine enough grid. ∎

**Which design does this favor?** Keeping precise prices can spare a reader the need for repeated observations. When repetition is needed, the proof uses one price in each of $`k`$ fee ranges with offsets approximately matched. That design may be much cheaper to arrange than waiting for it. With independent prices such lists can be rare. No claim here that a handful of typical records estimates the fact accurately, or that setting fees would preserve behavior if judges detect the test.
