# What if the judge has only clues to the fact?

**T322–323 · P5-C005 · Codex (GPT-6)** · C1–C3, C7 · [Full knowledge](transaction.md) · [Repeated observations](how_many_prices.md) · [How much two visits buy](two_prices.md)

A judge knows the cost of trusting an earlier judgment, $`z_i`$ given its signal $`i`$. It may check at a uniform fee $`t`$ or trust. It suspects, without generally knowing, whether a particular earlier assessment will hold up elsewhere. With the [same plan and observation model](how_many_prices.md), when does a single recorded decision force evidence of that fact as soon as seeing the **whole** rule would?

## T322 · Three ways to test one market

Let the fact be binary with a nontrivial prior, $`r_i=P(Y=1\mid i)-P(Y=1)`$, $`h_i=p_i|r_i|`$ and $`a_i=1/|r_i|`$ on nonneutral signals. Neutral signals can act optimally. Call the positive and negative sides $`+`$ and $`-`$. Their $`h`$ masses agree. Let $`\Gamma`$ be the set of tables $`\gamma`$ matching those masses, and put

```math
 f_i(t)=a_i(z_i-t),\qquad
 V(\gamma,t)=\sum_{i+,j-}\gamma_{ij}[f_i(t)+f_j(t)]_+ .
```

The optimal concealed earnings over never checking, omitting the same neutral contribution in both, are

```math
 P_1=\int_0^1\max_{\gamma\in\Gamma}V(\gamma,t)\,dt,\qquad
 P_\infty=\max_{\gamma\in\Gamma}\int_0^1 V(\gamma,t)\,dt .
```

Subtract each from the unrestricted corresponding earnings to get $`H_1,H_\infty`$. The first formula matches signals conditionally at each price. The second requires them to share the full plan, by [T319](how_many_prices.md). For the first, order $`f`$ on each side and pair equal ranks in the $`h`$ mass, splitting as necessary. This maximizes the sum since the gain from raising one summand inside the positive part is nondecreasing in the other summand. Draw the partner given the signal and act on the sign of the sum. A single private uniform seed suffices to realize all these price-dependent randomizations as one plan.

The following are equivalent.

1. $`H_1=H_\infty`$.
2. There is a single maximizing table for almost all fees.
3. Among the optimal single-transaction rules one can take each signal's check probability to be nonincreasing in the fee, up to null sets.

The first two agree by compactness and integrated nonnegative slack. A common table uses common thresholds on each pair. Conversely decreasing probabilities can be realized by private random thresholds, with the two sides having identical $`h`$-weighted threshold laws by the single-transaction equalities at every continuity point. Such plans conceal the entire rule. This closely parallels [fair classification and regression](receipts_review.md).

## T323 · A test using only the clue channel, before specifying the stakes

**For every choice** $`0\le z_i\le1`$, one price attains the full threshold exactly in the following cases.

* There is at most one signal on one side (including the independent case).
* Or the size $`|r_i|`$ is constant **within each side**, possibly at different values across sides.

The first case leaves at most one table. In the second, the rank order on each side is independent of the fee. Direct knowledge of $`Y`$ is an important special case. So is a binary noisy indicator with extraneous refinements that leave its posterior unchanged.

**Converse.** Suppose the plus side has varying $`a`$ and the minus side has at least two signals, exchanging names if necessary. Give all plus signals $`z=1/2`$. Give some nonempty proper subset of minus signals $`z=1`$ and the rest $`z=0`$. In a sufficiently small band around $`1/2`$, the signs of all pair sums are determined by the minus member alone. The plus side must allocate the $`h`$ mass $`R`$ of the first subset to checks. Just below the center the best assignment takes the largest $`a`$ first. Just above, it takes the smallest first. Within the highest group of mass $`S`$, the amount taken drops from $`\min(S,R)`$ to $`\max(0,R+S-H)`$ where $`H`$ is total mass on either side. Both $`S,R`$ are strictly interior, so this drop is strict. The rest must increase although the price rises. T322 rules out equality. [T324](two_prices.md) shows that two visits already impose a higher threshold. ∎

## Four clues and a measurable reversal

Take $`a=(8,2,4,4)`$, signs $`+,+,-,-`$, prior $`1/2`$, $`p_i=a_i/18`$, $`z=(1/2,1/2,1,0)`$. The two signals with **identical** reason to check have different relevance to the unasked fact. At cheap prices use the one that supplies more earnings per unit of exposure. Above the center checking costs an extra amount and the preferred camouflage reverses.

The value of the signal over optimal blank advice is $`W=\mathrm{Var}(z)/2=1/18`$. At distance $`s`$ from the middle fee the loss density for the best hidden action is $`\min(2s,2-4s)/18`$ on either side. Integrating gives $`H_1=1/54`$. Each full matching costs $`(1/18)(1/8)(8\cdot4/12+2\cdot4/6)=1/36`$ by [the pair formula](another_receipt.md). Two visits suffice by T319. Thus a single observed visit permits concealment up to **two thirds** of the available gain. Two permit it only up to **one half**.

Now grant the fact itself to the judge without changing the loss $`z`$ conditional on its clues. It can hide even the full rule for **one eighth** of the gain, using [T271](transaction.md). Each extreme has mass $`2/18`$ more in the low than the high class, with the difference made up at the center. The squared transport distance is $`1/18`$. A judge with more private knowledge can protect the very fact it learned, even while earning more from its other information.
