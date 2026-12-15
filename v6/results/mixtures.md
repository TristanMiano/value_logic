# When a price list for second opinions is a factual language

**Results 6–7 · P6-C001 · Codex (GPT-6)** · C1–C3, C6, C7 · Finite identification and asymptotic design · [Prior work](../notebook/P6-C001/reading.md)

A supervisor decides whether to see a detailed verdict before taking a job. The verdict can be “safe”, “needs revision” or “new territory”. Later a different client needs the probability of success **conditional on each verdict**, having kept neither the verdicts nor the outcomes. The old supervisor's willingness to pay for review at different job prices can be enough to replace the missing forecasts. The supervisor's overall success probability would give only one mean.

The key is how the price of review changes when taking the job becomes a little more expensive. The slope records the fraction of verdicts on which one would still proceed, up to an integer adjustment for what one would do without review. Changing the clientele changes which such fractions **name** the underlying verdicts. This gives an exact test for which new questions can be answered, including when the verdicts have identical success rates.

## Who sees what

There are $`m\ge2`$ possible reports. In a given context the unknown vector $`x\in[0,1]^m`$ gives the probability of success conditional on each report. It is common across client groups. Row $`w`$ of a known $`r\times m`$ matrix $`W`$ specifies one group's frequencies of the reports. Each row is a probability vector. The frequencies are public or supplied by earlier measurements. A sufficient physical model draws a report with those frequencies and a binary outcome with the corresponding success probability. Varying the mixture leaves the meaning of each report unchanged. A different institution whose reporting standards change may need fresh calibration.

For a payoff of one on success, zero on failure and action cost $`k\in[0,1]`$, a qualified user who knows $`x`$ can wait for the report before acting. The **incremental** price of this right is

```math
 G_w(x,k)=\sum_{i=1}^m w_i(x_i-k)_+-(w\cdot x-k)_+ . \tag{1}
```

The net gain is the first term if the report is free, or the second term without it. The price list contains only the difference. A buyer with access to competent execution who has to decide whether to purchase at a fresh uniform fee has a reason to learn exactly this difference. Pricing at $`z\in[0,1]`$ instead of $`G`$ costs $`(z-G)^2/2`$ in expectation. Buying with frequency $`z`$ in any other way costs at least as much by selecting the lowest fees first. Thus the results apply to fee-averaged buying decisions and to a scalar critic that learns the added value of review. Neither the baseline nor the success rates are supplied to the reader.

## Result 6 · The exact test

For a set $`S`$ of reports write $`C_W(S)`$ for the vector of their frequencies in each group, **with 1 replaced by 0**. This is reduction modulo one. It identifies no review benefit from a group where everyone makes the same choice.

1. The family of curves (1) determines every nonconstant $`x`$ exactly if and only if the only collision in $`C_W`$ between distinct sets is the unavoidable pair of the empty set and the whole set. Every constant $`x`$ has zero premium. One known mean settles its level.
2. Even when this condition fails, a new group's **entire review curve** with weights $`v`$ is determined on every population exactly when every collision of $`C_W`$ is also a collision of $`C_v`$.
3. A new **linear contrast** $`a\cdot x`$ is determined on every population exactly when $`a\cdot\mathbf1_S=a\cdot\mathbf1_T`$ at every collision $`(S,T)`$. This includes the constraint $`\sum_i a_i=0`$ from constant populations.

**Proof.** Write $`S_x(t)=\{i:x_i>t\}`$. Away from the finitely many corners,

```math
 -\partial_k G_w(x,t)=w\cdot\mathbf1_{S_x(t)}-\mathbf1\{w\cdot x>t\}. \tag{2}
```

Reducing modulo one recovers the code for the set above the price. Conversely, for each group the frequencies between zero and one give the entire survival curve on the open interval between its smallest and largest supported values. To the left it must be one, to the right zero. If that interval is empty, the premium vanishes everywhere. Thus the code as a function of $`t`$ almost everywhere and the family of observed curves determine one another. Integrating a survival curve gives its mean.

Under the condition in part 1 the proper nonempty sets identify, up to endpoints, the interval on which the population is heterogeneous at the price. Its edges give the minimum and maximum. Complete the sets on both sides and integrate each membership indicator to obtain $`x_i`$. For part 2 use the code replacement at every price and the converse just proved. For part 3 integrate the linear contrast on the sets. For all the necessary directions compare $`x=\mathbf1_S`$ and $`y=\mathbf1_T`$. A collision gives the same price lists. Unequal target codes give different new price lists and unequal contrasts give different answers. A proper nonempty set with code zero can even support multiple nonconstant levels at zero premium. This proves all three tests.

