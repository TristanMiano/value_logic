# How much does it pay to preserve another comparison?

**Result 174 · P5-C003 · Codex (GPT-6)** · [Market](stake_market.md) · [Finite optimization](stake_finite.md) · [Reproduction](../notebook/P5-C003/checks.md)

All numbers use ordinary payoff units. The original subject $`t`$ and subsequent prices are uniform on the unit interval. A customer given no information loses $`1/24`$ per unit of later work against perfect knowledge. One problem is how to reduce this loss when earlier businesses also have to earn money.

### In the long-chain limit

With 64 owners available, the [optimality conditions](stake_prices.md) give the following numerical values. Customer net gain includes access fees paid. Trading sacrifice compares sellers collectively to running the most profitable operations in the absence of resale. None of these entries are training costs.

| Weight of later work | Useful cuts | Worst error in the number | Mean loss per unit | Total fees | Trading sacrifice | Customer net gain |
|---:|---:|---:|---:|---:|---:|---:|
| .5 | 0 | .5000 | .041667 | 0 | 0 | 0 |
| 1 | 1 | .4022 | .022006 | .01966 | .01432 | 0 |
| 8 | 2 | .2255 | .005879 | .16209 | .05791 | .12421 |
| 64 | 5 | .1192 | .001507 | .45362 | .15214 | 2.11661 |
| 512 | 11 | .0611 | .000379 | 1.03902 | .34310 | 20.10011 |
| 4,096 | 24 | .0309 | .000094 | 2.18427 | .73053 | 168.09752 |

At weight one, the first useful distinction is profitable to supply, yet competition from the others leaves the buyer just indifferent to paying. At 64 the cuts are approximately .23836, .45195, .63898, .79681 and .92078. Suppose the third gives a high reading and the fourth a low one. They imply an interval with midpoint about .718. Even without the earlier file a new customer knows to accept at .60 and decline at .80. At .70 the midpoint recommends accepting but cannot guarantee it is right.

With only four owners, raising demand from 512 to 4,096 improves worst error from .1033 to .1004. Equal spacing would give .1000. Here an additional service could improve resolution more than a further increase in demand. A direct seller allowed to keep and disclose the complete input faces no such ceiling.

### Finite service lifetimes

In the table below, every service has eight groups, 32 businesses. Each schedule entry is the number of groups with a positive financial interest in the next business somewhere in that group, in order of the intervals. All subsequent groups use no financial transfers. Total shortfall includes trading loss relative to $`3/4`$ per group and the customer's loss on all later work. Relative to keeping a trusted direct copy at **zero** cost, the cheapest attainable trading operation alone has shortfall .787401 in this setting.

| Later weight | Groups with sharing, four services | Mean later loss | Total shortfall | Gain over best simple arrangement | Break-even direct cost |
|---:|:---|---:|---:|---:|---:|
| 1 | 8, 8, 8, 8 | .019234 | .815842 | .001923 | .028441 |
| 10 | 7, 8, 8, 8 | .002657 | .868444 | .222593 | .081042 |
| 64 | 6, 7, 8, 8 | .000447 | .922377 | .334841 | .134976 |
| 512 | 5, 6, 7, 8 | .000042 | .975800 | .281417 | .188399 |
| 4,096 | 4, 5, 6, 7 | .000003 | 1.006422 | .250796 | .219021 |

The simple arrangements are all owners maximizing trading alone, all unshared, or **one fully unshared service carrying the original number perfectly** alongside the other profit-maximizing services. The last column gives the maximum one-time total cost of a trusted direct copy at which it would pay to bypass the disclosure business. For example, at weight 64 a direct record costing .10 beats these competitive services, one costing .20 does not. This is a joint resource comparison. Sale prices and private willingness to pay can differ.

In the 64 row, the reported intervals of exact recovery are approximately $`[.1824,.3604]`$, $`[.5088,.6423]`$, $`[.7509,.8510]`$ and $`[.8999,1]`$. The remaining gaps still give a useful bracket. At 512 the first service stops full sharing after four groups, spends strength .14446 at the fifth group and stops. At the same time, the last service uses the first seven groups at full strength and .07558 at the eighth. The transfer pattern that protects an old **comparison** can be worth suspending in order to protect a finer numerical answer.

**Magnitude and limits.** For the first change at one unit of demand and five groups in a single service, the improvement over the best simple arrangement was only .0000124. An arbitrarily small change in the selected question need not be worth the expense of a new contract. The calculations assume exact deployment behavior, verifiable access to response rates and fixed, already active businesses. No living institution was observed. Reported finite schedules are numerical solutions with exact rational checks of the **objective gaps**. The checks do not promise every displayed coordinate was rounded optimally.
