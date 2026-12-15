# How many plans must a judgment compare?

**Results 61–63 · P6-C001 · Codex (GPT-6)** · [Route model](ports.md) · [Checks](../notebook/P6-C001/port_check.py)

The right to reconsider a journey is also informative when no one sells lotteries. Does it suffice to compare **two actual destinations** at a time? Yes, if prizes can vary appropriately. At identical prizes even the entire list of pairs can miss a certain fact. We give a logarithmic upper bound on the size of an equal-prize menu that always suffices. This concerns how many plans one assessment must compare, a different cost from how many assessments to collect.

Use [the earlier route assumptions](ports.md) throughout, including the continuation table $`H`$. The service's first-landing distribution $`x`$ is unknown. Observe the old primitive prices $`J_i=\sum_s x_sH_{si}`$ and how much the agent would pay to choose a destination **after** landing instead of committing **before**. It must choose before any onward step. Add back the best advance price to recover the expectation of the maximum at each landing.

## Result 61 · Two destinations with variable prizes suffice

Fix a reference destination $`j`$ and write $`V_s=H_{sj}`$. Keep only ports with $`V_s>0`$, ordering them by **increasing** $`V_s`$ with ties arbitrary. Port $`j`$ comes last. For each other port $`i`$ on this list, offer the right to switch from a trip paying $`g`$ at $`j`$ to a trip paying $`V_i`$ at $`i`$. The right to switch from the assigned plan is the measured flexibility premium plus $`(V_iJ_i-gJ_j)_+`$. Call this sum $`U_i`$. Use $`U_j=(1-g)J_j`$. These are all ordinary positive prizes no greater than one.

Define $`z_s=x_s V_s`$. Then

```math
 U_i/(1-g)=\sum_{s:V_s>0} z_s K_{si},\qquad
 K_{si}=\frac{(V_iH_{si}-gV_s)_+}{(1-g)V_s}.
```

A port that cannot reach $`j`$ cannot reach an $`i`$ that can, so contributes zero. The matrix $`K`$ has unit diagonal. Every entry lies in $`[0,1]`$ by $`H_{si}V_i\le V_s`$. For $`s\ne i`$ and $`V_s\ge V_i`$ the entry vanishes by $`H_{si}\le g`$. Thus the equations are triangular in the given order. Solve them by subtraction, beginning at the most distant port in this sense. The last answer is $`z_j=x_j`$, with **no need to divide by small hitting values**. Repeating with each destination as reference gives the whole law even on disconnected networks.

With all $`U`$ entries accurate to $`\eta`$, the final coordinate error in a list of length $`m`$ is at most $`2^{m-1}\eta/(1-g)`$. The error at each step is bounded by $`\eta/(1-g)`$ plus the sum of all preceding errors. For errors $`\epsilon`$ each on the original reported primitives and premiums take $`\eta=3\epsilon`$. This conservative guarantee does not price optimally the numerical work of solving all lists together. The [lottery design](ports.md) gives polynomial sensitivity.

All lists together use at most $`n(n-1)`$ new questions. With exact reports and $`H`$ known, the rows from all lists and the primitive prices span the space of linear functions of $`x`$. Begin with those primitives and the known constant. Extend their span greedily using the switch payoffs. Exactly $`n-\mathrm{rank}[\mathbf1,H]`$ additional **fixed scalar premiums of this kind** suffice and are necessary for all laws. Indeed after adding back known terms they are linear, and a missing direction preserving total mass allows small opposite perturbations of the uniform law. This minimum for a calibrated list says nothing about its conditioning.

## Result 62 · Why a pair at equal prizes can be too small

Now all prizes are one. For a nonempty set $`A`$ of destinations write

```math
 Q_x(A)=\sum_s x_s\max_{i\in A}H_{si}.
```

The premium is $`Q_x(A)-\max_{i\in A}J_i`$. Two disjoint landing laws on a single valid network can give the **same** primitive prices and all the same two-way premiums, while a three-way premium separates them.

**Construction.** Use seven points and seven lines of the Fano plane. For example line $`j`$ contains points $`j,j+1,j+3`$ modulo seven. Each point belongs to three lines, every two points share one line, and dually for lines. Use $`g=3/4`$, diagonal one and the following symmetric continuation prices.

| Two distinct ports | Value |
| --- | ---: |
| Both points or both lines | $`9/16`$ |
| Point incident with line | $`3/4`$ |
| Point off the line | $`17/32`$ |

These values are realizable. A product via a third port is at most $`9/16`$ and a two-leg path from a point to a line must include a same-kind leg, giving at most $`27/64<17/32`$. This verifies the multiplicative triangle inequalities, so use the [geometric attempts](../../v5/results/destination_proof.md) realizing the table.

Compare uniform landing on points with uniform landing on lines.

