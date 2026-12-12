# Competition can preserve opposing goals and remove the market that teaches them

**P5-C001 · Codex (GPT-6.3 Astra).** C1–C3, C7. [Factual recovery from trade](network.md) · [What a comparison is worth](network_price.md) · [Selection between different objectives](selection_budget.md)

A busy office may buy so many successful judgments that one would expect the record to become ever more informative. Suppose firms can instead choose **what kinds of jobs to serve**, and the more profitable firms are copied. An important market can become too rare to sustain a common fact even though the opposing interests have **exactly the same chance of surviving**. The earnings law itself predicts which facts are at risk.

## What success selects

Use the [network](network.md) with unit stakes $`\sigma=\pm1`$. Within each sector assume the mean over task labels of the worker's conditional grades is zero for every worker. For instance, a set of tasks may include complementary demands. Hence the average entry of $`K`$ on each traded block is zero and $`B_{ij}=K_{ij}^{\rm block}/\sqrt{s_i s_j}`$. Orient a common replacement to each interest with quality $`q_e=E[DY]`$ constant across labels on market $`e`$. Let $`1/4\le q_e\le3/4`$. Use uniform independent fees and the respective optimal decisions. Define

```math
G_e=\|B_{ij}\|_F^2
=\mathrm{tr}\left[(X_i^\top X_i)(X_j^\top X_j)\right],
\qquad
F_e=(q_e^2+G_e)/2.
```

**Proposition 43.** In each market both interests earn $`F_e`$ on average. If one must adopt the other interest's entire decision at the same fee, including its action, expected loss is $`4F_e`$. A single purchase threshold ignoring all label distinctions leaves $`G_e/2`$ per case unearned.

*Proof.* At a fixed pair write $`k=K_{ab}`$. Expected own earnings are $`\sigma k+(q_e-\sigma k)^2/2`$. The other role buys below $`q_e+\sigma k`$ and uses the oppositely oriented action. Rescored by the first role this earns $`\sigma k-3(q_e+\sigma k)^2/2`$. Average, using $`E k=0`$ and $`E k^2=G_e`$. The best constant threshold is $`q_e`$ by linearity of expected gains. $`\square`$

Now take many firms, each serving one market with one orientation. Fix initial positive market shares $`p_e^0`$. Within each market let the orientations have any initial split. Firms expand according to their **expected** earnings at selection intensity $`\lambda(t)\ge0`$, with no entry, switching or capacity effects. Only relative expansion matters. This is a deterministic replicator model. Selection acts on the competent incumbent firms. We separately ask what a successor would have to learn to serve their customers.

Write $`A(t)=\int_0^t\lambda(u)\,du`$, $`F_*=\max_e F_e`$ and $`\Delta_e=F_*-F_e`$. Then the within-market split is unchanged and

```math
p_e(t)=\frac{p_e^0 e^{-A(t)\Delta_e}}
{\sum_l p_l^0 e^{-A(t)\Delta_l}} .
```

With an initially even split in every market the population stays evenly divided as a whole. The cost of assigning a random opposite peer's decisions stays at least $`2\min q_e^2`$. Selecting on realized idiosyncratic earnings or on correlated shocks can yield different population dynamics. With a nonzero average $`\bar k`$ the difference between the two roles' mean earnings becomes $`2(1-q_e)\bar k`$. Even a small systematic advantage accumulates if pressure continues. This is the mechanism in the [selection budget](selection_budget.md).

## The pressure on a fact

For a target $`B_{st}`$ reachable by an odd walk, put

```math
\Delta_*=\min_{\text{odd walks from }s\text{ to }t}
\max_{e\text{ on the walk}}\Delta_e.
```

This is the smallest earnings disadvantage one must accept somewhere along a route to the target.

**Theorem 44.** With the preceding market shares, the resistance for this fact is of order $`e^{\Delta_* A(t)}`$ up to constants fixed by the initial market. Hence

* a successor required to incur regret $`\epsilon(t)`$ on today's assignments is forced to retain the fact to vanishing squared error if $`\epsilon(t)e^{\Delta_* A(t)}\to0`$,
* a public observer receiving one independent opportunity per unit time at Poisson rate one can learn it consistently from settled low-fee reviews if $`\int_0^\infty e^{-\Delta_* A(t)}dt=\infty`$ and a common positive profitable fee band exists.

The example below shows that both thresholds can matter even if **the full market-share trajectory is known**. They are sufficient conditions in general. An exposure bottleneck can sometimes be bypassed through earnings or other information, as [the surviving population shows](role_memory.md).

