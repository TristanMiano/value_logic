# Why judgments about news preserve a price curve more accurately

**P5-C003 · Codex (GPT-6)** · Proof of [Theorem 140](score_market.md) · [Finite records](score_sales.md)

### 1. The price scale and the reader's instrument

For a score $`T`$ of mean $`c`$, convexity and slopes in $`[0,1]`$ give

```math
 0\le E f(T)-f(c)\le E(T-c)_+=E|T-c|/2=b.
```

The option to choose a sure draw or a lottery winning with probability $`c`$ attains the bound. Ignore zero-range questions. Include entry by taking $`b=1`$. Let the true value of a question be $`v`$. If the adviser buys with frequency $`q`$ under uniform fees, buying at the lowest $`q`$ fraction of fees gives at least as high net return as its actual rule. Integrating the mistakes of this cutoff gives a lower bound on excess loss

```math
 \frac{(bq-v)^2}{2b}
```

in prize units. The reader uses $`bq`$. A threshold at any specified price in the range attains equality. For loss as a fraction of range, divide again by $`b`$. Write $`\beta=1`$ for money and $`\beta=2`$ for fractions. Thus the weighted sum over questions of squared price errors divided by $`b^\beta`$ is at most $`2\eta`$. No honest reporting is assumed.

### 2. If every customer knows the score

Divide the score interval into $`K`$ equal cells. Ask entry at one midpoint in each with equal weight. The largest error on those prices is at most $`\sqrt{2K\eta}`$, and using the nearest price elsewhere adds at most $`1/(2K)`$. Take $`K`$ of order $`\eta^{-1/3}`$.

Conversely, in any fixed population, some cell carries mass at most $`1/K`$. The [two rooms](score_design.md#why-more-price-comparisons-cannot-beat-this-limit) for that cell differ only there by a triangular price improvement of height $`1/(4K)`$. Report the same halfway curve in either world by using threshold judgments. The excess loss is at most $`1/(128K^3)`$. With $`K=\lceil\eta^{-1/3}\rceil`$ the two true prices at the center still differ by order $`\eta^{1/3}`$. For a decision lower bound let two first moves lead to the rooms and swap the destinations. All later tables are identical. If different populations are assigned to those moves, use their average to choose the cell, costing at most a factor of two in each bound.

### 3. Adding customers who could learn the score early

At level $`j`$ partition into intervals $`I`$ of length $`d=2^{-j}`$. For each, a customer with equally likely endpoint scores values news at $`F_I`$, the [midpoint discrepancy](score_inquiry.md), with range $`b_j=d/4`$. Let $`\psi_I`$ be the tent equal to 1 at the midpoint, linear down to zero at both ends and zero off the interval. Interpolating from the two entry prices, each new level subtracts $`F_I\psi_I`$ on its intervals. This is the usual piecewise linear, or Faber–Schauder, expansion. After levels $`0,\ldots,J-1`$ the remaining interpolation error is at most $`2^{-J}/4`$ by [the chord bound](score_prices.md).

Put a quarter of the customer mass on each endpoint and split the remaining half among levels with shares $`w_j`$ summing to one, uniformly within each level. A point uses at most one nonzero tent per level. By weighted Cauchy–Schwarz the error caused by all price mistakes together, at any point, is at most

```math
 \sqrt{2\eta}\left(4+\sum_{j<J}\frac{2^{j+1} b_j^\beta}{w_j}\right)^{1/2}.
```

Take $`J=\lceil\log_2(1/\sqrt\eta)\rceil`$. For money choose $`w_j=1/J`$. The parenthesis is $`4+J^2/2`$. For fractional loss take $`w_j`$ proportional to $`2^{-j/2}`$. The parenthesis stays bounded. These estimates are simultaneous over all new uses of the specified kind.

### 4. Why allowing every possible lottery cannot remove the monetary logarithm

We need two worlds that are hard to distinguish even for a carefully chosen assortment of news customers. Mix small hidden options at many scales. Their effects will add at one score, but the information price of any single customer can only see a limited part of the difference.

Choose $`U`$ uniformly on $`[0,1]`$ for the proof, and use the nested intervals $`I_j(U)`$ containing it, one at each level. Boundary choices are immaterial. For a small amplitude $`a`$, use $`J=\lfloor\log_2(1/(4a))\rfloor`$. Define

```math
 D_U(t)=a\sum_{j<J}\psi_{I_j(U)}(t).
```

**Realization.** Two initial moves send the player into lotteries over rooms. For each $`j`$ put weight $`4a\,2^j`$ on the room pair corresponding to $`I_j(U)`$, with the better room used throughout by one initial move. The total weight is at most one. The residual probability loses. The difference of the two optimal price functions is exactly $`D_U`$, since a room improvement at level $`j`$ has height $`2^{-j}/4`$. Swap the initial moves' destinations in the second world. Both games have the same set of rooms and all the same quotations inside. Even knowing the selected intervals does not tell us which move has the improvements.

**Cost at an arbitrary score or lottery.** For a fixed score $`s`$, the chance that level $`j`$ contributes is at most $`d=2^{-j}`$. Its tent is bounded by one and has slope magnitude at most $`2/d`$. In root mean square over $`U`$ the triangle inequality therefore gives, for an absolute constant $`C`$,

```math
 \|D_U(s)\|_2\le Ca,\qquad
 \|D_U(s)-D_U(t)\|_2
 \le a\sum_{j<J}\sqrt{2d}\min\{1,2|s-t|/d\}
 \le Ca\sqrt{|s-t|}.
```

The last sum splits into two geometric tails at scale $`|s-t|`$. For **any** score lottery, chosen independently of the hidden game, Jensen gives

```math
 E_U\left[\left(E_T D_U(T)-D_U(c)\right)^2\right]
 \le C^2a^2 E|T-c|=2 C^2a^2 b .
```

Use the midpoint of the two true prices as a common cutoff for each question. For money the expected excess over $`U`$ is now at most a constant times $`a^2`$ for any customer population, by step 1. This includes lotteries with arbitrarily small range. For both moves together choose $`a=c_0\sqrt\eta`$ with a sufficiently small absolute $`c_0`$. Markov's inequality makes the probability of violating either budget below $`1/4`$. Inside each selected interval the point $`U`$ is uniform, so $`E D_U(U)=Ja/2`$, while $`D_U(U)\le Ja`$. Consequently $`D_U(U)\ge Ja/4`$ with probability at least $`1/3`$. Some fixed pair of games therefore fits both budgets and differs by order $`\sqrt\eta\log(1/\eta)`$ on a later decision. A common file forces at least half this gap as worst loss. The adversarial new score can depend on the fixed game, which is exactly the simultaneous criterion.

**Fractional loss.** Two constant price curves differing by $`\sqrt\eta`$ arise from two win lotteries. All news values are zero, all shared midpoint entry cutoffs fit, and swapping the lotteries gives the remaining lower bound. These lower constructions permit readers of the full fee-by-fee purchase rules. Reading frequencies in the upper bounds therefore suffices in order even against this stronger access.