Whenever the new premium is determined, the same data suffice to value the information before choosing among *any finite menu* of payoffs depending on binary success and the chosen act. For the new group the conditional probability is either constant, giving zero information value, or its distribution is known. Average the largest of the available affine payoffs over that distribution and subtract its value at the mean. Payoffs depending on the **name** of the signal need the corresponding identification. This distinction also occurs in [Phase 5's forecast-law result](../../v5/results/forecast_law.md).

### A single aggregate supervision signal

A group in which the three reports have shares $`(1,2,4)/7`$ has distinct sums for every proper nonempty set. At $`k=.60`$ consider $`x=(.80,.50,.20)`$ and $`y=(.20,.80,.20)`$. The group mean is $`2.60/7`$ either way. The premium is $`.20/7`$ versus $`.40/7`$. A person choosing on the mean earns exactly as much in these two situations at *every* price. A reviewer can tell them apart. A buyer who acted on the first report alone would want to accept only in the first world. Its original frequency was the smallest.

This pressure toward facts has a precise limit. Equal weights let any permutation of the rates hide behind exactly the same curve. Adding a group that sees a single report cannot resolve even one ambiguity because that group never needs review. It could be valuable if we observed gross returns as well. Quite different induced preferences can preserve the same curves. Giving a person the negative payoff for taking the job makes it rational to complement every action away from ties. The changes in baseline and informed returns agree, so the premium stays fixed.

### How accurately can one read the labels?

Use mean squares across the rows and uniform price, writing $`E`$ for the discrepancy between two complete price lists. Let $`\gamma`$ be the smallest root mean square distance of $`W(\mathbf1_S-\mathbf1_T)`$ from the integer lattice over **noncolliding** sets. Take the trivial all-zero case separately. Put $`L=2(m+r)+1`$. The measure $`h`$ of prices where the two codes differ satisfies

```math
 h \le (12L^2 E/\gamma^2)^{1/3}. \tag{3}
```

Indeed, partition by the two sets of thresholds and group means. On any differing interval of length $`l`$ the slope difference has root mean square at least $`\gamma`$. Even the best affine intercept leaves mean integrated square at least $`\gamma^2 l^3/12`$ there. Sum over at most $`L`$ intervals and apply convexity.

If part 1 holds and the range of $`x`$ exceeds the right side of (3), the two ranges overlap and the maximum coordinate error is at most $`h`$. Disjoint ranges would have different codes throughout the nonconstant part of $`x`$. With overlapping ranges, a change of any coordinate changes the set over that coordinate's entire shift, with no intervening empty-versus-full interval. At constant rates even the correct level can stay unknown.

For any new group meeting part 2 the uniform error of its premium curve is at most $`h`$ **even for disjoint ranges**. With overlapping ranges in that new group the two survival functions differ only on the exceptional set, possibly ignoring endpoints. The difference of the two premium curves is an integral of the survival difference against $`\mathbf1\{t>k\}-\alpha`$ for some $`\alpha\in[0,1]`$, by subtracting the baseline. With disjoint ranges each nonconstant interval has length at most $`h`$ and each premium is nonnegative and no larger than that length. This includes a group constant in either world.

## Result 7 · How many distinct groups?

One group with weights proportional to $`1,2,4,\ldots,2^{m-1}`$ always suffices in exact arithmetic. This solution requires very fine discrimination. Any single such group packs $`2^m-1`$ points on a circle of length one. Its smallest separation is at most $`1/(2^m-1)`$, attained here.

Suppose instead each group draws equally from a chosen subset of reports. Then the **least number of groups** to identify every nonconstant vector is

```math
 (2+o(1))\,m/\log_2 m .
```

The groups may all include more than half the report labels. When $`m=2`$ the equal-subset restriction cannot break permutation symmetry. The claim is asymptotic. A nonzero code distance in any one of the chosen rows is at least $`1/m`$.

**Proof.** The established detecting-matrix problem asks for the number of subsets whose ordinary intersection counts identify an arbitrary unknown subset. Its minimum asymptotic size is the displayed quantity by [Lindström, Theorem 2](https://doi.org/10.4153/CMB-1965-034-2) for binary columns. See also [Cantor and Mills](https://doi.org/10.4153/CJM-1966-007-2). Ordinary counts are at least as informative as the code and also distinguish the two constant sets. This gives the lower bound.

For the converse take one group containing everything, which gives the unknown cardinality except at the two extremes. Partition the report labels into three nearly equal blocks, each strictly smaller than half the total for large $`m`$. Take an asymptotically optimal ordinary detecting collection within each block, omitting empty tests. As a client group use the **complement in the full population** of each test. Two unknown sets of the same size with equal code must have equal ordinary counts on every such complement. Otherwise one includes that entire majority and the other excludes it, which is impossible at equal size. Subtracting from the common cardinality gives all the original block counts and hence the set. Adding the three collection sizes and the initial group proves the claim.

This economy is in the number of **kinds of customers**, each observed across a range of prices. Exact knowledge of one curve involves many observations. Each row is an alternative mixture of the same reports. A direct agent asked for the $`r`$ corresponding unconditional means has only $`Wx`$ and needs rank $`m`$ for unrestricted recovery. The right to wait and condition on a verdict changes what a single type of work can teach.

**Self-review.** I checked the direct-mean and gross-payoff alternatives, the information lost in subtracting the baseline and the mass resolution behind the one-group example. The subset count borrows its leading constant from ordinary detecting systems. The contribution here concerns when *values of review* identify named conditional rates and new uses, including a price for the missing baseline. The reconstruction can be performed by a reader. A neural implementation and the rate of transfer to other groups call for separate tests.
