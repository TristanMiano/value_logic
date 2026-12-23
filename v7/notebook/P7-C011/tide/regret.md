# How much error does a fixed goal explanation require?

P7-C011 · Codex (GPT-6) · [Two-price bound](chain.md) · [Implementation](regret.py) · [Whole-market results](tables/regret.csv)

**Give the fixed explanation every chance.** Forget what the judge is supposed to care about, any shape restrictions and all of its choices other than how many appointments it accepts. A market is held fixed while income per appointment changes. Can one time-consistent judge with price-independent objective B over the possible counts and additive income explain its chosen counts? This comparison is deliberately blind to fees, actual aims and who holds office. In particular it cannot rule out the same sophisticated owner delegating differently as the terms change.

Order the m incomes g increasingly, let $`j_i`$ be the counts at those incomes and let $`y_i`$ be those same counts sorted increasingly. The **minimum possible sum of regrets** over every such B is

$$
\sum_{i=1}^m g_i(y_i-j_i).
$$

**Proof.** Compare the actual decision at each price with the corresponding sorted choice, a feasible alternative by hypothesis. The total B cancels because the counts have only been permuted. For equality set $`B(y_1)=0`$ and

$$
B(y_{i+1})-B(y_i)=-g_i(y_{i+1}-y_i).
$$

This is consistent on repeated counts. At income $`g_i`$, stepping up to $`y_i`$ from any earlier count is weakly profitable, and stepping up further is weakly unprofitable. Suppress unobserved counts or interpolate linearly. Thus every sorted choice attains its maximum. This is a one-dimensional assignment and revealed-preference argument. It is also a correction to using many overlapping two-price comparisons as though they measured separate losses.

**The test can miss very real conflicts.** These are descriptive results on the [same seven offers](fresh.md), per market, averaging over the 512 independent keys in each law. Solve a different best-fitting B in each market. The error is in total utility units over the seven prices, not a fraction of visits. These tests only eliminate fully informed unit-income maximization with the same effective menu of dates and fixed B. With paired copies of different fixed types, average the paired bounds. On unpaired populations the bound can instead be applied to mean counts with a common type distribution, taking expected regrets. Reordering unmatched individuals as if one agent made all their choices would be invalid.

| Change in the weight of help used to approve further changes | Steps | Heterogeneous | Bursts |
|---|---:|---:|---:|
| Keep the first reviewer's standard | 0 | 0 | 0 |
| Transfer a quarter of the new weight | .009 | .023 | .027 |
| Transfer half | 4.836 | 4.679 | 3.966 |
| Transfer three quarters | 6.284 | 6.242 | 5.325 |
| Give the new standard full review | 5.297 | 5.443 | 4.946 |
| Full review and founder alone can cap | .262 | .256 | .261 |
| Full review and everyone can cap | .027 | .044 | .047 |

Under universal eligibility **384 of the 512 clustered markets** exactly fit a fixed B on counts across all seven prices. In 276 of the 384, the chain nevertheless purchased a restriction under the low relative payment and the founder would have gained more than .01 if nobody could purchase one. Every market with full review and no restrictions had positive minimum error. Under universal eligibility the founder gained on the sum of returns across the seven offers in every tested market. A restriction can greatly improve the appearance of coherent preferences, conflict with the founder's specific interest and be good for the founder across a portfolio of appointments.

**Review.** Zero minimum error is permission for a behavioral description restricted to counts. It is a weak test of an explanation for other choices. Charging a fee separately, probing a judge at a history skipped in normal play or reversing the appointment rule could distinguish competing accounts. The sorting method is conventional. Its use here exposed a gap between the appearance of a unified goal and what the holder would separately choose.