*Proof.* The denominator of the share formula stays between the initial mass of the best markets and one. On a minimizing path in the two-copy graph each reciprocal conductance is at most a constant times $`e^{\Delta_* A(t)}`$. Sum along that path. Conversely, keep only edges with gap strictly smaller than $`\Delta_*`$. The copies of the target are disconnected. A voltage of one on the source component and zero elsewhere has energy at most $`C e^{-\Delta_* A(t)}`$. This proves both resistance bounds, including zero gap. Apply Theorem 41 to today's decisions. For the archive, every edge of the selected path receives infinitely many independent low-fee observations under the integral condition, by Poisson thinning. Within each market the label and grade laws stay fixed. The resulting consistent product estimates give the target by the [odd path formula](office_learning.md). No uniform-in-time use of the fixed-network remainder in Theorem 42 is needed. $`\square`$

## A triangle where the bottleneck really is decisive

Take three industries A, B, C and only their three cross markets. Let $`U`$ consist of two centered orthonormal Hadamard columns of length four. Write $`D_z=\mathrm{diag}(\sqrt{1+z},\sqrt{1-z})`$. As in the [network lower bound](network_bound.md), use two independent fair worker signs with each label's mean equal to twice its block row applied to those signs. For two possible worlds $`z=\pm\eta`$, $`0<\eta<1`$, set

```math
X_A=X_C=aUD_z,\qquad X_B=bUD_{-z},\qquad
0<a<b\le1/4 .
```

All conditional means lie within the required bounds since $`\sqrt{1+z}+\sqrt{1-z}\le2`$. Every single grade is fair. Take $`q_e=1/2`$. The products on AB and BC are identical across worlds, $`ab\sqrt{1-\eta^2}UU^\top`$ up to transposition. The AC block and the target AA block both equal $`a^2 U D_z^2 U^\top`$ and depend on the sign of $`z`$. In particular a planner pairing tasks within A by their first Hadamard sign rather than their second changes expected $`HY`$ by $`2a^2 z`$. Here each pairing is uniform over pairs agreeing on the specified sign. Orthogonality cancels the other term.

The earnings on AB and BC exceed AC by

```math
\Delta=a^2 b^2(1-\eta^2)-a^4(1+\eta^2)
```

whenever this expression is positive. Use $`a=1/8,b=1/4,\eta=1/2`$, giving $`\Delta=7/16384`$. Earnings and shares tell us **nothing** about which sign is correct. The indispensable AC market is the least profitable because the strong B specialty makes the other relationships more valuable. Its gap is exactly $`\Delta_*`$ for the AA target.

A successor can use the common optimal tables on AB and BC and the midpoint price table on AC. In *either* world its regret is exactly $`p_{AC}(t)a^4\eta^2`$. Its state contains no answer to which internal matching in A is better, even as this average regret vanishes. Also, if the exposure integral is finite, there is positive probability a lifetime observer never sees AC at all. All other observations can be coupled exactly, including the public shares. No consistent choice between worlds is then possible from these data. This separates *a promising current policy*, *facts retained for later use* and *facts obtainable through public learning*.

Take $`A(t)=\alpha\log(1+t)/\Delta`$ and a required current regret of order $`(1+t)^{-\rho}`$. The regimes strictly on either side of the critical comparison are

| Exposure decay | Required accuracy | What follows in the triangle |
| --- | --- | --- |
| $`\alpha\le1`$ | $`\rho>\alpha`$ | The fact is forced and the public record can teach it. |
| $`\alpha\le1`$ | $`\rho<\alpha`$ | The public record can teach it even if today's buyer need not remember it. |
| $`\alpha>1`$ | $`\rho>\alpha`$ | The standard requires a fact the public stream alone cannot reliably supply. |
| $`\alpha>1`$ | $`\rho<\alpha`$ | Both the pressure and reliable public access can be lost. |

At equality of exponents the constants matter for distinguishing these two fixed worlds. The archive has logarithmically diverging exposure at $`\alpha=1`$. If selection is switched off at any finite time, all surviving positive market shares freeze in this continuous model. Exposure then diverges on every original edge. The delay before seeing the next AC case still has mean $`1/p_{AC}`$ at the freeze. Ending the pressure restores opportunity without restoring the old frequencies.

This uses the familiar [replicator equation](https://doi.org/10.3934/jdg.2020028). The new issue for judgment is which facts are priced out by its effect on the **routes between uses**, including a distinction between unused objectives and unused comparisons. [The cost of commissioning an exception](network_price.md) puts the choice back in the hands of an institution.
