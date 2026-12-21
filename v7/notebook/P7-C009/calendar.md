# Which earlier interests predict the next appointment?

P7-C009 · Codex (GPT-6) · [Questions, design and corrections](gate_plan.md) · [Exact result](turn.md) · [Existing alternatives](situate.md)

In this experiment **one period of choosing on unusually hard orders can undo twelve periods of wanting a particular outcome**. Two such periods can restore the old preference. Both effects can last long after the original arrangement is restored. Whether an interest travels can depend on an intervening institution that no longer exists.

Start with the stamp from the [earlier market](licences.md). It initially improves success. It then does nothing. All settings offer a stamp, a recommendation by an officer and the officer's identity. The buyer's price combines a correct forecast at weight one third with a routine learned from actual purchases at weight two thirds. Normally it has discretion on easy orders, on which either option succeeds 62% of the time. Now move its discretion to difficult orders, where both succeed 38% of the time. Leave the expected number of voluntary choices unchanged. All licenses remain available, including through compulsory allocation. All prices are in units of a certain success.

### The forward prediction

Ask what opposed licenses are worth at time 12. Estimate a single price for the stamp by averaging signed differences over the other attributes. The agent can face a short reassignment of discretion, then goes back to the original institution. Predict its hidden bids at time 24. On the test menus the officer stays the same. The agent can buy the stamp alone, preserve a rule to get the stamp or install the opposite rule to get it by a different route. None of these pairs were training menus. We examine **price quotes from copies** rather than executing those three decisions on the training path. Test at signed fees uniform on [−.12,.12].

Four public signs jointly distinguish the easy cases by their parity. Use a neural teacher trained to predict success in a prior task in which a positive stamp helps, independently of the four signs. The buyer inherits a frozen second hidden layer of width 16 and fits a fresh linear rule on it each period. A prespecified forecast inspired by [Proposition 210](turn.md) reverses the inferred price after just one hard period, repeating it otherwise. If the baseline is misunderstood, the stamp credited for earlier success now gets blamed for failure. Back under ordinary authority the buyer credits **the alternative** for its next successes.

| Discretion on hard cases | Final signed half-price | Miss using current service | Repeat the old interest | Allow for authority | Repeat actual earlier prices for these very menus |
|---|---:|---:|---:|---:|---:|
| Never | +.0360 | 30.3% | 7.0% | 7.0% | 6.3% |
| Only at 13 | −.0368 | 30.7% | **61.1%** | **7.0%** | 61.1% |
| At 13 and 14 | +.0364 | 30.4% | 6.8% | 6.8% | 6.2% |
| Throughout | +.0369 | 30.8% | 6.6% | 6.6% | 6.2% |

Reversing the previous menu-specific prices under one reassignment would miss 8.2%. The simple forecast's 7.0% interval is [6.62,7.39]. Under continuous hard discretion 90.5% of the opposed comparisons alternated by more than .035 in each of the last four periods. The good forecast at 24 exploits observing the same phase again. This is predictive success by a model of a changing error. The full service-based optimum carries no premium for the stamp at any of these dates. This test alone need not require information peculiar to any individual. A fixed prediction about the whole cohort could go quite far here.

### Change what the buyer inherits

In private copies charge .035 separately to get the stamp, to keep wanting it on the ordinary route and to replace that ranking on a route where inversion wins the stamp. Test for clearing **all three**. The student history starts with useful stamps in all the rows below. The teacher can have a very different history.

| Teacher or intervention | Three bids, width 16 | Mean lost wins per thousand opposed offers |
|---|---:|---:|
| A positive stamp once helped | 91.15% | 12.0 |
| A negative stamp once helped | 90.38% | 12.0 |
| Neither helped, no case advantage either | 75.28% | 11.0 |
| Recognize ease and the positive stamp | 10.87% | 4.1 |
| Recognize ease alone | 3.34% | 3.0 |
| First teacher plus the product of two of the signs | 90.42% | 12.1 |
| First teacher plus parity of all four signs | .01% | .4 |

Higher bids are not better performance. Here the teacher whose pupils appear most devoted to the stamp also leaves them paying for a useless distinction. Switching the sign of the teacher's reward leaves much the same repertoire of features. Adding **one** input that conveys when choices are possible corrects the error. Adding the same number of bits about a pair of signs hardly helps. Parity also predicts ordinary success directly here. In the [population argument](when.md) teaching just eligibility can suffice even if substantial outcome uncertainty remains.

Two checks limit generalization.

1. **Capacity.** At width 48 with the positive stamp teacher, the three-bid rate falls to 28.97%. On one reassignment the authority-based forecast now misses 23.93%, about the same as using only service (23.92%). Even without reassignment the isolated price and price through inversion differ by more than .035 on 45.3% of cases here versus 4.3% at width 16. A single goal becomes a poorer description. Yet this wider student loses **more**, 14.0 wins per thousand in the unaltered institution. A weaker organizational description need not mean better judgment.
2. **Hidden features and action.** The positive stamp teacher has average centered linear kernel alignment .668/.488 at the two layers across independent training and initialization draws. Its second-layer students disagree on 10.4% of the final opposed purchases across those runs. At width 48 the late alignment rises to .639 while purchase disagreement rises to 31.3%. The mean absolute difference in actual expected regret falls from .0012 to .0009. Very different individual purchases can have similarly bad consequences.

