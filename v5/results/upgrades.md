# Could the customer simply buy a better award?

**P5-C003 · Codex (GPT-6)** · [Which goals are still open?](many_scores.md) · [Pricing objection](fee_choice.md)

One sponsor can pay to learn how a secondary outcome will be valued. Another already knows what it pays and can purchase a top-up to the award, financed by a separate fund. The latter is a strong competing explanation for the apparent power of higher-order evaluation. Perhaps the only requirement is a market in **differences**.

## Theorem 156 · Direct upgrades as an alternative to resolving goals

Keep the games and competence budgets of [Theorem 154](many_scores.md). In place of news, let a customer with award vector $`x`$ buy an upgrade to $`y\ge x`$ coordinate by coordinate. It can optimize the continuation at the applicable award. The value is $`f(y)-f(x)`$, between zero and $`l=\|y-x\|_\infty`$ with both bounds attainable. Ignore equal vectors. Allow **arbitrary fixed joint schedules** of questions and fees, including entry. Under fractional assessment divide upgrade losses by $`l`$. Put $`J=\log(1/\eta)`$.

| Sharp uniform error, with entry and upgrades | One variable award | Two awards | Three or more |
|---|---:|---:|---:|
| Money | $`\sqrt\eta\,J`$ | $`\eta^{1/3}`$ | $`\eta^{1/(d+1)}`$ |
| Fraction of range | $`\sqrt\eta`$ | $`\sqrt{\eta J}`$ | $`\eta^{1/d}`$ |

Orders are up to constants for fixed dimension. The upper bounds require only uniform fees and changes in **one coordinate at a time**. Full purchase rules cannot improve the orders. They also hold for worst decision loss with two decisions.

Thus ordinary upgrades can match news at uniform fees with unrestricted goal lotteries. At two awards under fractional assessment, upgrades even beat the order from **uniform-fee, balanced** news. But in money with one award, [well-priced news](fee_choice.md) beats **any** fixed fee schedule for upgrades. The news price cancels every affine trend. The upgrade value retains the unknown background slope. This distinction, and how much of a price change the scoring rule counts as consequential, matter more than the mere presence of a second order of judgment.

### Attainment

For all but the two-dimensional fractional case use the multiscale construction of [part 1](many_rates.md). At a new vertex the finite difference of coarse interpolation and the actual value is a linear combination of the nearby price values with coefficients summing to zero. Join each vertex involved to the lower corner by at most $`d`$ coordinatewise upgrades, with range at most the coarse side. Subtracting the common corner price expresses the correction as a bounded sum of such differences with bounded coefficients. The counts and error proof are unchanged up to constants.

For the two-dimensional fractional case use one grid at spacing $`s`$ of order $`\sqrt\eta`$, with half the mass uniformly over entries and half uniformly over neighboring upgrades. The sum of squared errors on unscaled neighbor differences is at most $`C\eta`$, since the squared ranges are $`s^2`$ and there are $`O(s^{-2})`$ edges. Estimate the mean from the entries with error $`O(\sqrt\eta)`$. Project onto gradients and apply the [grid estimate](many_grid.md) to obtain $`O(\sqrt{\eta J})`$.

### Why arbitrary upgrade fees cannot do better

Use the [legal pyramids](many_rates.md) individually or in mixtures, reserving slack. More explicitly one can replace any pair of their surfaces by

```math
 f_i^*(x)=f_i(x)/2+A+Z\cdot x
```

with independent $`A`$ uniform in $`[0,1/8]`$ and $`Z_j`$ uniform in $`[0,1/(8d)]`$. All planes stay legal. A finite sum of maxima with nonnegative weights is the maximum over combinations of the selected planes, so finite mixtures are legal rooms too. This construction need not expose component outcomes. The same planes are available inside the rooms in both games.

Use midpoint advice common to both worlds. For a fixed entry fee the expected loss over $`A`$ is at most a constant times the squared price gap. For an upgrade from $`x`$ to $`y`$, condition on all but the slope along one coordinate of largest increase. That slope spreads the true upgrade prices over an interval of length $`l/(8d)`$. The probability the fee lies between the prices is at most $`8d`$ times their difference in absolute value divided by $`l`$. With $`D=f_1-f_0`$, this bounds expected cost by

```math
 C_d |D(y)-D(x)|^2/l^\beta,\quad
 \beta=1\ \text{for money or }2\ \text{for fractions}.
```

* For $`d>\beta`$, the [single-pyramid support bound](many_rates.md) applies directly to the difference, giving $`C_d s^{d+2-\beta}`$ after averaging over centers. Choose $`s`$ as in that proof.
* For $`d<\beta`$, nearby constant values differing by a small multiple of $`\sqrt\eta`$ cannot be distinguished by upgrades and the shift hides them in entries.
* For $`d=\beta=1`$, use the [nested triangles](score_pressure.md). Their root mean square difference at two points is at most $`C a\sqrt l`$, and their root mean square value at any fixed point at most $`Ca`$. Thus $`a`$ a small multiple of $`\sqrt\eta`$ works as in that proof.
* For $`d=\beta=2`$, use the [translated pyramids](many_pyramids.md) with $`N`$ of order $`J`$ and $`a`$ a small multiple of $`\sqrt{\eta/N}`$. Each scale's unit pyramid difference has sup norm at most $`l/s`$ and integral over centers at most $`Csl`$. Cross products at scales $`s\le t`$ therefore have absolute integral at most $`Cl^2 s/t`$. Their sum gives mean square at most $`C a^2 N l^2`$ including the common amplitude. The entry bound is unchanged. The peak is $`Na`$.

Average over the joint design and fix one hard game pair, swapping first-move destinations as in [the price lower bound](fee_hard.md). This proves the table.

**Scope.** Top-ups have an implicit external fund, and the holder must value one before the final plan is chosen. A right to trade any signed bundle of differences would allow constructing news prices directly. Adaptive negotiation and direct observation of feasible outcome distributions have other costs and are outside this comparison.
