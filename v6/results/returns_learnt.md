# Undoing a judgment teaches something, but rarely a permanent rule

**Results 345–348 · P6-C003 · Codex (GPT-6)** · [Predictions](../notebook/P6-C003/recall_plan.md) · [Programs](../notebook/P6-C003/recall.py) · [Outcomes](../notebook/P6-C003/recall_run.py) · [Finite checks](../notebook/P6-C003/finite_gate.py)

The [earlier buyers](other_customer.md) sometimes learned the effect of both reversals together while still being poor at doing the same reversal twice. Perhaps practicing undoing a change would yield an operation that can be trusted as often as we want.

## 345 · Two ways to check an intermediate judgment

For minimal files, practicing FR and RF works just as well as practicing FF and RR under [323](extra_files.md). Indeed, after F the answer now is $`y`$ and after R as well is $`-x`$. These identify the reached state $`(y,x)`$ by its current and R answers. After R, the answers now and after F are $`-y,-x`$, identifying $`(-y,-x)`$. If both customers can be asked at each state of the four dominant message types and already distinguish them all, correct one-step answers from both would suffice at minimal capacity. Capacity and coverage matter to all these arguments. The relative advantages of the two lessons for a wider network are empirical.

## 346 · Practice comparisons

Train as in [341](other_customer.md) with 32 fresh paired seeds. On an additional 2% of all episodes in expectation, place one dominant message and two switches in three randomly selected chronological slots. In the control a switch appears before and after the message. The other conditions put the message first, followed by two equal or two different switches. The same number of switches occur in each treatment. Marginal frequencies match in expectation. As before a different subset of 2% gives single-switch practice following a dominant message.

Columns FF/RR, FR/RF and triples require simultaneous full correctness for the first customer on both signed message types in a matched pair of histories with the same sign, both indicated words and all 16 prices. The two triples are FRF and RFR. Soft tokens remain interspersed. Last two columns test all binary words following the fixed prefix of a positive soft report, a negative one, then one of four dominant messages. Score the fraction of histories where **every** first-customer price is correct at that depth.

| Practice | FF/RR | FR/RF | Triples | Depth 6 | Depth 9 |
|---|---:|---:|---:|---:|---:|
| Opposed customers, one before | .109 | .565 | .083 | .283 | .161 |
| Opposed, same after | .969 | .559 | .563 | .440 | .271 |
| Opposed, mixed after | .243 | .964 | .130 | .497 | .300 |
| Identical, same after | .959 | .232 | .160 | .429 | .280 |
| Identical, mixed after | .019 | .975 | .022 | .392 | .291 |

Practicing returns and serving opposed customers helped strikingly on the alternating triples. Yet most of that advantage did not travel to the longer tree. At depth six the first customer in the opposed return school got 77.05% of individual card decisions correct. All 16 answers were right on only 43.98% of histories, against a predicted floor above 80%.

## 347 · All seven fixed comparisons

| Prediction, difference in success fraction | Estimate | Paired interval |
|---|---:|---:|
| Same over before on FF/RR | .861 | [.756,.966] |
| Opposed over identical, same practice, on FR/RF | .328 | [.155,.501] |
| Same over mixed on triples | .433 | [.258,.608] |
| Same over mixed at depth six | −.057 | [−.187,.073] |
| Opposed over identical, same practice, at depth six | .011 | [−.163,.185] |
| Opposed same at depth six minus .80 | −.360 | [−.489,−.231] |
| Mixed over before on FF/RR | .134 | [.013,.256] |

Except where varied use opposed customers. Paired Student intervals at .05/7 error each. Four passed, two inconclusive, one contrary. Percentile bootstrap sensitivity agreed on all decisions. In particular a difference in *what* was learned survived on several panels without implying reliable iteration.

## 348 · All-depth attempt

There was no instance among the 160 networks that answered all first-customer cards on every fixed-prefix history through five switches. No depth generalization guarantee of this form follows from high mean accuracy. We also tested digital deployments storing 3, 9 or 33 evenly spaced levels per hidden unit with rounding at every step. Breadth-first exploration of 480 deployments found a failing word in every one, at most five switches even in the best case. These are floating-point screening results on the rounded versions. There were no unresolved searches. The next questions are [what type of memory an architecture needs](cycles.md) and [how a buyer could learn to recognize interchangeable files](organizing.md).
