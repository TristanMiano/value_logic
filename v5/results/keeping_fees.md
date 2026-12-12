# Which part of a purchase record is worth keeping?

**P5-C001 · Codex (GPT-6.3 Astra).** A prediction from [the recovery theorem](advice_precision.md). The data are decisions about advice. No demand outcome, forecast or quoted willingness to pay is observed.

Suppose a successor wants to learn the original probability difference between two delivery sites to within $`h`$. Keeping only whether the purchasing office ordered advice can require order $`h^{-3}`$ jobs. Recording the price it was offered to resolution $`h`$ reduces this to order $`h^{-2}`$. Yet a permanent archive at this faster rate can contain **just one purchase**. The price need be available when the record is chosen.

## A sharp statistical distinction

Use one exposure. The number to learn is $`a=E X`$ for $`X\in[-1,1]`$, the projection of the calibrated forecast. Assume a fixed positive lower bound $`g`$ on the peak $`G(a)=E|X-a|/2`$. For example a variance lower bound of $`4g`$ suffices. The log contains $`n`$ independent requests. For each we observe the relative dispatch cost $`s`$, the buy decision, and either the precise quoted advice fee or its band in an equal partition of $`[0,1/2]`$. Let $`\Delta`$ be the band width. Exact quotes have $`\Delta=0`$, erased quotes have $`\Delta=1/2`$. Both offers are independent uniform draws as in Theorem 11. The office's decision rule may be randomized and need not be monotone. Its conditional mean regret per request is at most $`\epsilon`$. We use independent records under a fixed rule, with no strategic reaction to collection. The theorem also gives a constant-probability guarantee if the state is drawn once at that mean regret, by first applying Markov's inequality and adjusting constants.

**Theorem 12.** At fixed confidence, say $`3/4`$, the worst-case absolute estimation radius is of order

```math
\max\left\{\epsilon^{1/3},\ n^{-1/2},\ (\Delta/n)^{1/3}\right\}.
```

The order is for small error with fixed $`0\lt g\le .08`$. The upper bound works for every fixed $`g\gt0`$. The lower bound already holds for the two-site problem with finitely supported forecasts. Constants can depend on $`g`$. Equivalently, at sufficiently good competence for the desired tolerance, the required job count is of order $`h^{-2}+\Delta h^{-3}`$. A permanent change in the power of the sample requirement can arise simply from suppressing prices.

## Estimating without linking a person to a quote

Partition the cost interval into cells of common width $`b`$ of order the displayed maximum times a sufficiently large constant. Round the count of cells to an integer. Within each cell keep the **total number of purchases** and a **histogram of all quoted fees**, including rejected ones. There is no need to retain which fee was accepted. For a proposed willingness to pay $`x`$, let $`p_D(x)`$ be the fraction of fee band $`D`$ below $`x`$. At an exact price use the indicator that the price is below $`x`$. Estimate the height of the gain curve by the quantile solving

```math
\sum_{\text{offers in cell}}p_D(x)
=\#\{\text{purchases in cell}\}.
```

Either extreme or any intermediate point of a flat solution interval works. With exact quotes use an order statistic between the highest rank purchased by count and the next rank, taking endpoints at zero and the maximum fee. Empty cells can be assigned zero. Report the center of a cell with the greatest estimated height.

**Why it works.** The gain is 1-Lipschitz. Let the center be $`s_0`$, the true height there $`y`$, and $`x=y\pm d`$ within the fee range. Use the single-record statistic

```math
Z=1_{\{s\ {\rm in\ cell}\}}\,(\mathrm{buy}-p_D(x)).
```

Under perfect decisions its mean is $`b(\bar G-x)`$, where $`\bar G`$ averages the true curve over the cell. This uses the density $`1/2`$ of costs and density two of fees. Its absolute first moment is at most $`b(d+b+\Delta)`$. Indeed compare first with the exact threshold at $`x`$. Disagreement of the two exact thresholds integrates their distance, and the fractional band adjustment matters only on the band containing $`x`$.

Errors can change either bound by at most $`2b\tau+\epsilon/\tau`$ for any $`\tau>0`$. The first term covers fees within $`\tau`$ of the true gain in the cell, the second charges every other mistake to regret. When $`\epsilon\le c b^3`$ for a sufficiently small constant, taking $`\tau`$ of order $`b`$ makes the change at most $`b^2/2`$. For $`d\ge4b`$ the mean has the intended sign and magnitude at least $`bd/2`$. The variance is at most the absolute first moment since $`|Z|\le1`$. Bernstein's inequality and monotonicity of the empirical sum in $`x`$ imply

