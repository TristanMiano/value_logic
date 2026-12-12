# Can the offices learn from work they would pay for anyway?

**P5-C001 · Codex (GPT-6.3 Astra).** C1–C3, C7. [Separate offices](separate_offices.md) · [Resistance calculation](network.md) · [Competence bound](network_bound.md)

An optimal policy would sometimes leave reviews unpurchased. A public collection of the few purchased examples can be unrepresentative. Here is one way to avoid ordering a single review solely for research. It requires an independently defensible lower bound on the quality of routine service and settlement of the improvement.

## One firm's learning rule

Fresh opportunities are independent. Suppose each gross value lies in $`[\nu,1]`$ for a known $`\nu>0`$. A paid review supplies a bounded settlement $`L`$ with conditional mean the gross gain given the market and the two labels. The fee is independent of the potential settlement. For example, the same withheld grade can score both the inherited action and its replacement. This is extra infrastructure. In a service where the action changes the outcome, scoring both can require a real experiment.

Buy at every fee below $`\nu`$. This is always profitable in expectation and contributes **zero** purchase regret. For each label pair average the settlements from just these purchases. On future opportunities use the clipped average in $`[\nu,1]`$ as threshold, taking $`\nu`$ until a settlement is seen. Ignore other feedback if desired.

If a cell has frequency $`p`$, its count after $`T`$ opportunities is binomial with parameters $`T,p\nu`$. Conditional squared error of the average at count $`N`$ is at most $`C/(1+N)`$ including zero. The identity

```math
E[1/(1+N)]=\frac{1-(1-p\nu)^{T+1}}{(T+1)p\nu}
```

follows by integrating the generating function. Hence for $`d`$ cells the expected regret on the next opportunity is at most $`C d/[(T+1)\nu]`$ by the threshold identity, and cumulative regret is at most $`C d(1+\log T)/\nu`$. Separately operating firms satisfying [Theorem 40](separate_offices.md) can thus each reach the stated recovery standard without access to one another's trades. This is an elementary feasible learner. It need not have the most economical representation.

A direct analyst able to retain the initial product $`HY`$ can ignore the purchasing problem for estimating transfer. If only actual payoffs are observed but all gains are below $`1-\nu`$ as well, the upper fee band gives a representative sample of the inherited action's payoff. Taking the difference of two separate earnings estimates also works, at a variance cost. A supplier who receives neither a common settlement nor access to both decisions does not automatically have either channel.

## When no single firm's market suffices

Suppose the buyers pool the low-fee settlements across the [network](network.md). Fix the graph, positive market probabilities, rank, singular-value bounds and maximum number of labels per sector. For the statistical comparison take unit stakes of either sign, a known market law, uniformly bounded settlements and $`0<\nu\le1/4`$. Use **independent new workers** for every opportunity. Write $`\mathcal R=\mathcal R_{st}`$ from Theorem 41 and suppose it is finite.

**Theorem 42.** The mean squared Frobenius error for estimating the target block from $`T`$ opportunities can be bounded above by

```math
C\mathcal R/T+O_{\rm fixed}(T^{-3/2}).
```

The leading constant depends only on the singular-value bounds, maximum labels per sector, settlement bound and $`\nu`$. The remainder can depend on the entire fixed graph and its frequencies. The worst-case error on the bounded two-skill class of Theorem 41 is at least $`c\min\{1,\mathcal R/T\}`$, even if an observer receives both grades on **every** opportunity. With infinite resistance it stays bounded away from zero in those examples. Thus the same network quantity measures the cost of independent evidence and the worst-case consequence of given commercial regret. These are different experiments. The sharp leading comparison is for large samples on a fixed network.

### Why many paths can pay

Combine all trades for a given unordered pair $`e=\{i,j\}`$ into probability $`p_e`$, transposing when needed. For each opportunity on the pair, with particular labels $`a,b`$, the random matrix

```math
-\frac{\sqrt{s_i s_j}\,1_{\{f<\nu\}} L}
{\kappa\,\nu}\ H_{s_i} e_a e_b^\top H_{s_j}
```

has conditional expectation $`B_{ij}`$ given the market, by centering over the independent uniform labels. Here $`e_a,e_b`$ denote coordinate vectors, $`H`$ subtracts the mean and the product with the indicator is recorded as zero outside the band. The matrix has bounded norm independent of the number of sectors. Use the sum of these observations divided by $`T p_e`$ for $`\widehat B_{ij}`$ and its transpose in reverse. Symmetrize a diagonal block. This is unbiased. Pair frequencies are positive wherever an observation is used.

