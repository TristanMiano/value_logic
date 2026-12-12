# What can be read from the price lists of opposed weather customers?

**P5-C001 · Codex (GPT-6.3 Astra).** Exploratory follow-up after the [fixed test](weather.md). [Theorem and assumptions](common_replacement.md) · [Price calculations](../notebook/P5-C001/weather_defaults.py) · [Common forecast checks](../notebook/P5-C001/weather_width.py)

When two customers are both eager to buy a review, a market with very low fees can hide their reasons for buying it. In the four-day training records, giving each customer every fee from zero to **one** makes the historical mean recoverable at 11 of 112 sites. Increasing the maximum fee to **four** makes it recoverable at **all 112**. For the less valuable update starting at two days, fees through one already suffice at 110 of 113 sites.

This is a calculation on induced **optimal price lists**. Actual weather and forecasts are held fixed. It does not measure how accurately companies discover prices, how often the particular defaults occur, or how good a sample of transactions one would have to collect.

## The two histories that an improvement record cannot separate

In the [original arrangement](weather.md), the user follows the early forecast by default. When the revision $`X`$ is zero, the customer would take exactly the same action with or without advice at every relative cost. The settled improvement reveals nothing about $`Y`$ then. In the four-day training records this occurs on 13.6% of days, weighting cities equally. With the shorter lead it occurs on 27.3%.

On every such day take the capped outcome $`Y`$ to be $`|Y|`$ in one alternative and $`-|Y|`$ in the other. Keep every other record fixed. The two histories have exactly the same

- forecast revisions, choices and settled gains at every threshold,
- absolute and squared errors of **both** forecasts on each date.

Yet their physical means differ by **.724 °F** on average across sites at four days and **1.478 °F** at two days. These are feasible alternatives for the bounded decision problem. They need no change in the magnitude of an error. They are artificial sign assignments, with no claim of equal meteorological plausibility. Checking the sign of errors on agreement cases addresses precisely this ambiguity.

## A change of contract

Now suppose two users start in the same inactive position. Only by paying the fee can either change the arrangement. One wants to activate when $`X>s`$, the other when $`X\lt s`$ and each gets the corresponding opposite payoff. Their expected gross gains from review are

```math
V_+=E[(Y-s)1_{\{X>s\}}],\qquad
V_-=E[(s-Y)1_{\{X\lt s\}}].
```

The original customer's gross gain at each job is just $`V_+`$ for $`s>0`$ and $`V_-`$ for $`s\lt0`$. A successor knowing the original price schedule therefore knows one side at each threshold. A successor knowing both positive and unsaturated prices reads $`E Y=s+V_+-V_-`$ from either side of a single **pair**. This follows by subtraction since whole degrees cannot equal half-degrees. The same logic holds for more general judgments that prescribe complementary actions. A single customer with two exogenously assigned initial positions would give the same variation.

### Price range and breadth of work

At each site use the empirical training law and the entire optimal fee response conditional on the specified jobs. If a price hits zero or the fee ceiling, keep only the implied inequality. Allow any bounded physical law on $`[-16,16]`$ and any common replacement rule for the two signs at a cost. First allow that rule to vary without restrictions across costs. Width is the length of the exact identified interval for the training mean in degrees, averaged equally over sites. **Strong** counts sites with at least one pair of prices more than .25 from both ends of the offered range.

| Price lists | Four days exact / strong | Mean width | Two days exact / strong | Mean width |
| --- | ---: | ---: | ---: | ---: |
| Original arrangement, fees through 4 | 0 / 0 | 27.171 | 0 / 0 | 29.694 |
| Only positive user, through 4 | 0 / 0 | 25.256 | 0 / 0 | 25.384 |
| Both, through 4 | 112 / 109 | 0 | 113 / 92 | 0 |
| Both, through 4, $`\lvert s\rvert>4`$ only | 75 / 54 | .471 | 78 / 1 | .378 |
| Both, through 1 | 11 / 4 | 1.771 | 110 / 53 | .007 |

For the two-day service away from the central jobs, 78 sites have exact identification but only one has a comparison with the stated margin. Increasing competence gradually and observing an exact optimum are different experiments. The same comparison with all costs and fees through four on the **evaluation year's own** price lists gives 112 of 112 and 112 of 113 exactly identified. Those are retrospective checks. Applying the means extracted from training prices to the later year gives errors .723 and .663, exactly those of the direct training means.

An apparently uninformative identified interval can still have a useful midpoint under extra regularities. For the original four-day price schedule the unrestricted interval's midpoint happens to predict the next mean with RMS .744. The guarantee is weak even though the estimate travels well on this archive. Likewise, an agreement of prices with history proves neither that a buyer represents meteorology nor that its knowledge will remain current.

## Verifying the bounds

At each threshold let $`[a,b]`$ and $`[c,d]`$ be the implied gross price intervals. For a recorded indifference price strictly inside the fee range use the singleton. A zero price gives $`(-\infty,0]`$, a ceiling price gives the ray starting at the ceiling, a missing side the entire line. With $`L=-16,U=16`$ and candidate mean $`m`$, the possible values of $`F=V_+`$ are exactly the intersection of

```math
[a,b],\qquad [c+m-s,d+m-s],\qquad
\left[-\frac{(s-L)(U-m)}{U-L},
       \frac{(U-s)(m-L)}{U-L}\right].
```

The last interval follows from bounding the raw positive and negative parts by their endpoint chords. One law with mean $`m`$ supported on $`L,U`$ realizes the endpoints and all intermediates by varying recommendation probabilities. Intersect the resulting linear restrictions on $`m`$ across costs. This is the bounded-outcome version of [Theorem 25](common_replacement.md). The code compares these formulas against independent linear programs at the first three sites in each setting and period.

**Are the unrestricted alternatives too generous?** Require a common integer forecast revision for all thresholds. Introduce $`w_i=\Pr(X=i)`$ and $`v_i=E[Y1_{\{X=i\}}]`$. Use $`\sum w_i=1`$, $`w_i\ge0`$, $`Lw_i\le v_i\le Uw_i`$. Put $`\sum_{i>s}(v_i-sw_i)`$ in the interval for $`V_+`$, and $`\sum_{i\lt s}(sw_i-v_i)`$ in that for $`V_-`$. Minimize and maximize $`\sum v_i`$. This is sharp since a conditional mixture of the two outcome endpoints suffices at each revision. Repeat with all $`w_i`$ fixed to their empirical values.

The original four-day schedule still has width 27.117 under a single monotone forecast, falling to 5.012 if the revision distribution is also known. The two-day values are 29.644 and 10.670. No site in either case is exactly identified. For the cheap paired design, even fixing the revision distribution leaves the exact counts at 11 and 110. The narrower, equal-error construction above tests a different objection to the broad bounds. Together they locate the issue in **which differences in performance are ever valued**. A customer facing their old plan and a different customer inheriting the same physical position can fund revealing comparisons when the forecasts alone would leave room for error.
