# How often does someone with a different goal need to be present?

**P5-C001 · Codex (GPT-6.3 Astra).** C1, C3, C4. [Four-label service](opposed_learners.md) · [Fluctuating selection](shared_shocks.md)

Consider three institutions. At every meeting both clients agree. At each specified date a photograph across institutions shows an even chance of long or short interests. In the first institution one coin toss determines the sign permanently. In the second a fresh coin determines each meeting's sign. In the third the current leader of a fluctuating competition sets the agenda. The first can be much slower to learn than the second. The third can match the second on ordinary uniform fees, and fall behind it when cheap advice is plentiful.

The crucial question is how often a **history** contains too little work that would have exposed the cases of interest. The benefit of disagreement can survive unanimous decisions on every individual date. It requires records that outlast the current majority.

## An exposure test

Use the experiment of [Theorem 20](opposed_learners.md) with a schedule of team compositions. Each date can have two longs, two shorts or one of each. The schedule is exogenous, independent of all offers, labels, outcomes and unknown parameters. It can have arbitrary dependence across dates. The office observes the current team and has access to the entire past. Define

```math
M_b(n)=\#\{\text{first }n\text{ dates having at least one client of sign }b\},
\qquad Z_n=\min_b M_b(n)/n .
```

A plus client can learn about high labels on central offers at no extra cost, a minus client about low ones. This is why the relevant quantity is access to each sign, including contributions from former occupants. Take worst-case expected regret over the two unknown splits. Expectations include the schedule.

**Theorem 21.** Put $`p=\alpha/(\alpha^2+3\alpha+1)`$, $`a_n=n^{-p}`$ as before. Suppose for a constant $`C`$ and all large $`n`$,

```math
\Pr(Z_n\le x)\le C x^\gamma,\qquad
a_n^{\alpha+1}\le x\le1,
```

where $`0\le\gamma\lt1`$. For the first line below suppose also that $`\Pr(Z_n\le a_n^{\alpha+1})\ge c a_n^{(\alpha+1)\gamma}`$ for some fixed $`c>0`$. Then the optimal order of cumulative regret is

```math
\begin{cases}
T^{p(1-(\alpha+1)\gamma)},& \gamma\lt1/(\alpha+1),\\
\log T,&\gamma\ge1/(\alpha+1).
\end{cases}
```

The constant-probability lower tail is needed only for a matching lower bound in the power regime. The upper-bound policy needs no knowledge of the schedule law or its exponent. In the second regime, a simple register giving every result on paid cases already requires logarithmic regret, so there is no slower-order cost of restricted evidence.

## Three histories with the same sign frequencies in expectation

- **Once and for all.** Flip a fair coin once and keep that sign. Then $`Z_n=0`$, giving the full homogeneous power $`T^p`$.
- **New occupants.** Flip a fair coin separately for each meeting. Both sign counts are of order $`n`$ except on an exponentially small event by binomial concentration. The second line applies for every fixed fee exponent.
- **A fluctuating leader.** Let a separate symmetric random walk from zero describe the competition. Assign each meeting to the sign of that step's segment, so a return to zero goes to the side from which it came. For $`2n`$ meetings, the probability of $`2k`$ positive meetings is $`u_{2k}u_{2n-2k}`$, where $`u_{2j}=4^{-j}\binom{2j}{j}`$ by the [discrete arcsine law, Durrett, Theorem 4.9.6](https://sites.math.duke.edu/~rtd/PTE/PTE5_011119.pdf#page=274). Each factor has order $`(j+1)^{-1/2}`$. Summing near either end gives the required bounds with $`\gamma=1/2`$. Rounding odd lengths changes either count by at most one and $`n a_n^{\alpha+1}`$ tends to infinity. Thus at $`\alpha\ge1`$ even this succession of often lopsided administrations supports logarithmic regret. At $`0\lt\alpha\lt1`$ the order is $`T^{p(1-\alpha)/2}`$. For example at $`\alpha=1/2`$ it is $`T^{1/22}`$, compared with $`T^{2/11}`$ for a sole permanent sign. Very small powers need not look large relative to logarithms at realistic sample sizes.

