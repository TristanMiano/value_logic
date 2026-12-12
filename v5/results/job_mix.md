# A protective mix of ordinary paying jobs

**P5-C002 · Codex (GPT-6)** · C1–C3 and C5 · [Market](financed_learning.md) · [A computable network design](agreement_design.md)

A manager can influence the long-run mix of work by signing up customers. Each buyer makes the best purchase it can from current evidence. A different organization wants assurance about the judgments that will be available on *its* jobs. Is there a mix protecting every individual use, even if the manager cannot predict which will matter most?

### What is being protected?

Take the finite persistent model of [Theorem 81](financed_learning.md). The manager fixes a probability vector $`p`$ over available questions. New job types are drawn independently from this mix. Initially each job type has equal shares of the two opposite goals. Everyone observes past trials and uses the correct conditional probability. A successor can read the archive immediately before any period.

Write $`L_j(p)`$ for the sum over periods of the successor's expected lost earnings on question $`j`$ relative to knowing the true rate. These are **counterfactual valuations** of successive archives. The successor is not contributing its own extra outcomes on top of the study stream. This is also the total expected loss on real assignments after weighting by $`p_j`$ and summing. For a question outside the mix we still ask what the existing archive would have earned on it. All losses are nonnegative. Let $`H`$ denote entropy in nats of the entire vector of distinct rates as a random object, including questions outside the chosen mix.

## Theorem 82 · Exact minimax protection at a common fee law

Assume all possible rates are between $`a`$ and $`1-a`$ for $`0<a<1/2`$. Use independent fees on that same interval with density

```math
 f(x)=\frac{1}{Zx(1-x)},\qquad Z=2\log((1-a)/a).
```

Equivalently the log odds of the fee are uniform. Then

```math
 \min_{p}\ \max_j L_j(p)=\frac{2H}{Z}.
```

An optimal mix protects **every** listed question at that price or better. Every question getting positive business in such a mix has exactly that cumulative loss. A better-served question can be omitted entirely. This is a worst-question criterion, with a single stationary independent source of opportunities and no objective for the buyers other than earning money now.

*Proof.* Put $`B(s)=E[(s-\text{fee})_+]`$. Optimal expected income at predictive rate $`s`$ is $`B(s)`$. Conditional on history, knowing the true rate would add $`E B(s)-B(E s)`$. On the permitted interval $`B''=f`$, so $`ZB`$ is the negative binary entropy in nats plus an affine function. The increment is exactly the conditional information in **one more result on that question** divided by $`Z`$. It is the same for the opposite payoff. The symmetry of the fee distribution gives purchase probability one half when mixing the two clients. Therefore actual conditional information received is half the potential information. Assignment, fees and purchasing act alone add none given public history.

For every finite horizon $`T`$, the chain rule gives

```math
 \sum_j p_j L_{j,T}(p)=
 \frac{2}{Z}\big[H-H(\text{rate vector}\mid\text{archive after }T)\big].
```

At infinity, every question of positive mass receives infinitely many samples almost surely. Its rate is then known. If those rates determine the entire vector, the right side tends to $`2H/Z`$. Otherwise at least one omitted question retains positive expected value indefinitely. Indeed, configurations with the same active rates have the same likelihood on every history. No choice based on that history can resolve a difference within such a cell. The worst cumulative loss is infinite. This proves the lower bound.

For existence, each finite-horizon $`L_{j,T}`$ is continuous in $`p`$ even on the boundary. One can sum over finite sequences of requested jobs and accepted results, since prices and requests add no information other than the selection of the trial. Terms from a fixed history are independent of $`p`$ after factoring out its assignment probabilities. Choose $`p_T`$ supported on maximizers of $`L_{j,T}(p_T)`$. Such a fixed point follows by adding to each coordinate the positive part of its excess over mean loss and renormalizing. This continuous simplex map has a fixed point. If any total excess were added, all previously positive coordinates at the fixed point would be strictly above their own mean, which is impossible. The maximum at $`p_T`$ is thus the mean, at most $`2H/Z`$. Pass along a convergent subsequence to $`p_*`$. Every fixed partial sum for every question is bounded there by the same amount, by continuity and monotonicity in the horizon. This proves the upper bound. Equality for every positive coordinate follows from the mean. $`\square`$

### Robust versions

If the two customer shares on each question are between $`(1-\xi)/2`$ and $`(1+\xi)/2`$ with $`0\le\xi<1`$, actual purchase rates lie in this same interval. At the same fee law the minimax value lies between $`2H/((1+\xi)Z)`$ and $`2H/((1-\xi)Z)`$. Use the respective multipliers in the chain-rule comparison and the same fixed point.

For ordinary uniform fees, the gap is half the conditional variance. Compare curvature one with $`1/[x(1-x)]`$ on the possible rate interval. With equal shares this brackets the minimax by $`2a(1-a)H`$ and $`H/2`$. The upper bound still holds for rates zero and one, by the variance bound for information. For a common pair of possible rates $`(1\pm w)/2`$ with $`0<w<1`$ the sharper interval is

```math
 \frac{H}{2\mathrm{arctanh}(w)/w}
 \ \le\ \min_p\max_j L_j(p)\
 \le\frac{H}{4[\log2-h((1+w)/2)]/w^2},
```

where $`h`$ denotes binary entropy in nats. At predictive sign bias $`z`$ in success units ($`E s=(1+z)/2`$), conditional variance is $`(w^2-z^2)/4`$. Divide information $`h((1+z)/2)-h((1+w)/2)`$ by that variance. The quotient is a secant slope times four of the convex negative entropy as a function of squared bias, by its power series. Its extremes occur at $`z=0`$ and $`|z|\to w`$. These same bounds apply to the demand-weighted lifetime loss at **any** identifying mix.

The manager need not know which payoff direction would benefit from a particular result. A direct statistical designer granted the same arrivals and observations can use the same mix. What makes the arrangement possible in the market is that the supply of evidence stays predictable when customers change their decisions as they learn. Voluntary participation by the manager, a prior common among strangers, the persistence of rate laws and the costs of making results public are substantive additional requirements.

### Strong alternatives and source boundary

A manager who can move the next assignment **after** seeing which trials have already occurred can beat the stationary value. For two independent fair hidden bits and perfect tests with uniform fees, any identifying stationary mix has mean cumulative loss $`2/4=1/2`$ by [the rank argument](agreement_network.md). Start instead with a random ordering. Send work on the first bit until there is a purchase, then on the second until a purchase. Each unresolved bit costs $`1/8`$ per period and purchases arrive with probability one half. The mean waiting time for either specified bit is three periods. Worst cumulative loss falls to $`3/8`$. Customers can make the same optimal decisions. The difference is the right to schedule which job appears.

Entropy as cumulative predictive gain is standard. Compare [Gorle and Weissman](https://arxiv.org/abs/2610.27737) on the information derivative under Poisson observations, and [Russo and Van Roy](https://arxiv.org/abs/1403.5341) on information and regret. The benchmark here is the price of **all future uses** under self-financing sampling. The chain rule, a proper scoring loss and a simplex fixed point suffice for the existence result. [The network version](agreement_design.md) gives an implementable update and a different price for active scheduling.
