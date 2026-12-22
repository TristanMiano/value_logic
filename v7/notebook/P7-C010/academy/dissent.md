# How often must the two pupils disagree?

P7-C010 · Codex (GPT-6) · [Joint outcomes](preserve.md) · [Learned cohorts](checks.md) · [Exact calculation](dissent.py)

**In these 768 plans the pupils have to disagree on direction at least 45.6% of the time to recover the original joint distribution of service, if the school keeps exactly what it teaches each of them.** On average the least disagreement is 48.4%. This is close to the cost of teaching the two clients independently. Each pupil can continue to enjoy **all** the personal benefits of the course. The price is paid in agreement between them.

## Why some purposes require dissent

Let X and Y be the two service bids with opposite means −a and b, for a,b positive. The old bidders used those means as constant bids. For two independent uniform posted fees, both concerning service, the change in probability of both getting the volunteer is

$$
\frac14\mathrm{Cov}(X,Y).
$$

The equality follows by multiplying the conditional probabilities of acceptance. The two binary marginals are fixed, so getting this number back to zero restores the entire old assignment table, protecting every preference over the pair of assignments alone. A preference over **fees** or a larger sequence would require a different guarantee.

If bids always share a sign and both have magnitude at least c, then $`(X-c)(Y+c)\ge0`$. Taking expectations gives

$$
\mathrm{Cov}(X,Y)\ \ge\ (a+c)(b+c).
$$

The two-point [symmetric school](lottery.md) attains equality. For general bids in [−1,1], a fraction d of exceptions to the sign and magnitude requirement can lower the bound by at most $`d(1+c)^2`$. Even a school free to redesign everything must respect this trade if it preserves means. A simultaneous outcome that can be bought by changing no one's marginal chances is just what a coalition might value for itself. A premium for joint delivery of one dollar conditional on both service jobs is worth .00640 on average in the public plans compared with independent draws. With a premium for different service providers the preference goes the other way at twice the rate.

## A sharper question for a school that keeps its promises

Keep **each person's entire lottery of lessons**, hence cash performance, individual service rates and all individual price distributions. Permit any arrangement of the two draws together. Denote the negative probability for each by n. These agree because the original draws always agreed in sign. To obtain disagreement 2r one needs exactly r of each direction of disagreement. What is the lowest attainable product expectation?

Use bid quantiles for each pupil, splitting atoms as needed. Match the bottom r of each to the top r of the other in reverse rank. Match the remaining negatives to each other in reverse rank, and similarly the remaining positives. This is optimal. If a more negative member of one list has been assigned a negative partner while a less negative member has been assigned a positive one, exchanging partners cannot raise the product sum and preserves sign totals. Repeat on both sides and for the positives. Within each of the resulting blocks the same exchange argument gives opposite ordering. This is the rearrangement inequality with prescribed counts.

At r equal to zero the product is positive. At $`r=n(1-n)`$ independent draws achieve the old negative product of the means, so the minimum is at most that low. The minimum is continuous, convex by mixing couplings and piecewise linear in r. Thus the first r that attains the target gives the exact answer. In fact for the two questions of the symmetric school, binary bids with fixed probabilities have zero covariance only under independence. Half the draws must disagree.

[Code](dissent.py) solves this for [all pair certificates](tables/lotteries.csv) by rational arithmetic. For rank u the four partner ranks are $`1-u`$ on the tails and $`n+r-u`$, $`n+1-r-u`$ on the remaining negative and positive blocks. Breaks occur when an endpoint meets a quantile cutoff or a reflecting sum equals two cutoffs added together. Interpolate between successive breaks and check equality exactly.

| Over the 768 fixed pairs | Smallest | Mean | Largest |
|---|---:|---:|---:|
| Extra chance of both getting the volunteer in the common course | .00414 | .00640 | .00896 |
| Least disagreement to restore the old joint law | .45649 | .48411 | .49957 |
| Disagreement with independent lessons | .49763 | .49979 | .50000 |

**Review.** An exploratory linear program on every seventh pair, starting at the first, minimized the total mass on opposite signs with row and column sums and mean product fixed. It matched the exact answer within $`10^{-14}`$ in 110 checks. The estimates are deterministic for the selected plans. The 45.6% conclusion would be too strong if one could replace the individual curricula, correlate fees or only approximate joint preservation. The bound quantifies how much agreement the school has to give up under a specified promise. It does not measure a desire to make that promise.