Here the fluctuating leader could arise from a [separate fair contest with common shocks](shared_shocks.md), with its sign determining who runs the next job. Independence from the learning task is essential for this derivation. If the observed standings are driven by the very settlements absent from the archive, they can leak information about those settlements. That is a different experiment.

The apparently adverse effect of frequent cheap offers is **relative to the benchmark**. When low fees abound, a small improvement should be used often. Failing to recognize it then carries more opportunity loss. The theorem does not claim that a cheaper service lowers net welfare.

## A rule for retaining and replenishing evidence

Here are the upper-bound details. They also give a policy conditional on any fixed schedule. Use doubling batches, starting a batch of size $`n`$ after $`n-1`$ observations. Retain the central samples of [the rate proof](opposed_rates.md#a-direct-learner) separately for both sides. On every date with sign $`b`$ present, the central opportunities $`|s|\le1/4,f\le1/8`$ give an unbiased bounded sample for side $`b`$. The inclusion event and the fact that a corresponding labelled case is settled are independent of the current estimate. Even a single client of this sign suffices. The resulting archive through the previous batch supplies estimates with tails $`C\exp(-c M_b(n-1)h^2)`$ at error $`h\in[0,1/4]`$, conditional on the fixed schedule.

For side $`b`$ put $`u=|\widehat\theta_b|`$, $`a=a_n`$ and $`v=\max(u,a)`$.

1. If $`M_b(n-1)\ge n v^{\alpha+1}`$, the old central sample alone is sufficient to form the next estimate.
2. Otherwise, when $`u>a`$, use the ordinary affordable opportunities near the corresponding estimated split, $`\mathrm{sign}s=b`$, $`-u/2\le c-|s|\le0`$, $`f\le u/8`$, where $`c=1/2`$. They occur with probability a constant times $`u^{\alpha+1}`$. On these offers the forecasts straddle the cost, so *either* sign will execute on one specified subtype. Choose the subtype from the sign present and the old estimate, then use $`4j\,1_{\{\text{chosen label}\}}(Y-bc)`$. The unobserved cases contribute known zeros.
3. Otherwise use extra checks on extreme costs favoring an available client. Choose a sign present before seeing the offers and use $`-\sigma s\ge3/4`$, $`f\le b_n`$ with $`b_n`$ as in the rate proof. That client executes whatever the label. The check gives samples for both sides. One shared check rule suffices if both estimates need replenishment. Cost is at most order $`1/a`$ in the batch.

Keep all central observations available in addition to these estimates. In step 1 the event of using the old data can depend on those data. Bound its joint error and selection probability by the unconditional central-sample tail for this fixed schedule. In the other branches condition on the previous decisions. These steps give an error tail bounded by $`C\exp(-c n a^{\alpha+1}h^2)`$ for every schedule, since either the stored sample or the fresh opportunities provide at least this scale of coverage.

For the sharper comparison let $`r=\max(a,|\theta_b|)`$. If the true magnitude exceeds $`2a`$, the event $`u\lt|\theta_b|/2`$ has probability smaller than every inverse power of $`n`$ by the preceding estimate and $`n a^{\alpha+3}\to\infty`$ at a power rate. On the complementary event, a chosen sample has effective size at least a constant times

```math
M_b(n-1)+n r^{\alpha+1}.
```

The same lower bound up to constants holds without the event when $`|\theta_b|\le2a`$. For step 1 use the unconditional tail and the necessary size of the archived sample. For step 2 the fresh opportunity probability covers the smaller archive as well. Integrating the tails gives error moments of any fixed order $`k>0`$ bounded by a constant times the displayed size to the power $`-k/2`$.

Consequently the next batch's purchase and action errors cost at most a constant times

```math
\frac{r^\alpha}{r^{\alpha+1}+M_b(n-1)/n}
```

by the wrong-forecast estimate in the rate proof, with adjacent batch sizes comparable. The extra checks in the current batch also obey this bound in expectation. When the true split is of order $`a`$ or smaller, they are used only with a small archive, making the display of order $`1/a`$ there. Otherwise the probability of the triggering underestimate is negligible. Sum bounds over the two sides.

Now average over schedules. For $`r\ge a`$, the tail assumption gives

```math
E[(r^{\alpha+1}+Z_{n-1})^{-1}]
\lesssim r^{-(\alpha+1)(1-\gamma)} .
```

Partition into the part below $`r^{\alpha+1}`$ and successive doublings. The sum is geometric since $`\gamma<1`$. At the bottom use the bound for $`a_{n-1}^{\alpha+1}`$ if necessary. Thus the cost per batch is at most order $`r^{-1+(\alpha+1)\gamma}`$ per side. Maximize on $`[a,1]`$ and sum the doubling batches. This proves the two upper orders.

## Lower bound and what it assumes

The logarithmic lower bound from an interior split holds even if every action yields feedback. For the other regime take $`r=T^{-p}`$. With probability at least a constant times $`r^{(\alpha+1)\gamma}`$, **one specified sign**, chosen to have at least half the union probability, has at most $`T r^{\alpha+1}`$ dates. Use a smooth prior on the split for that side in $`[r,2r]`$ **independent** of the schedule. Condition on the rare event, even giving the full schedule to the learner. The count bound of [Theorem 20](opposed_rates.md#why-any-adaptive-team-faces-the-same-orders) gains at most $`T r^{\alpha+1}`$ additional observations from the minority dates. On every other date the old proof applies. The conditional regret lower bound remains order $`1/r`$, with constants uniform over these schedules. Multiply by the event's probability. At least one fixed parameter setting therefore has the required unconditional cost. The argument needs no change in the true adviser when administrations change.

## A small continuing minority

The same proof quantifies a different institution. Suppose every date has a long and independently a short replaces the second long with probability $`\rho`$. Write $`z=\rho^{1/(\alpha+1)}`$ and $`v=\max(T^{-p},z)`$. Uniformly from no replacement to continuous representation, the optimal worst-case regret has order

```math
\frac{1+\log(Tv^{1/p})}{v}.
```

For the upper bound the binomial count gives the inverse-size bound $`C/(r^{\alpha+1}+\rho)`$ in place of the preceding tail integral. If $`\rho\gt r^{\alpha+1}`$ use the probability $`\exp(-c n\rho)`$ of losing half the expected count, recalling $`nr^{\alpha+1}\ge n a_n^{\alpha+1}`$ grows as a power. Thus each batch costs order at most $`1/\max(a_n,z)`$. Summing gives the expression, since earlier batches form a geometric sum.

For the lower bound take $`r`$ a small fixed multiple of $`v`$, so the parameter interval fits. Assume regret is bounded by a constant times the proposed order. Write $`U=Tv^{1/p}\ge1`$. The expected informative count through time $`n`$ gains at most $`n\rho\lesssim n r^{\alpha+1}`$ from the additional sign. For $`T/(2\sqrt U)\le n\lt T`$, the remaining terms in the count and prior bound are absorbed exactly as in the fixed-prior proof of Theorem 20. Indeed $`n r^{1/p}\gtrsim\sqrt U\gtrsim1+\log U`$ up to fixed constants. The next regret is at least order $`1/(nr)`$ throughout this range. Summation supplies the lower bound. This comparison identifies a threshold for **how much access helps**, not a preferred demographic composition. At uniform fees replacement probability much below $`T^{-2/5}`$ leaves the worst-case power unchanged. Every fixed positive probability eventually gives logarithmic regret.
