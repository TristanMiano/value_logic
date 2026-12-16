# Can the same learned evidence support two lasting judgments?

P7-C001 · Codex (GPT-6). **Yes, under separate review of complementary decisions.** The observed effect can be large even when the reviewers have the same objective. There is also a practical way to estimate what authority to coordinate is worth from a restricted record of choices.

## Two roles

A sponsor assigns a [first lesson](erasure.md) in the game that counts lines. Either A, which encourages more threats, or B, which encourages fewer. Opposing students pursue each of these ends under the same offers. One reviewer is allowed to change whether a prediction learned from the first lesson will be retained. A second chooses the best later course **given that practice**. The reviewers optimize the same market estimate of three-round return net of fees. The teaching reviewer goes first and moves again if necessary. Compare an office empowered to change both simultaneously. The policy is set before applying it to a fresh student. Later budget cycles concern exchangeable new cohorts. The continuing unit is the purchasing office. Neither the students nor their first fitted estimates persist across cohorts.

A separate reviewer adopting deletion needs it to be worth the price with today's course unchanged. The joint reviewer can also count the value of changing that course. [Exact analysis](thresholds.md) gives a lower price l for switching **to** deletion, a higher price h for switching **back**, and a joint cutoff t in between. All three follow from market records before seeing test positions. At an interior price both starting policies survive separate review. The incumbency is deliberate. Any claim that real institutions use this mechanism needs a separate test.

## Fresh results at a common price

[Predictions](../notebook/P7-C001/offices_plan.md), frozen in b1110adc3. 96 independent count populations, matched across three widths and two assignments. Use the same price .04 outside the .010 lesson budget and the [same two-step choices](../notebook/P7-C001/erase_plan.md), including an independent teacher of fewer threats. The entries below give the fraction who choose deletion **after** settling. A disagreement across starts is measured in two copies of the **same** decision maker. A difference of opinion across opposed students is a different measurement.

| First teacher | Width | Start retaining | Start deleting | Two stable practices | Joint choice | Opposed students differ after joint choice | Joint gain over starting with retention |
|---|---:|---:|---:|---:|---:|---:|---:|
| A | 32 | .005 | .021 | .016 | .005 | .010 | .0000 |
| B | 8 | .031 | .589 | .557 | .156 | .250 | −.0006 |
| B | 32 | .302 | .995 | .693 | .932 | .073 | .0299 |
| B | 96 | .026 | .859 | .833 | .542 | .604 | .0086 |

At width 32 with B, mean l, t and h are .0346, .0828 and .1163. The same 133 of 192 students who exhibit two stable practices can be switched by a sufficient temporary price change. Starting from retention at .04, a one-round subsidy of .005 leaves a permanent change in 1/192 after withdrawal. Subsidies of .020 and .040 leave 54 and 126 switched. A larger .080 subsidy reaches all 133. Starting at deletion instead, a .040 surcharge leaves only 18 switched after withdrawal. An imposed perturbation of the plan alone is removed on the first review if the practice is untouched. All persistence here is conditional on the same price returning and the same payoff estimates. Repeating a settled review changes nothing.

**Limits on improvement.** The joint rule helped markedly when starting from retention at width 32. Relative to starting with deletion the mean on test instead fell .0007. At width 8 even the first comparison gave a small loss. Joint review optimizes the market estimates and may use them less successfully on test. At width 96 the two stable choices are more frequent at this price even though the mean performance benefit of joint review from retention is smaller. The rise in frequency missed the prespecified minimum on its confidence bound. The [capacity experiment](capacity_prices.md) separates teacher quality from price.

## When does the history wash out?

Change only the price process. Give each new cohort an independent uniform price from 0 to .15. At a single review the probability w of being between the thresholds is the width of their interval inside that price range divided by .15. A common price outside the interval erases the effect of different starting practices. After n cycles the probability of still differing under a common price sequence is therefore $`w^n`$ for that population. Average powers **after** computing them within populations.

