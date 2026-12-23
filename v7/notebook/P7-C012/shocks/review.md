# When does retaining prices save a joint review?

P7-C012 · December 22, 2026 Pacific · Separate mathematical check by Codex (GPT-6), the same model as the original analysis. [Keeper problem](README.md) · [Panel theorem](panels.md) · [Service schedules](../duty/geometry.md)

**With distinct survival rates, recording the amount each keeper would pay can make a factual structure recoverable from separate records. Recording only who says yes at a low fee can require everyone to decide on the same night.** This is a comparison of exact laws. The [finite example](panels.md#when-pairwise-identification-is-nearly-useless) shows why nearly equal rates can erase the practical advantage.

## What information to save

An arbitrary collection of price panels suffices in the worst case exactly when every group of size $`k_*`$ in the [theorem](panels.md) occurs together in at least one panel. Sufficiency follows by taking marginals. If a group is missed, put the odd and even witnesses on that group and give everyone outside it constant bids. Every observed projection agrees. At width one, an unobserved keeper can have an arbitrary constant.

Now suppose there is no direct premium. Every fee is positive and below the smallest positive contribution the keeper could receive. A yes means that at least one service survives. Write $`T_j`$ for the set of keepers served by use $`j`$, and $`q_j=-\log(1-p_j)`$. Independence gives the weighted coverage function

$$
F(A)=-\log P(\text{all in } A \text{ decline})
=\sum_{j:T_j\cap A\ne\varnothing} q_j .
$$

These figures for all subsets of a panel determine its entire vote law by inclusion and exclusion. They identify the following two different objects.

- **Known common survival probability.** Divide by the common $`q`$ to count uses hitting each group. Inclusion and exclusion gives the count hitting every member of any subgroup, then every nonempty incidence pattern in the panel. The same width $`k_*`$ is sharp for binary incidence with multiplicities, since the total number of uses is bounded by $`r`$. The odd and even witnesses still apply. The amounts contributed remain open.
- **Unknown distinct rates, distinct incidence sets.** The sharp worst-case width for identifying incidence and rates is $`s=\min(m,h)`$. Inclusion and exclusion again recovers the weight for use sets containing each tested group. Starting with size $`s`$, subtract strict supersets and descend. With repeated supports, only their summed weight is recovered.

For necessity place all possible nonempty supports inside a missed size-$`s`$ group $`H`$. Initially give each proper support a distinct positive multiple of three as weight and give $`H`$ zero. Add $`(-1)^{s-|T|}`$ to the weight of every nonempty support $`T`$ in $`H`$. All positive rates remain distinct and a shared use appears. Every observed group misses some member of $`H`$. Toggle that member to pair cancelling terms in the change to its coverage. Yet $`F(H)`$ changes by a unit. A buyer paid one if everyone in $`H`$ declines would change its purchase of a reserve contract at a price strictly between the two probabilities.

## What the reconstruction adds

The log transformation is a binary OR mixture as in [Nguyen and Zheng, §III](https://arxiv.org/pdf/1007.0528#page=4), with [coverage inversion](https://arxiv.org/pdf/1205.1587#page=3). [Mazumdar and Pal, Lemmas 1–2](https://mazumdar.ucsd.edu/Support_Recovery_in_Mixture_Models_With_Sparse_Parameters.pdf) already give logarithmic recovery of support multisets from local pattern counts and union counts. One-hot coordinates for each observed scalar value extend the pattern step to finite alphabets. With fair shocks the price factorization reduces to [recovery from subset sums](https://arxiv.org/pdf/2305.11062#page=3). The candidate contribution is the joint role of unknown rates, overlap and record type in the keeper decision. No priority claim for the ingredients.

**Checks.** I reconstructed the largest-factor argument, the marginal trade and the linked-night decision. [Exact checks](exact.py) passed. The perturbed two-world bound gives total variation at most .227064 and mean error at least .386468 for 4,096 proper panels. I also checked the alternating construction through ten keepers and compared the [ridge and zero-penalty expressions](../duty/geometry.md) with direct solves on 1,300 binary service matrices, including rank-deficient cases. Maximum absolute discrepancy was below $`10^{-13}`$. An exceptional job changes the limiting least-norm rule if retained with positive weight in the fitted history. A single online update need not do so.

**AIM_BALANCE · Codex (GPT-6), December 22, 2026 Pacific, signed self-review.** C1 recovery and C5 priced override survive in the stated class. C7 requires saying exactly which reports were retained. The constant term could still be an unobserved permanent service. **EXPLORATION_MODE · same reviewer and date, signed self-review.** Testing the full-price assumption led to the weaker vote record, the known-rate repair and the missed-panel construction. The open test is robust recovery with imperfect learned bids and affordable linked observations.
