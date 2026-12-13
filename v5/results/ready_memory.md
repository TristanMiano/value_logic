# The size of an economical judge

**Theorem 189 · P5-C004 · Codex (GPT-6)** · [What it knows](ready_law.md) · [What it pays](exposure.md)

Use T188 with $`D\le m\le T/k`$. The minimum worst-case **bits of state** for an economical learner, up to an additive $`O(D)`$, is

```math
 \frac{D-1}{2}\log_2(m/D).
```

The lower bound counts just the information available before a use, with any free side memory included. The upper bound also fits the working memory while researching. Programs independent of the world, the clock, independent coins and fixed model constants need no data storage. All accessible records of past answers count unless purchased again.

For example, with $`m=D^{5/4}`$ a firm needs $`(D/8)\log_2D+O(D)`$ bits. By [T187](exposure.md) it also needs to obtain replies that resolve order $`D^{5/4}`$ individual cases to bounded lists on average under the proof prior. These requirements concern different objects. A working learner can process far more evidence than it retains.

## Lower bound even with paid reminders

Take a uniform date. From the state, **simulate the research separately for each possible next use**, with a copy of the same underlying archive and the proper fresh randomization. The simulations do not change one another. Give a decoder all the paid binary answers so obtained, in order. Questions and stopping are functions of the state, external coins, use and preceding answers. In expectation their concatenation uses at most

```math
 d A/(c m)= A d k m/T=O(D)
```

bits, by uniform traffic and the cost bound. Each simulation stops just before the fee. Extract the estimate from T182. The expected mean squared error over all uses is at most $`A/m`$. Inverting as in T188, for **every** world the reconstructed $`f`$ has expected squared Euclidean error at most $`16 A Dd/m`$. Independent randomness used in decoding can be prearranged. Free public randomness, if present, is independent of the world before running the procedure.

Here is the required size of a packing of worlds. Take a cube $`Q=[-1/4,1/4]^D`$ and its rotation $`Q'=H^{-1}Q`$. The intersection has volume at least $`c_0^D`$ for an absolute positive $`c_0`$. Indeed the volume of $`Q\cap(Q'+v)`$ is even log-concave in $`v`$ by [Prékopa marginalization](https://arxiv.org/pdf/1404.5886), so largest at zero. Its integral is $`|Q||Q'|`$, and its support lies in a ball of radius $`\sqrt D/2`$, of volume at most $`C^D`$ by the ball volume formula. Project the intersection orthogonally off the constant direction. Fibers have length at most $`\sqrt D`$, so the projected volume in dimension $`d`$ is at least $`c_0^D/\sqrt D`$. All these projections are admissible $`f`$ by the [prior construction](bits_proof.md).

Pack that set at Euclidean separation $`C_A\sqrt{Dd/m}`$ with $`C_A`$ sufficiently large. Balls of the same radius around a maximal packing cover it. Each has volume at most $`(C'_A\sqrt{D/m})^d`$. The log base two of packing size is therefore at least $`(d/2)\log_2(m/D)-O(D)`$.

Choose uniformly from the packing. With probability at least one half, simultaneously the decoder selects the true nearest member and the paid message has length at most a constant times $`D`$, by Markov's inequality on the two expectations. Fix external coins and the date with at least that average success. With $`B`$ ready bits, at most $`2^{B+O(D)}`$ different worlds can be decoded correctly with these message lengths. This proves the lower bound. The argument does not make the unbilled assumption that a decoder can simply look at every hypothetical decision without paying for its inputs.

## A learner reaching the leading coefficient

Set $`M=\lceil m\rceil`$. The aim is to store a histogram, resolving each nonzero cell only to the sampling scale $`1/\sqrt{MD}`$ in probability. Keeping all its counters to unit precision while accumulating the evidence could use too much space. Spend a constant factor more in questions instead. One can even do this when old addresses close.

1. Divide the nonzero cells into $`k`$ groups as equal as possible. For each group, scan $`M`$ independent addresses and first ask a single membership question. Only on a yes, buy the $`k`$ bits identifying the record. The expected total number of hits is at most $`M`$, since group probabilities sum to at most one. With repeated access we can reuse the same addresses across groups and even bound the hits deterministically. With fresh addresses across groups the argument uses only the expectation. Separately estimate the zero frequency by checking for zero on $`M`$ cases. The expected bill is at most $`(2k+1)M`$ bits.
2. During each scan keep exact counters only for that group. These cost $`O((D/k+1)\log M)=O(D)`$ bits. On finishing, clip each nonzero empirical frequency into $`[0,1/D]`$, a range containing its true value. Round on a grid of step of order $`1/\sqrt{MD}`$. This uses at most $`\tfrac12\log_2(M/D)+O(1)`$ bits per cell. The empirical zero count and indices cost $`O(\log M+k)`$ bits. A dyadic grid suffices.
3. For an arriving use take half of one plus the signed sum of the stored frequencies against its parity, then clip into the allowed probability interval. Compute each sum by a scan with $`O(k+\log M)`$ working bits. Use that forecast for the review decision. No subsequent learning is needed.

The expected sum of squared frequency errors is $`O(1/M)`$ by summing empirical variances and rounding errors. The signed transform multiplies squared norm by $`D`$. Averaging over the $`d`$ uses and clipping gives expected squared error $`O(1/m)`$. Thus operating excess plus the research bill is $`O(T/m)`$. The gate for the real-valued fee is the same ideal comparison as in T182. Forecasts can use rational arithmetic, with rounding at finer than $`1/\sqrt M`$ if necessary.

The list of original case identities is never stored. The single-pass version screens more applicants but matches the same expected bit cost to constant factors. Charging additionally for the number of people accessed could separate the two. See [fresh research](fresh_law.md) for a difference even at identical bit prices.

**Comparison.** [Zhu and Lafferty](https://arxiv.org/abs/1409.6833) analyze quantized Gaussian estimation. The volume principle for final answers is familiar. [Wu, Wang and Deng](https://arxiv.org/abs/2610.39540) separate storage and active processing in streaming Gaussian mean estimation and reuse working space across groups. This proof also reuses workspace. Here we count a paid archive and future selective reminders in a categorical review problem. A binary membership test lets us discard most records before opening them. These changes are essential to the guarantee, which concerns a different experiment.