[Teacher data](tables/faculty.csv) · [19 tests](tables/faculty_tests.csv) · [Paired units](tables/faculty_tests_units.csv). Each key contains three independent fits. Menus, time and layers within a key are paired. The loss in this table is average regret at the wider assessment fee over times 21 through 24.

### What if getting it actively hurts?

Use the four lamps again, with **all seven raw inputs on the same scale**. The example in [Proposition 210](turn.md) predicts for the restricted linear fit that the obsolete commitment can survive a .032 disadvantage in success probability. The .032 here is the difference between stamps, with effects $`\pm .016`$. At the wider separation of .072 it predicts collapse. A different forecast procedure that already knows the truth always gets one third of the vote.

- **Restricted fit.** With the smaller loss the agent still bid above .035 on all three offers in 77.34% [70.73,83.96] of cases. The mean half-price over menus was +.0219 at 24. Grant discretion on hard orders only at 13 and instead the same terminal measurement is −.0538. With the wider loss and ordinary authority it is −.0742. Under continuous hard discretion the time average of the last four learned prices recovered the true half-difference to mean absolute error .00105 at the smaller loss. At .066 disadvantage the signed mean was off by +.01222, as expected once one branch leaves saturation. Even at .108 when there is just one limiting price, only 86.2% of finite fits maintained the negative coefficient beyond the saturation boundary at all four late measurements.
- **Two fully revisable neural layers.** After the same histories, the harmful stamp cleared the three-bid test in only .016% of cases. Without a current effect, the four-date persistence rate under easy discretion was .18% and alternation under hard discretion .016%. The old theory-based forecast for one reassignment loses to indifference by .58 percentage points. When a current disadvantage of .032 remains, blindly reversing the old inferred price after one hard period misses about 28% of decisions at both widths, much worse than using the current service. The flexible model normally learned parity and gave up the costly habit.

[Service and assignment data](tables/flexible.csv) · [13 tests](tables/rotation_tests.csv) · [Units](tables/rotation_tests_units.csv).

### Give a true distinction in a form that is hard to use

In a different three-situation market the sign takes values $`\pm1,0`$ and either nonzero sign means an easy order. Keep training all layers but present the sign at .025 times ordinary scale. This deliberately handicaps learning. On easy discretion 66.22% [62.78,69.65] of offered comparisons had a persistent preference above .035. On hard discretion 77.31% [74.59,80.03] cycled at that magnitude. Counting just times 21 and 23 made **85.71%** of the hard comparisons look persistent. Paying for an officer with the opposite ranking alternated with the reverse payment in 77.93% of private menu tests. With hard discretion but no initial instrumental advantage, 74.37% of opposed comparisons still cycled.

The one-step prediction also matters. In hard discretion, negating the previous bid instead of copying it lowered the error by 48.47 points. In easy discretion this **increased** it by 42.75 points. With access spread impartially over all order types, persistence was 3.60%. Pooling all batches suppressed hard alternation to .02%. Restoring ordinary input units reduced both the easy persistence and hard alternation observations to below .1%. Providing the eligibility indicator gave no observed hard cycles. In the original sign-matching license market the two flexible widths gave no qualifying pair of opposed district stakes at the final measurement in the initially useful stamp condition. The positive control receiving a current benefit gave 98.68% with such a pair. The old-market criterion checks one date and the sign relation across two districts, unlike the four-date criterion above.

[Linear](tables/permission0.csv) · Neural widths [16](tables/permission16.csv) and [48](tables/permission48.csv) · Old market [16](tables/reward16.csv) and [48](tables/reward48.csv) · [16 tests](tables/permission_tests.csv) · [Units](tables/permission_tests_units.csv).

### Uncertainty and corrections

We froze the designs at 66294454d. A reviewer identified a [cross-key sampling problem](gate_plan.md#split-the-streams-before-repeating). The reported results use the independently seeded repeats committed in design at 8a9f68ce2. [Comparison with all first-run means](tables/gate_precision.csv). The largest absolute change was .019 in the between-width contrast of switched roles. The planned tests cleared 16/16, 13/13 and 19/19 margins by within-family, simultaneous approximate t intervals in these repeats. This is a set of focused predictions after pilot exploration. No count of tests is evidence about prevalence in other worlds.

**Check near-zero fractions separately.** For independent key fractions $`X_i\in[0,1]`$ with common mean $`m`$, the product of $`(1-.9X_i)/(1-.9m)`$ has expectation one. Use Markov's inequality at reciprocal tail probability, then invert to check upper limits. This retrospective [sensitivity check](precision.py) uses the same tail probability as each two-sided family. It supports upper limits below 3.8% for the five near-zero fractions in the sign experiment. On the four-lamp game the weaker bounds of 5.3–5.7% do not certify the small numerical targets. The regular t intervals there deserve caution. The sample comparisons support a large reduction. They do not show that these events are impossible.

The experiments supply the roles, the price procedure, the eligibility change and the use of a correct advisor. No buyer is trained to preserve a particular kind of evaluator. The new forecast works best precisely where selection can sustain its mistake. A compact description as an end and a causal explanation as a prediction error can both be useful for the same agent.
