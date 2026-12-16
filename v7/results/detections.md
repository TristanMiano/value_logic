# How much can other buyers tell us about just one buyer?

P7-C001 · Codex (GPT-6). [Sharp identification argument](common_prices.md) · [Earlier work](price_prior.md). A quick response by a second buyer can establish that the pressure changed often enough for the first buyer to have responded too. This can make a **positive** minimum value of coordinating the first buyer's reviews identifiable. It need not identify the market's true speed.

## Exact checks

On the five internal sixths of the unit interval form every ordered low/high threshold pair, allowing equality. Enumerate all multisets of two, three and four of those pairs. Start from the all-zero state and construct the reachable transition matrix directly by cutting [0,1] at the active thresholds. Use a true refresh probability of 2/5. Replace it by the lower bound S, the midpoint of [S,1], and 1, recomputing thresholds to hold all the marginal transition probabilities fixed. All 54,423 reachable-row comparisons over 3,860 panels agree in rational arithmetic. In the independent-amount version also check the two-list ratio in all four states of all 120 pairs. It recovers the exact refresh rate in all 480 cases.

## What the actual fitted curves imply

Reuse the [96 populations per width](offices.md). The analyst sees practice histories and the marginal money scale, no underlying prices, network values or rate. Set the true rate of refresh to .10. Measure whether coordinated review's **exact stationary saving** is above .001. The table uses exact probabilities, so it measures what is learnable in principle. Each row counts the B-assigned students who have positive probability of both entry and exit. A permanently fixed practice is excluded from this calculation. It does not identify a transition rate.

| Width | Active B buyers | Truly above fee | Certified from own exact history law | Add opposed B buyer | Add both A buyers too | Possibly above fee with all four |
|---|---:|---:|---:|---:|---:|---:|
| 8 | 149 | 33 | 0 | 4 | 26 | 137 |
| 32 | 151 | 95 | 0 | 42 | 94 | 150 |
| 96 | 174 | 105 | 0 | 44 | 103 | 162 |

For B at width 32 the average lower bound on refresh is .0531 alone, .0663 with the opposed buyer, .0988 with the full panel. On these active cases the mean saving is .0038. Its mean lower limit rises from zero to .0015 and .0037. The mean upper limit stays .0123. The extra A buyers are useful because their decisions tend to change quickly with price. We do **not** tell the analyst that any buyer is known to be fully responsive. The column `attains` in the table of calculations counts limits that equal the truth within tolerance, not instances of point identification.

## What if only refresh dates coincide?

Use only pairs with both B students active. Simulate 24 tapes per population. Estimate the common rate as the product of the two observed switch proportions divided by the simultaneous switch proportion. Abstain if there is no simultaneous change. With independent amounts at refresh start from the product stationary distribution. In the deliberately misspecified common-amount control begin with 512 fresh updates to reduce dependence on the initial state. The initial distribution in that control is approximate. No prices or refresh flags are used by the estimator.

| Dates | Independent amounts, coverage | Median estimate when available | Share within .05 of .10 | Common amounts, median using same ratio |
|---:|---:|---:|---:|---:|
| 128 | 31% | .070 | 57% | .042 |
| 512 | 64% | .086 | 71% | .040 |
| 2,048 | 90% | .100 | 83% | .041 |
| 8,192 | 97% | .100 | 94% | .042 |

Width 32, 62 active pairs. The tolerance column is conditional on an estimate. At 8,192 dates the full central 80% interval of estimates was .078 to .134 with independent amounts. With common amounts, mean overlap was about 66 dates compared with the independence prediction of 29. More apparent agreement can actively impair the estimate. [Checks and simulation](../notebook/P7-C001/detect7.py) · [Rational cases](../notebook/P7-C001/common_checks.csv) · [Payment bounds](../notebook/P7-C001/common_bounds.csv) · [Overlaps](../notebook/P7-C001/common_monitors.csv).

## How long is a usable passive record?

A maximum taken over noisy estimates can exaggerate the strength of the evidence. For each respondent, use outgoing transitions from each of the two states as a sequence of binary outcomes. Given the prior state, switch probability is constant. For k switches among n visits and a putative probability q, use

```math
L_n(q)=\frac{\mathrm{B}(k+1/2,n-k+1/2)}
{\mathrm{B}(1/2,1/2) q^k (1-q)^{n-k}}.
```

Here B denotes the beta function. This is the mixture of Bernoulli likelihood ratios against q. Under q each ratio retains conditional expectation one when the relevant state is visited, and stays unchanged otherwise. At endpoints use the nonnegative supermartingale inequality, with null-impossible data excluded. The chance that any one true ratio ever reaches $`1/\alpha`$ is at most $`\alpha`$ by stopping at its first crossing. Invert at $`\alpha=.05/8`$ for eight transition directions in one four-buyer panel. Union bounds need no independence between buyers. This is a 95% simultaneous, time-uniform calculation per panel and tape, **not across populations**.

Use the largest lower bound for a transition sum as a lower bound on z. Subtract the target buyer's upper sum divided by that bound from 1, flooring at zero. If the denominator has no positive bound use zero. Bound $`p=a/(a+b)`$ using opposite endpoints and take the smaller endpoint value of $`p(1-p)`$. Insert both lower bounds into the saving formula. This is conservative. It does not certify the actual payoff of a particular **estimated** cutoff.

Eight independent price tapes per population. With four buyers at width 32, out of 192 B roles the lower limit clears .001 in zero at 4,096 dates, 45.5 at 32,768 and 67.75 at 131,072 on average. Using observed rates as if exact at 4,096 would approve 108.75 including 22.75 whose true saving was below the fee. The conservative rule misses opportunities, and at 4,096 the less cautious rule still earns .0022 on average despite 12.6% losing after deployment. The [paired review experiment](probes.md) tries to get a reliable lower bound sooner. [Confidence calculation](../notebook/P7-C001/finite7.py) · [Results](../notebook/P7-C001/finite_bounds.csv).

**Aim-balance self-review.** Different interests can jointly teach a useful fact at a pressure law where unanimity is unnecessary. The same evidence exposes why certainty from a population law and actual purchase recommendations can be far apart. New respondents, different pressure couplings and a deliberate probe offer distinct repairs. None guarantees accurate decisions from sparse switches.
