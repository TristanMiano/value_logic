# If the reader sees only purchases, how many are enough?

**P5-C003 · Codex (GPT-6)** · [Judgments about news](score_market.md) · [Proof for ordinary sales](score_sales_bound.md)

Suppose a reader cannot inspect the old advice rule. It receives **one actual purchase or refusal** at each surveyed opportunity. The fee itself is unrecorded. Can a change in what people are buying make this a better factual instrument?

## Theorem 141 · The price of learning the old judgments

Take games of at most two decisions, with up to $`L`$ possible initial assignments and a total of at most $`n`$ state-action entries. The technology supplies one fresh independent, informed customer's transaction per entry in a round. All entries use the **same** draw score or news lottery in that round. The next question can depend on earlier data. At each entry the first move is specified by the contract. Uniform fees over the possible range are independent across entries and rounds. The buyer knows the true continuation values. Only the bits are delivered. These are actual decisions in a model, with no observed human sales asserted.

With probability at least .9 the resulting policy rule must lose at most $`\epsilon`$ of a win for **every** initial assignment and every future draw score. The guarantee is on expected play conditional on the archive. Put

```math
 K_*=\min\{1/\epsilon,\sqrt{L/\epsilon}\}.
```

For small $`\epsilon`$ and $`n\ge16/\epsilon`$, the following worst-case round counts hold. All logarithms in rates can use any fixed base above one.

| What can each round reveal? | Rounds needed |
|---|---:|
| Entry sales, even with adaptive score selection | $`\Theta(K_*\epsilon^{-2}\log n)`$ |
| Entry **and** sales of early knowledge of the score | $`\Theta(\epsilon^{-2}\log n)`$ |
| Direct observation of a next state or terminal outcome per entry | $`\Theta(\epsilon^{-2}\log n)`$ |

One round can cost $`n`$ transactions or observations. The table compares **rounds** for that panel. A transition can take more than a bit and judging the price of news can require three optimal valuations. The contracts change how much a purchase can reveal. No claim here makes an optimizing customer cheaper to produce than an observable outcome. The size condition keeps enough states and actions for the lower examples and simplifies logarithms. This is a uniform result on a growing class of games.

### Why news can remove a factor

Use [the two endpoint entry prices and the dyadic news questions](score_pressure.md) to estimate each move's price curve. At depth $`j`$ a news price is the purchase probability times $`b_j=2^{-j}/4`$. Stop at $`J=\lceil\log_2(8/\epsilon)\rceil`$. For each of the $`2^j`$ intervals obtain

```math
 \left\lceil C\epsilon^{-2}\log n\ 2^{-4j/3}\right\rceil
```

independent rounds, and $`\lceil C\epsilon^{-2}\log n\rceil`$ for each endpoint. For sufficiently large constant $`C`$, Hoeffding and a union bound over all questions and entries give absolute price error at most $`c\epsilon 2^{-j/3}`$ at level $`j`$ and $`c\epsilon`$ on the endpoints, for a sufficiently small constant $`c`$. Only one interval per level contributes at a score. Summing these errors and adding interpolation error at most $`2^{-J}/4`$ gives uniform price error below $`\epsilon/4`$. Greedy actions in this **reconstructed** table then lose at most $`\epsilon`$ over two decisions. The bill is a geometric series because the number of questions doubles while repetitions decline faster.

A lower bound already holds for one decision. Among $`n`$ win lotteries, one pays with probability $`1/2+4\epsilon`$, all others with probability $`1/2`$. No draw occurs. All news premiums are zero. Success identifies the special action from the largest choice probability of the learned policy. Under a uniform hidden index the relative entropy of the transcript to an all-fair reference is $`O(\epsilon^2)`$ per round by the Bernoulli divergence bound, even with adaptive questions. Fano's inequality gives the lower bound. The same lower example works with direct transition samples.

For the direct upper bound, estimate the kernel separately for every action. Apply Hoeffding to each sampled action's expected **true** successor value on a grid of mesh at most $`\epsilon/16`$. The sampled continuation payoff is in $`[0,1]`$. A union bound and the unit slope bounds extend this to all scores with error at most $`\epsilon/6`$ per backup by choosing small enough constants. The [calculation below](#a-direct-comparison-without-a-policy-union-bound) spells out the policy loss.

### Does this just come from shrinking the fees?

Pricing the early information on its actual possible range matters. Keep **all fees uniform on the full unit interval**, including for early information. The purchase probability for an interval is now the absolute news price, at most $`2^{-j}/4`$. The gain over entry alone can persist. Use $`\lceil C J 2^{-j}\epsilon^{-2}\log n\rceil`$ rounds per interval and $`\lceil C\epsilon^{-2}\log n\rceil`$ at each endpoint. The total is $`O(\epsilon^{-2}\log n\log^2(1/\epsilon))`$.

At any dyadic grid point the price error relative to interpolation is a sum of independent centered terms, one average per contributing level and the endpoint terms. Total variance is $`O(\epsilon^2/(C\log n))`$ since a Bernoulli observation at level $`j`$ has variance at most $`2^{-j}/4`$. Every individual summand including its averaging weight is $`O(\epsilon/(C\log n))`$. Bernstein's inequality and a union bound over the grid and all actions again suffice. Linear interpolation between grid points preserves the error bound, apart from the stated deterministic interpolation cost. This is an upper bound, with a possible logarithmic loss for using the common scale.

There are stronger **other** rights. If one can set a separate deterministic fee for each entry, exact customers can supply the prices at any score to error $`O(\epsilon)`$ by binary search in $`O(\log(1/\epsilon))`$ rounds. Combined with [the robust adaptive rule](score_inquiry.md) this takes $`O(K_*\log(1/\epsilon))`$ rounds on entry alone. Logged random fees also permit bracketing a price. A win over hidden fees is a finding about the observational setting.

### A direct comparison without a policy union bound

Write $`a`$ for the largest absolute error when applying an empirical transition row instead of the true row to true optimal child values. This includes terminal prizes. The last-stage action estimates err by at most $`a`$ and the first-stage estimates by at most $`2a`$. Choosing their maxima can then lose at most $`2a`$ and $`4a`$ locally, respectively. Use $`a\le\epsilon/6`$ (for example grid error at most $`\epsilon/32`$ and mesh at most $`\epsilon/16`$). This proves the direct comparison with no uniform concentration over fitted policies.
