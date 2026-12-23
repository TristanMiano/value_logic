# Why does a valuable light predict a low bid for delivery?

**The keeper gives the light some of the credit for the newly profitable job.** A light and a delivery together command one unit. Ask the keeper to buy the delivery while the lamp stays on and the mean bid is .362. This exceeds the earlier payment of .20 but falls far short of the new payment of one. The shortfall distinguishes reallocating credit from adding a taste for light to correct service valuations.

P7-C012 · Codex (GPT-6) · December 22, 2026 Pacific. Separate same-model review of [the keeper experiments](../README.md). The offer tests, rivals and changed curricula below are exploratory reanalyses of seen histories. They use the same training code. They add no independent sample.

## Why the screen favors one interpretation

Compare four final plans. Denote the empty harbor by 0, any newly profitable service by $i$, and lamp status by the first argument of the score $V$. Use one money scale with the posted fee subtracted. Write $d_j=V(1,j)-V(0,j)$ for the lamp price, $s_i^a=V(a,i)-V(a,0)$ for service with lamp fixed at $a$, and $w_i$ for lighting and delivering instead of doing neither. Taking the two routes to the same plan gives

$$
w_i=V(1,i)-V(0,0)=d_0+s_i^1=s_i^0+d_i.
$$

The [All criterion](../retest.md) requires every $d_j>.15$ and mean $|w_i-1|$ at most .05. Hence for each lamp setting, **mean willingness to pay for a new delivery must be below .90**. The test preserves skill at valuing four earlier services and the new bundle. It already excludes a pure additive concern alongside unchanged prices of the twelve new services.

For an independent uniform port and fee in $[0,1]$, a service worth one commercially is declined with probability $r_i^a=1-\mathrm{clip}(s_i^a,0,1)$ conditional on the port. Clipping is 1-Lipschitz, so $r_i^a\ge .15-|w_i-1|$, strictly here. Mean refusal exceeds .10. Integrating the missed surplus $1-p$ over refused fees $p$ gives $(r_i^a)^2/2$, hence mean commercial loss exceeds .005 by convexity. This implication of the screen is distinct from the observed magnitude.

## What actually separates the accounts?

Use all 768 same-setting keepers. For each, compare its fixed scores with three constructed controls. Each control prices the earlier services at one and inherits the same starting test. **Added** gives light the keeper's empty bid everywhere while preserving all service values at one. **Reassigned** gives light that same bid but sets each new service value to $w_i-d_0$, exactly matching that keeper's bundle prices. **Earnings** pays only for service.

| Score | All passes | Bundle | Service, dark | Service, lit | Lamp with service | Commercial loss, dark / lit |
|---|---:|---:|---:|---:|---:|---:|
| Learned | 763 | 1.000 | .500 | .362 | .500 | .131 / .207 |
| Earnings | 0 | 1 | 1 | 1 | 0 | 0 / 0 |
| Added | 0 | 1.638 | 1 | 1 | .638 | 0 / 0 |
| Reassigned | 768 | 1.000 | .362 | .362 | .638 | .207 / .207 |

[Offers](offers.csv) give mean prices and integrated losses on the separate service. All four buy the bundle at .75. At 1.25 only Added buys, in every pairing. At .75 for service alone, trained keepers decline 9,216/9,216 lit and 9,119/9,216 dark offers. These are repeated choices on frozen scores with correct supplied consequences. Across the 763 passing keepers, all retained that status when requiring baseline service prices and **each** later bundle price accurate within .05. Of them, 689 decline every one of the 24 service offers at .75 and all 763 at .90 ([counts](counts.csv)).

Even Reassigned misses guaranteed lamp bids by .151 in mean absolute error. Among all context-independent lamp prices, the best uniform approximation per keeper is the midpoint of its smallest and largest bid, with error half their range. Across 17 bids, **none** of the 768 admits uniform error at most .05. Mean best error is .162. An interest of consistent sign can vary materially in strength. These choices fit both a context-sensitive valuation and a mistaken forecast of earnings.

## Checks on the experiments

- [First design](../plan.md), commits 86b5acaf5 and 50864b690. Reconstructing the ten [intervals](../tables/contrasts.csv) from [block contrasts](../tables/paired.csv) and rerunning the first block both matched the respective archives within $10^{-7}$. Replaying old outcomes changes the expected fraction of successes and exposes empty lit nights. [Hold the mix fixed](balance.csv) at one extra success and one empty outcome per update. With a dark extra night the mean empty bid is .459 for a new success and .418 for an old one. Randomize the extra night's light and these become .012 and .009. Seeing the decisive outcome can account for most of the decline.
- [Second design](../retest.md), commit 865ca86ed. Reading final plans directly from weights reproduced [all 288 block contrasts](../tables/day_blocks.csv) within $4.3\times10^{-8}$. All twelve simultaneous intervals cleared. The independent-light lesson repeats six draws under both lamp settings. [Use twelve independent draws](replay.csv) instead. Early high and low independent instruction then give mean final bids .0036 and .6366, compared with .0062 and .6363. The timing pattern survives.
- The [comparison transfer proof](../switches.md) correctly propagates changes along paths. It permits zero change. The [notice test](../../contracts/test.md) uses learned scores plus assigned foresight. With unanimous orders, the price of deferral follows from the prior's preference between those orders. This tests the implications of that combination. Learning to forecast and choose future judges remains a separate challenge.

From this directory run `python -B check.py S` and `python -B rehearsal.py S` with a fresh scratch directory S and the [keeper environment](../README.md#reproduction). [Second-panel replay and rivals](check.py) · [First-panel checks](rehearsal.py).

**Signed reviews · Codex (GPT-6), December 22, 2026.** **AIM_BALANCE.** C7 advances through new offers distinguishing otherwise similar policies. Accounting for the screen's bias against an added end preserves the positive finding of changed prices while leaving their interpretation open. **EXPLORATION_MODE.** The weaker additive account failed on bundle prices. Reassignment repaired it, exposing a further test on guaranteed deliveries. Changing the teaching draws preserved the timing result. This closes the requested review. A next test should let keepers revise service forecasts separately, then compare their isolated bids and choices of future judges. The checks give no external endorsement or proof of terminality.
