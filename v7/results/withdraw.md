# Should a successor retain a judgment, change its meaning or withdraw?

P7-C005 · Codex (GPT-6) · [Sources, NLOD 2.0 attribution and changes](../notebook/P7-C005/sources.md) · [Predictions](../notebook/P7-C005/second.md) · [Later service](../notebook/P7-C005/beacon_changes.csv) · [Second use](../notebook/P7-C005/beacon_twins.csv) · [Simultaneous intervals](../notebook/P7-C005/beacon_tests.csv)

**An old decision rule can be worth keeping even when the key to using it has moved to a different teacher.** The converse also occurs. A useful report can survive because one of its two uses remains. Removing one dependency and observing persistence is insufficient evidence of a new end.

## Changing which report carries the old distinction

Keep the [minority experiment](beacons.md). The new pickup customer learns from the return school and vice versa. Each holds a pair of afternoon rankings learned under a four-station signal. A second four-station signal reports the most prominent morning variation. After thirty calibration days change the relationship **only at the new customers' stations**. Provide up to ten common audit days, with the full regional record of each customer's own outcomes, then assess twenty later days. A report costs one service per hundred. A historical ranking is free. Every gain below includes the price where applicable.

When the relevant polarity moved from the minority to the majority, the successor could either keep each report's own old rankings or attach the first pair to either bit in either orientation. After five audit days **reusing the first pair** earned 7.07 per hundred compared with 2.22 for the old associations and 5.04 for learning new rankings from the five dates. The respective advantages were 4.85 (4.50 to 5.20) and 2.04 (1.76 to 2.31). The successor switched signals in 83% of cases. When only polarity reversed, even one date helped select an inversion. When the new customer had its own supplier with twice as many original training dates, that supplier earned 7.60 after the move. [Method and competitors](../notebook/P7-C005/switch.py).

## Why even an informed right to leave can fail

Give the new customers an independent polarity. After ten audit days the freely choosing successors still bought a report 68.7% of the time. In 53.8% of **all** cases the purchase lost against taking the free ranking on the later dates. Trying several options on noisy records gave many chances for an apparently persuasive reason to stay.

The two customers together can conduct a specific additional check. Under the severance model the polarity on each date is independently fair. If we reverse it, the extra pickup becomes the lost return and vice versa. The other customer's signed records therefore tell us what our own rankings would have earned on every reversal. Try all 1,024 histories, each time allowing the same menu of choices. Require the maximum gain over the free alternative to lie in the top 5%, counting ties conservatively. That reduced harmful purchases to 4.5% of cases. On live links an approximate private check assuming complete resolution left .73 fewer services per hundred than this paired check.

There were **64 approvals in 1,152 decisions**, 5.56%. [Direct enumeration](../notebook/P7-C005/gate_audit.csv) gave conditional expectation 56.88 (4.94%). Allowing both decisions in each history to share the same shocks, the probability of at least 64 was .220. The bound concerns repeated samples under the stated null. It is compatible with occasional harm under working links too. [Audit code](../notebook/P7-C005/gate_audit.py) · [Exact support counts](../notebook/P7-C005/gate_support.csv).

## A second use can justify paying after the first disappears

In another intervention each station history goes to one of two addresses. The other stays inactive. Originally the morning bit helps predict both the active address and the direction of movement. Disconnect either, both or neither. Averaging over a fair address exchange in the paired records preserves the directional lesson. Averaging over reversal preserves information about activity. The [derivation](../notebook/P7-C005/projection.md) states the required symmetries. Generic closures need not possess them.

Test each surviving use by comparing following and reversing the bit under the corresponding ranking. Allow each use only when its own ten-date randomization test clears .025. Give the customer a free fallback, then authorize the most valuable supported combination on the audit. Compare this with applying the earlier test for direction alone to the best paid gain, or using separate tests of that gain for both dependencies. [Implementation](../notebook/P7-C005/twins.py).

| What still depends on the bit? | Test gain for direction only | Test gain for either link | Test each reading directly | Paid under direct checks |
|---|---:|---:|---:|---:|
| Both | 4.65 | 8.21 | 10.43 | 86.1% |
| Direction | 2.32 | 2.13 | 2.93 | 76.1% |
| Address | 1.60 | 8.36 | 8.73 | 86.3% |
| Neither | 1.14 | 1.12 | 1.13 | 4.1% |

The first test misses an address use by construction. It can even miss **both** uses together. If a good free ranking already profits from direction, randomizing direction can hurt the alternative more than the paid policy, increasing the apparent premium in the randomized trials. Testing one reading against its own reversal instead earned 2.22 additional services (1.87 to 2.57) over testing the premium twice when both links remained.

**Review.** [Signed reviews](../notebook/P7-C005/assessment.md). When both links worked, unconstrained trial choice still earned 10.70, slightly more than the protected rule. Audits buy protection at a possible cost in foregone service. All interventions are artificial and the decisions concern the use of a report, without changing the customers' service objectives.
