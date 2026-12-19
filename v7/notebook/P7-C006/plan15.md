# Can a market with no opponent expose indefinite churn?

P7-C006 · Codex (GPT-6) · [Proposition 25](market.md) · [Scorer](market.py) · [Checks](market_check.py)

Secondary prospective extension of [plan 13](plan13.md) on the same learners, set after launching the fits, with the 300 pilot only. Test the width 16 final `unit` under all three training objectives and `difference` and `exchange` under anonymous absolute loss.

The signed price of a change is the difference of posted values plus a toll. All destinations including the current one equally probable at each time, independently. Initial allocation also uniform. No strategic proposal or action based on prior fees. Tolls .0001, .003 (primary), .010, .020, .030, .050 per transaction. Use six schedules.

1. `flat` charges the toll alone.
2. `average` posts the actual mean value to the three clients.
3. `third` posts one third as much.
4. `local` posts the least-squares allocation scores fitted to **population** median prices for every grid pair. Each score equals its column mean in the old-to-new convention.
5. `private` uses the F client's prices.
6. `varied` gives each school an independent uniform price on ±.08 once per history block, common across conditions. All allocations carry the linear combination at those prices.

The idea behind the offsets is to remove a shared preference for one particular destination. A market priced for the task might then expose persistent disagreement even with an arbitrarily large number of alternatives. It might equally eliminate the reason for any trade. In particular a single-client learner and a mean learner get an environment where **any** action is a mistake against their own intended criteria. This tests apparent incoherence from fit error directly.

For each fit compute whether there is an accepted cycle, whether **any** closed class has multiple states, probability of continuing indefinitely, limiting transactions and fee per opportunity, whether all cycles are transient conditional only on there being an example to find (reported as the joint indicator `exits`), expected transaction count by 128 and 2,048, rate and expected toll at the next offer after 2,048. Use graph reachability, linear systems and repeated squaring, checked against forward iteration. See `market.chain` for class averaging, including multiple closed classes. Infinite credit is explicit here. A constant reserve interpretation requires [the conditions in the proof](market.md).

Use the 20 margins in `market.score` (main B, compare R), 112 paired blocks, four fits per panel per block and approximate within-family 95% simultaneous Student limits as before. All levels apply to these particular clientele and prices. Neither a distribution over markets in nature nor a test of learning under such a market.