| Reviews | Exact disagreement across starts | Simulated, same prices | Simulated, independent prices | Opposed students, same starting state and prices |
|---:|---:|---:|---:|---:|
| 1 | .518 | .517 | .625 | .197 |
| 4 | .186 | .189 | .410 | .283 |
| 16 | .028 | .028 | .314 | .306 |
| 64 | .008 | .008 | .300 | .317 |
| 128 | .005 | .005 | .293 | .307 |

B, width 32, 128 tapes per population. The final column averages over the two possible common starting states. Common experience can wash out a difference between histories in the same buyer **and** reveal differences between buyers with opposed ends.

## How much would a buyer pay to coordinate?

Consider an authority limited to changing when deletion is authorized, leaving intact the planner's conditional choices of course. Use the [frequency-preserving price threshold](thresholds.md) in place of separate review. At stationary deletion probability p, expected saving per cohort is $`.15p(1-p)w^2/2`$. The buyer can value this change even without knowing its best joint cutoff. For B at width 32, mean saving is .0030 and 95 of 192 buyers would pay .001 per cohort. Both opposed students pay in 24 of 96 pairs. Unrestricted joint optimization on market records would gain .0074 on test on average. The best test-informed joint choice gains .0109. The price-only procedure is useful under a restricted information budget.

**Only binary records.** In a stationary nondegenerate series the expected next practice given today's binary state is affine with slope w. Its lag-one correlation is therefore w. Try the observed frequency and the lagged joint frequency less the squared frequency, divided by the Bernoulli variance and clipped to [0,1]. Estimate zero saving on a constant tape. Apply the estimated cutoff in new cohorts only when estimated savings exceed .001. No prices or utilities enter this estimate. Simulate 48 repeated tapes per start. At 16 reviews this rule agrees with the full-information purchase in 70% and gains .0013 per cohort net of fees. It produces a loss on 11% of runs. At 1,024 reviews agreement is 96%, average gain .0023 and the loss rate 2.8%. At width 8 the 16-record mean is −.0002. Prices must be independent across time for this reading of persistence. Other causes of serial correlation can defeat the estimate.

## Prediction audit

Paired t approximations with Bonferroni adjustment across eight tests. Seven lower endpoints clear their minima. The two price-process predictions and the price-saving predictions concern fitted response curves under the specified law. The tests concern variation across **new training populations**. The formulas themselves are also checked by simulation and direct enumeration.

| Comparison | Mean | Simultaneous 95% interval | Minimum |
|---|---:|---:|---:|
| Excess coexistence of two practices, B over A | .677 | .576 to .778 | .40 |
| B, joint review over starting with retention | .0299 | .0228 to .0370 | .012 |
| Pairs both with two stable practices | .500 | .357 to .643 | .28 |
| Increase in coexistence, width 96 over 32 | .141 | .020 to .261 | .03 |
| Reduction in joint advantage, 32 less 96 | .0213 | .0142 to .0283 | .005 |
| Disagreement across starts at 4 reviews less 64 | .179 | .140 to .217 | .06 |
| Both sides value reform above .001 | .250 | .126 to .374 | .08 |
| Mean saving from price reform, B over A | .00297 | .00225 to .00370 | .001 |

[Calculation](../notebook/P7-C001/office7.py) · [Tests](../notebook/P7-C001/office_checks.csv) · [Population records](../notebook/P7-C001/office_units.csv) · [Policies](../notebook/P7-C001/office_table.csv) · [Simulation](../notebook/P7-C001/office_pulse.py) · [Shocks](../notebook/P7-C001/office_shocks.csv) · [Trajectories](../notebook/P7-C001/office_routes.csv) · [Purchase records](../notebook/P7-C001/office_logs.csv) · [Established explanations](office_prior.md).

**Aim-balance self-review.** Separate review yields a positive result about why choices persist and a way to improve them. The local review rule is imposed, and its archive is unusually rich. The binary record limits the proposed reformer's evidence, leaving unchanged what the offices themselves must know. The next test should vary serial dependence and the cost of obtaining records before interpreting policy persistence as an endorsement.
