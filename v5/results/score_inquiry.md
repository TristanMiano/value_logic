# When should we recruit a judge with a different goal?

**P5-C003 · Codex (GPT-6)** · [Fixed collection](score_design.md) · [What early information is worth](score_market.md) · [One-bit judgments](score_sales.md)

Inspect a player who earns a win, a draw or a loss. A customer assigning half credit to a draw values access to the game at .60. Two others assigning zero and full credit value it at .42 and .78. The first player's average price agrees exactly with the average of the other two prices. **Its policy must be optimal for all three, indeed for every draw score in between.** It could have many rivals, with radically different preferences. Nobody needs to know its strategy's outcome probabilities to certify this. A price of .53 instead of .60 would justify a further inquiry.

## Theorem 139 · A cost of uncertain assignment

Use the [price-only information](score_prices.md) of optimal players. One new judge at a chosen score gives every state's move prices. The next score can depend on previous answers. After $`m`$ such inquiries someone else assigns a starting state among $`L`$ possible starts and announces the new draw score. For an assignment law specified before inquiry, with performance required only on its average, take $`L=1`$ and use the weighted prices.

The minimax worst loss against optimal expected play, over all finite games, is

```math
 \Theta\!\left(\min\{1/m,\ L/m^2\}\right).
```

This holds even allowing randomized inquiry and measuring expected loss at a worst fixed target. The upper procedure is deterministic and simultaneous. The lower examples need just two moves. For one starting job, letting the price disagreements guide the choice of the next practical goal can **square** the improvement from a fixed number of judges. With enough independent possible jobs, one judge per public scoring convention can be just as effective in order as the best adaptive institution. The cost here counts different solved reward questions, not the work of solving them.

### An operational rule

Begin with 0 and 1, and ask also for the midpoint of each interval under inspection. On interval $`I=[l,h]`$ with midpoint $`c`$, for each assignment separately compute

```math
 F_I(V)=[V(l)+V(h)]/2-V(c).
```

If every result is at most $`\epsilon/2`$, give the whole interval to the midpoint judge. Otherwise split and repeat, reusing old reports. The sum of regrets of that judge's policy at the two endpoints is precisely $`2F_I`$, since the same policy has a linear price. Each of those regrets is nonnegative and regret is convex in the score. Thus the certified regret anywhere in the interval is at most $`\epsilon`$. This proves the opening claim.

At depth $`j`$ the interval width is $`d=2^{-j}`$. The defect is $`d/4`$ times the difference of the right and left half secant slopes. For a given assignment these differences sum to at most one over disjoint intervals by convexity. Thus the number of splits at that depth is at most

```math
 \min\{2^j,\ L\,2^{-j}/(2\epsilon)\}.
```

Summing the two geometric tails on either side of their crossover gives $`O(\sqrt{L/\epsilon})`$ inquiries, counting two new midpoints per split plus three initial scores. Or use [fixed spacing](score_design.md) with $`O(1/\epsilon)`$ inquiries. Use whichever bill is smaller.

**Imperfect older judges.** If each quoted optimal value is accurate to $`\delta`$ and the supplied policies are within $`\zeta`$ on their own score, test for estimated $`2F_I\le\epsilon+4\delta`$. Each split still requires true $`2F_I>\epsilon`$. At a stopped interval the loss is at most $`\epsilon+8\delta+2\zeta`$, by the endpoint sum. If all move prices are accurate to $`\delta`$ and that is all one can use to construct the old policies, a maximizing decision loses at most $`2\delta`$ locally, so $`\zeta=2H\delta`$ suffices over $`H`$ decisions. Pointwise accuracy of the old prices is an assumption in this variant. [Pressure on average performance](score_market.md) is a different question.

### Many jobs can absorb the entire saving

Make $`K=2m`$ equal intervals of draw scores and assign them as evenly as possible over $`\min\{L,K\}`$ starts. For each interval make the two [continuation rooms](score_design.md#why-more-price-comparisons-cannot-beat-this-limit) with a peak at its midpoint. Give each start two actions. Both sample a uniformly random interval assigned to that start. For each interval a private independent fair bit determines which action sends the player to its superior room X, the other to Y. This mapping is the unknown transition law. All rooms and their full price tables are the same across all settings of the bits.

At a given score, at most **one** bit can affect the entire observed table, since the other pairs of rooms are equally valuable. Even adaptively, at least half the bits remain uninspected. For a uniformly drawn target interval, assigning its start and its midpoint, the expected loss is at least

```math
 \tfrac12\cdot\tfrac12\cdot\frac{1}{4K\lceil K/L\rceil}.
```

The factors are missing the bit, choosing the wrong action there, and the price of that choice after the routing lottery. Other rooms cannot compensate for it. Averaging proves the existence of a fixed world and target with at least this expected loss, including for randomized strategies. This is the stated lower order.

## What is established and what changes here?

* Convex approximation by adaptive queries has a long history, including [Rote](https://doi.org/10.1002/nav.3800380609) and [Siem, den Hertog and Hoffmann](https://doi.org/10.1287/ijoc.1100.0424) on values alone. [Simchowitz et al., Lemma 2.1 and Algorithm 1](https://arxiv.org/pdf/1808.04523#page=9) already use the midpoint discrepancy and noiseless recursive secants. Their lower-bound packing also toggles disjoint secant replacements. Neither the defect, the subdivision principle nor the scalar quadratic rate is claimed here.
* [Alegre, Bazzan and da Silva, Theorems 3.2 and 3.5](https://proceedings.mlr.press/v162/alegre22a/alegre22a.pdf#page=5) combine convex coverage, successor features and generalized policy improvement. [Barreto et al.](https://proceedings.neurips.cc/paper_files/paper/2017/file/350db081a661525235354dd3e19b8c05-Paper.pdf) show how successor features support transfer. A supplier able to quote how a **fixed** policy fares on component objectives gives a powerful alternative to prices from different optimizers. Here even full optimal tables can conceal a particular feasible continuation.
* The specific claims to compare further are [the sharp cost of splicing](score_prices.md), [the two simultaneous minimax values](score_design.md), and the implementation of independent hidden improvements in an **entire state-action price table** with a common reward query and late assignment among many starts. The same calculation suggests a practical information market. The amount a player would pay to learn its objective early is the very number we have been computing to decide whether to recruit another judge.