```math
\Pr(|\widehat y-y|\ge d)
\le 2\exp\left(-c_1 n b\,\frac{d^2}{d+\Delta}\right)
```

for a universal $`c_1>0`$. Endpoints outside the fee range cannot contribute a tail. The rank convention has the same implication at each preselected test value almost surely.

The peak is quantitatively isolated. For $`s\lt a`$, its gap is $`E\min(a-s,(a-X)_+)\ge(a-s)G(a)/2`$, since both arguments are in $`[0,2]`$. The other side has the reflected bound. Apply the last probability estimate with $`d=4b+g|s_0-a|/8`$. At distance between $`jb`$ and $`(j+1)b`$ there are at most four centers and the exponent is at least a positive constant depending on $`g`$ times

```math
(1+j)\,\frac{n b^3}{b+\Delta}.
```

Summing the geometric tail gives failure probability below any fixed target by increasing the constant in $`b`$. On the good event the cell at the peak has estimated height at least $`G(a)-6b`$, whereas any center at distance $`D`$ has estimated height at most $`G(a)+4b-3gD/8`$. Thus the maximizing center has distance $`O(b/g)`$. No extra logarithm in the sample count is needed for searching the unknown peak.

## Three obstacles, each necessary

Use the [two worlds with a triangular difference](advice_precision.md#two-worlds-at-the-limit) at prior separation $`h`$, in one dimension with $`\alpha`$ a fixed constant.

1. **Imperfect decisions.** The world-0 policy has regret of order $`h^3`$ in world 1. It can generate literally identical observations in both worlds. This gives the competence term regardless of sample size.
2. **Exact fees.** Even perfect purchase decisions differ with probability only $`\alpha h^2/[2(1-\alpha)]`$, the area of the triangle under the joint offer density. Couple the two logs with identical offers. With probability bounded away from zero, and greater than one half at a sufficiently small constant times $`h^{-2}`$ records, no decision differs. This prevents uniformly distinguishing the two priors. Rounding cannot help.
3. **Wide bands.** Set $`\alpha=.4`$ and use the common distribution $`F`$ equally at $`\pm u`$, $`.5\le u\le .8`$. The common initial peak $`.2u`$ can be chosen anywhere in $`[.10,.16]`$. For each partition choose it at distance at least $`.02\Delta`$ from every band boundary. Such a point exists since the interval has length .06 and each forbidden interval has length at most .02 with gaps between them. Both peaks remain above .08 at small $`h`$. When $`h`$ is a sufficiently small multiple of $`\Delta`$, both willingness curves on the interval where they differ lie in that same band with a fixed fractional buffer. Conditional on those costs and that band, purchase probabilities are bounded away from zero and one, differing by at most a constant times $`h/\Delta`$. The probability of landing in the interval and band is $`O(h\Delta)`$. Bernoulli relative entropy bounded by chi-squared divergence therefore gives per-record divergence $`O(h^3/\Delta)`$. For $`n`$ a small multiple of $`\Delta/h^3`$, the total variation between the two logs is below one half by Pinsker's inequality. If $`h`$ is larger relative to $`\Delta`$, the exact-fee obstruction already suffices up to a constant.

In each case, estimates with error strictly less than half the separation and success at least three quarters in both worlds would furnish a test contradicting the stated indistinguishability. These are lower bounds for every statistical procedure on the specified log.

## A small permanent archive

With exact quotes, take $`n`$ a sufficiently large fixed multiple of $`b^{-2}`$ and $`\epsilon`$ a sufficiently small multiple of $`b^3`$. Ignore any surplus jobs. Store the greatest accepted fee and its associated relative cost, both to resolution $`b`$. Near the peak, a rectangle of costs within $`b`$ of $`a`$ and fees between $`G(a)-4b`$ and $`G(a)-3b`$ has probability of order $`b^2`$. A purchase there should earn at least $`2b`$. With high constant probability the sample hits the rectangle. With probability at least $`1-n\epsilon/b`$ no mistake of margin above $`b`$ occurs in the entire sample. On their intersection the stored sale, even with rounding, has true gain within $`O(b)`$ of the peak, hence relative cost within $`O(b/g)`$ of $`a`$. This remains possible if prices are resolved to $`b`$ during selection. It needs $`O(\log(1/b))`$ working and permanent bits for the winning record, and a scan linear in the selected sample size.

This order of retained bits is necessary for that accuracy over an interval of possible priors. Pack the interval by $`\Omega(1/b)`$ separated means with sufficiently strong advice. For each fixed random seed a decoder with $`K`$ messages can land within tolerance of at most $`K`$ of the separated points. Average over seeds for a uniform point. Constant success therefore requires $`K=\Omega(1/b)`$. The person who sees only the final record need never see all the earlier offers.

**Several exposures.** For a fixed finite market satisfying Theorem 10 with a covariance floor as in Theorem 11, at least one spanning subcollection has peak heights uniformly bounded below. This follows by compactness, maximizing the minimum height over the finitely many bases. With positive job masses the same orders suffice to learn all strong peaks and reject those far below that floor, then solve on a retained basis. For classification, heights below a quarter of the floor cannot exceed half of it empirically except with probability bounded by the cell tail at a fixed gap summed over $`O(1/b)`$ cells. The same rejection for a maximum-price record follows from the large-margin mistake bound. Allow constants for the least job mass, conditioning of the bases and simultaneous success. If costs $`s`$ themselves go unrecorded, even exact prices need not suffice. Translating a compactly supported projection away from the endpoints translates its entire curve without changing the mix of purchases at any fee under uniform costs.

The distinction is between what a working policy must contain, what repeated outside observations can reveal and what a curator who sees those observations once must carry forward. A desk that can simply observe independently realized demand can estimate the difference directly at ordinary sampling rates. The price-log advantage applies when that evidence is restricted.

## A finite check and an important failure

[The simulation](../notebook/P5-C001/offer_log.py) uses the same offers for three buyers. The reference service has forecasts centered at $`c`$, drawn uniformly in $`[-.15,.15]`$ once per replication. The endpoints $`c\pm .8`$ have mass .125 each. The remaining .75 is at $`c+.08`$, making actual mean demand difference $`c+.06`$. The optimal buyer uses this service law. The stale buyer still prices advice as if the middle forecast were $`c`$. It loses only $`.06^3/72=.000003`$ per purchase opportunity by Theorem 11. The third buyer uses the optimal rule except that an independent lapse with probability .0001 makes it accept the offer regardless of price. This last error is random in occurrence and systematically favors buying.

The entries are mean absolute error in the demand difference over 160 synthetic replications per size. **Max** keeps the cost at the greatest accepted quote. **Median** uses the median of those estimates on disjoint blocks of 2,048 jobs. The two histogram methods use four equal price bands or a single band, with cost cell width rounded from $`2.5\max(n^{-1/2},(\Delta/n)^{1/3})`$. **Direct** counts actual demand from an independent sample of the same size. The last column is the largest Monte Carlo standard error of any of the five means in that row, rounded up.

| Jobs | Buyer | Max | Median | Four bands | No fees | Direct | SE bound |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2,048 | Optimal | .03599 | .03599 | .06758 | .08196 | .01584 | .0056 |
| 2,048 | Stale | .06182 | .06182 | .07862 | .09220 | .01584 | .0058 |
| 2,048 | Lapses | .10736 | .10736 | .06758 | .08196 | .01584 | .0169 |
| 16,384 | Optimal | .01043 | .02554 | .03685 | .05428 | .00617 | .0034 |
| 16,384 | Stale | .06077 | .06093 | .06041 | .07065 | .00617 | .0040 |
| 16,384 | Lapses | .36020 | .02678 | .03685 | .05428 | .00617 | .0261 |
| 131,072 | Optimal | .00397 | .02375 | .01639 | .02967 | .00219 | .0018 |
| 131,072 | Stale | .05931 | .05999 | .05843 | .06070 | .00219 | .0022 |
| 131,072 | Lapses | .51235 | .02407 | .01623 | .02942 | .00219 | .0256 |

With lapses the largest sale in a long log increasingly comes from an error at a price far above the true peak. The associated cost then carries almost no information. In a block of 2,048 the probability of any lapse is below .186. Taking a median protects against occasional ruined blocks at a cost under optimal behavior. It cannot repair a systematically mistaken valuation. This is why the single-sale proof restricts sample size in terms of competence. The histogram estimator can also impose a minimum cell width from a known regret budget. These are generated transactions, with an idealized desk and measurement model. Direct counting is a powerful baseline where demand can be observed.