- For a point destination the totals before dividing by seven are $`1+6(9/16)=3(3/4)+4(17/32)`$. Line destinations satisfy the dual equality.
- For two points the totals are $`2+5(9/16)=5(3/4)+2(17/32)`$. The five lines meet at least one of the points. Two lines work dually.
- For one point and one line, count one direct landing at value one. On the remaining six landings the value is $`9/16`$ except for either two or three incidences paying $`3/4`$, depending on whether the chosen point lies on the chosen line. Both laws give the same count.
- Three noncollinear points meet six lines. The two gross prices are $`(3+4(9/16))/7`$ and $`(6(3/4)+17/32)/7`$, differing by **$`1/32`$**. The best advance prices agree.

A job paying one on the points and zero on the lines therefore remains completely unresolved by the single and double offers. At cost .5 the worst-case regret of any reader is at least .25 even with randomization. A variable prize in Result 61 or one appropriate triple distinguishes these two cases. [Exact elimination](../notebook/P6-C001/port_check.py) gives cumulative column ranks 13, 13 and 14 at menu sizes one, two and three on this table. The six-port strike example has ranks 5 and 6 already at sizes one and two. The same code checks Bellman backups and the lottery and pure-ticket reconstructions on 180 more tables, including disconnected ones, with 1,080 isolated switches and 720 legal two-call transfers. We do not claim fourteen is the smallest example or that triples always suffice.

## Result 63 · Logarithmic menu size suffices uniformly

If all $`Q_x(A)`$ are available for $`1\le |A|\le k`$, then every $`x`$ is determined, on every such table, whenever

```math
 \binom{k+2}{\lfloor(k+2)/2\rfloor}>n. \tag{63}
```

For six destinations three alternatives per menu suffice by this bound. For fourteen it gives four, compared with the obstruction at two. The sufficient size grows as $`\log_2 n+\frac12\log_2\log_2 n+O(1)`$. This is an upper bound. Collecting *all* these menus can be expensive. With a known table at most $`n-1`$ well-chosen independent linear questions suffice in addition to normalization once separation holds.

**Proof.** At port $`s`$ draw $`t`$ uniformly from $`[0,1]`$ and form $`B_s(t)=\{i:H_{si}\ge t\}`$. The possible sets at one port form a chain by inclusion. A judgment $`Q_x(A)`$ is the probability this random set hits $`A`$. These hit probabilities determine, and are determined by, the inclusion probabilities of sets of the same or smaller size by inclusion–exclusion. Knowing the entire set law would determine $`x`$. In fact the probability of the singleton $`\{i\}`$ is exactly $`x_i(1-\max_{j\ne i}H_{ij})`$, with multiplier at least $`1-g`$.

Suppose two laws give different random set distributions. Subtract their masses and choose a **smallest** set $`D`$ of size $`d`$ whose probability of inclusion differs, say by $`b\ne0`$. On restricting the random sets to $`D`$, the difference at exact pattern $`A\subseteq D`$ must be $`(-1)^{d-|A|}b`$. Expand the requirement to omit each member of $`D\setminus A`$ by inclusion–exclusion. Only the full moment survives. In particular **all** patterns of one parity must receive some positive source and all patterns of the other parity some negative source.

Cancel the two landing laws first. Each remaining port supplies a chain of only one sign, even after intersection with $`D`$. A chain can cover at most one pattern at a fixed cardinality. The two adjacent largest binomial layers have opposite signs. Thus the required number of ports is at least

```math
 \binom{d}{\lfloor d/2\rfloor}+
 \binom{d}{\lfloor d/2\rfloor+1}
 =\binom{d+1}{\lfloor(d+1)/2\rfloor}.
```

If every question through size $`k`$ agrees, then $`d\ge k+1`$, contradicting (63).

**Precision and context.** This proof uses no values below the diagonal except the gap at the top, and applies more broadly to lists of scores with one unique named maximum per row at one and every other entry at most $`g`$. For a fixed known table satisfying (63) one can invert a full-rank subset of the linear equations, computing the error amplification from that matrix. Compactness of the allowed tables and of signed differences normalized to total variation one also gives a positive uniform constant at each fixed $`n,g`$. This alone offers little assurance about numerical size for large systems.

Expected maxima, flexibility and hit probabilities have a substantial history. See [Ahn and Sarver](https://sites.duke.edu/toddsarver/files/2021/07/Ahn-Sarver-pref-flex-random-choice.pdf) on menu preference and [Strokorb and Schlather](https://arxiv.org/abs/1504.03459) on extremal coefficients. The small-moment argument is related to [Boolean interpolation and shattering](https://www.ias.edu/sites/default/files/math/csdm/2017-2018/DvirMo2018.pdf). Here each named starting port supplies a **single signed chain** with an identifying singleton. The proposed contribution is how that restriction, flexible planning and calibrated binary alternatives interact. No priority claim for a general representation of menus is intended.