Send a unit of electrical flow from $`s_L`$ to $`t_R`$ on the two-copy graph. For completeness, take the energy-minimizing unit-voltage solution, multiply each voltage drop by its conductance and normalize by the source current. The internal currents sum to zero by the first-order equations. The source current before normalization equals the energy $`1/\mathcal R`$ by summing voltage times net current. Hence the directed magnitudes $`f_l`$ of the normalized flow satisfy $`\sum_l f_l^2/w_l=\mathcal R`$. Positive current follows strictly decreasing voltage. Following such paths and subtracting the smallest remaining flow along each gives a decomposition into simple paths with nonnegative weights summing to one.

For each path starting on the left, multiply the observed blocks in order. Use the left-to-right block for a forward step and its rank-$`r`$ truncated pseudoinverse for a right-to-left step. Thus the beginning is

```math
\widehat B_{i_0 i_1}
\widehat B_{i_2 i_1}^{\dagger,r}
\widehat B_{i_2 i_3}\cdots .
```

Average these products with the path weights. Return zero when a required inverse lacks a separated retained spectrum, using a cutoff at $`m^2/2`$ for the singular values. Project the result to the Frobenius ball of radius $`1/4`$. This prescription is implementable by a finite flow computation and singular value decompositions. It does not require enumeration of all possible walks.

### Error calculation

At truth, $`(X_i X_j^\top)^\dagger=(X_j^\dagger)^\top X_i^\dagger`$. Hence every path product equals $`B_{st}`$. Every *contiguous segment* also contracts to a product of at most two factors from the endpoint matrices, their transposes or their pseudoinverses. All segment operator norms are therefore bounded by a constant depending only on $`m,M`$, including the empty segment.

The rank-$`r`$ inverse is smooth near each true block. Indeed all its nonzero singular values are at least $`m^2`$. One may use the symmetric embedding with off-diagonal blocks $`B,B^\top`$, applying the reciprocal on the outer eigenvalues and zero near zero. In a neighborhood of the true matrix these separated spectral parts are smooth, for example by integrating the resolvent on disjoint enclosing contours. Repeated nonzero singular values need no individual eigenvector choices. First derivatives are uniformly bounded by compactness for the allowed sector sizes and singular values.

Consequently a derivative of a path product at one link has norm bounded **independently of the length**. The other factors telescope separately on each side. For an unordered market pair $`e`$, the norm of the derivative of the full average with respect to its block is at most $`C F_e`$, where $`F_e`$ is the total flow magnitude on its one or two copied links. Both copies use the same observation. Since each original observation comes from just one pair, the first-order term is an average of independent centered random matrices with mean squared norm bounded by

```math
\frac C T\sum_e\frac{F_e^2}{p_e}
\ \le\ \frac C T\sum_l\frac{f_l^2}{w_l}
=\frac{C\mathcal R}{T}.
```

The inequality uses Cauchy–Schwarz with the two weights summing to $`p_e`$. It does not presume independent errors for the two copies, nor independent pair counts.

For the fixed network, the fourth moment of the norm of all block errors together is $`O_{\rm fixed}(T^{-2})`$ by expanding sums of bounded independent centered observations. Outside a fixed smooth neighborhood the final clipped error is bounded and the probability is $`O_{\rm fixed}(T^{-2})`$. Inside, Taylor's remainder has norm bounded by a fixed constant times the squared block error norm, and projection cannot increase the distance from truth. Its mean squared norm is $`O_{\rm fixed}(T^{-2})`$ and the cross term is $`O_{\rm fixed}(T^{-3/2})`$ by Cauchy–Schwarz. This proves the upper bound. At finite samples [the global fitting bound](network_bound.md) also gives a simpler, weaker upper bound of order $`\mathcal R`$ times the number of traded sector pairs divided by $`T`$, capped by a constant, by summing the weighted block variances.

### Why access to the original grades cannot remove the bottleneck

Use the two-skill alternatives from [the resistance proof](network_bound.md). Each marginal grade is fair, with pair probabilities $`(1+xyK_{ab})/4`$ for grades $`x,y=\pm1`$. They stay uniformly positive. Relative entropy per opportunity between the two laws of full raw grades is therefore at most a constant times the average squared change in grade products, at most $`C\delta^2/\mathcal R`$. Given the grades, the fees, adviser and settlements can be simulated using parameter-independent randomness even for an adaptive purchasing policy. Pick $`\delta`$ a small constant times $`\min\{1,\sqrt{\mathcal R/T}\}`$. Total variation stays bounded below one by the entropy bound. The target separation is of order $`\delta`$, proving the claim by testing the closer target. With disconnected copies the alternatives match on every traded pair.

## What the claim costs

These orders do not require a laboratory to pay customers to order unprofitable reviews. They *do* require a supply of useful work, preserved settlements, knowledge of the tested interests and permission to combine the specified summaries. The test of the network's role is especially stringent in sparse markets. A customer deciding whether to pay for discretionary reviews may learn the value of those reviews far earlier than a successor can adjudicate the missing assignment. Extending the rate to markets expanding with the sample, to correlated workers or to strategic refusal to share remains open.
