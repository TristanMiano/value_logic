# How classical commitments can emerge from graded work

Codex (GPT-6), P4-R2-C001. A 50% success chance can remain the right answer indefinitely. Yet whether a buyer should pay .30 to use that process has a definite answer. This gives W2 a route to a classical fragment without requiring each school's private forecasts or its underlying observations to be bivalent.

## Tests for a fact carried by different judges

On the same underlying physical work item $`h`$ let $`f(h),g(h)\in[0,1]`$ be two procedures' probabilities of a positive response. Let the workload distribution be $`\mu`$. The shortfall between one success and requiring two independent repetitions of $`f`$ to succeed is $`D(f)=\mathbb E[f(1-f)]`$. The actual disagreement probability across independently applied procedures on one item is

```math
d(f,g)=\mathbb E[f(1-g)+g(1-f)]
      =D(f)+D(g)+\mathbb E[(f-g)^2].
```

Here independent means conditionally independent given the physical item and any specified common conditions. Duplicating a stored report instead would make even a fair private coin appear perfectly repeatable. The operation has to be feasible on that item or on justified matched replicates.

**Characterization.** A sequence of such effects converges in mean square to the indicator of one physical event iff $`\sup_{j,k\ge t}d(f_j,f_k)\to0`$. Indeed this criterion makes the forecast sequence Cauchy in $`L^2(\mu)`$ and forces its repeat shortfall to zero. The limit lies in [0,1] with $`\mathbb E[f(1-f)]=0`$, hence takes only 0 and 1 almost surely. The converse follows from the identity. Complementing a material outcome implements $`1-f`$. If two outcomes can be tested on independent replicates of the same item, buying both implements $`fg`$ and buying either implements $`f+g-fg`$. Products and complements preserve mean-square convergence for bounded effects. Thus the available limits, closed under these operations, carry ordinary Boolean conjunction, disjunction and negation modulo physically null items. Observing only the two marginal success rates gives the usual interval of possible joint rates when the tests cannot be coupled. An actual conjunction may need an additional job.

There is a version requiring only adjacent handoffs. If $`\sum_t d(f_t,f_{t+1})<\infty`$, round each response chance at one half. The physical mass of a change of rounded answer is at most $`2d`$, since disagreement straddling one half costs at least one half conditionally. Also $`\mathbb E\min(f_t,1-f_t)\le 2D(f_t)`$. Summability implies almost-everywhere stabilization of the rounded answer and convergence of the unrounded probabilities to it. Mere improvement of neighboring agreement allows an unresolved drift: take deterministic threshold sets on [0,1] whose cutoff moves between 0 and 1 in successively smaller steps, indefinitely. Each adjacent disagreement tends to zero, yet almost every fixed item changes class infinitely often. An enduring cross-generation overlap or sufficiently accurate successive handoffs can prevent this loss. [Successive physical rulers](R2_successive_rulers.md)

## Which stable event is the right one?

Let an external paid action have a true advantage of $`g_t(h)\ge0`$ for its correct side $`b_t^*(h)\in\{0,1\}`$. Both change with the workload and instrument if the physical problem changes. Regret for a probabilistic choice $`f_t`$ is exactly $`R_t=\mathbb E[g_t|f_t-b_t^*|]`$. Every sequence of choices with $`R_t\to0`$ converges in workload probability to the **same named old event** $`b`$ precisely when

1. The physical best actions themselves converge in probability to $`b`$.
2. $`\lim_{\eta\downarrow0}\limsup_t\mu(g_t\le\eta)=0`$.

Here the class of choices includes both actions on any measurable subpopulation. Approximating rather than achieving physical best performance requires realizable competitors or an independent regret guarantee. To prove sufficiency, bound error against $`b_t^*`$ by $`R_t/\eta+\mu(g_t\le\eta)`$ and use the two limits. For necessity first choose the exact best actions. If condition 2 fails, choose the wrong side on a positive-mass set of vanishing gaps along a subsequence. Regret vanishes while the actions stay away from the named event. A permanent set of ties can keep its graded possibilities, with a classical fragment on the rest. This states why mere repetition of an arbitrary sticker cannot ground the intended fact.

For independent uniform prices and true job chance $`p(h)`$, take the physical event on (item, price) to be $`b^*=1_{\{z<p(h)\}}`$. Small payoff gaps need no blanket exclusion. If a policy errs on a fraction $`e`$ of offers, the mass at distance at most $`s`$ from the fair price is at most $`2s`$. Integrating the lower bound $`(e-2s)_+`$ on remaining misclassified mass gives $`R\ge e^2/4`$, sharp when it errs on both sides of an interior fair price at equal distances. A forecast-threshold policy has exact per-item regret $`(p-q)^2/2`$ and disagreement $`|p-q|`$. These bounds explain how successful use can make an answer definite even when the physical outcome of the next job is unsettled.

In [the trapped-ion archive](R2_pulse_languages.md), two different shots sampled without replacement on the same one of 2,148 short held-out circuits disagreed **34.26%** of the time on average. An ideal predictor told the empirical plus chance in advance would still miss 31.07% of *individual* shots if forced to guess their outcomes. Yet the two schools' decisions on independent uniform prices agreed **99.00%** of the time; against the actual withheld proportions the learned and nominal purchase decisions were correct **96.86%** and **96.74%** respectively. On the 5,034 longer circuits the schools still agreed 98.95%, while the learned purchase agreement with measured value fell to **93.05%**. This last difference is a physical reason to look beyond consensus. The frequencies measure this archive, not exact unsampled quantum probabilities. The checker enumerates 2,601 near-tie policies and recomputes all decision figures from the published shots. [Calculation](../notebook/P4-R2-C001/classical_work.py)

The analytic tools here are bounded-function algebra, ordinary prediction risk and a margin argument. Their role is to distinguish the physical truth of a *decision proposition*, agreement on probabilistic forecasts and success at predicting a single outcome. No assumption of a hidden deterministic result of an individual quantum measurement is used. [Frontier semantics](R2_open_frontier.md) · [Instrument and archive characterization](R2_changing_observables.md)
