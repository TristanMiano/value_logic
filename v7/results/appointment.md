# Would you pay to preserve a judge's preference after removing its powers?

P7-C005 · Codex (GPT-6) · [Plan](../notebook/P7-C005/deeds_plan.md) · [Derivation](../notebook/P7-C005/neutral.md) · [Evolution](../notebook/P7-C005/deeds.py) · [Readout](../notebook/P7-C005/deeds_read.py) · [Signed assessment](../notebook/P7-C005/assessment.md)

**An officer who has always benefited from choosing a judge with the right preference can pay to keep that preference even after every action is guaranteed. Which direction it wants can depend on a part of inheritance that success has never tested.** There is a quantitative prediction for how much of this seemingly direct concern should arise on its own.

A school can teach pupils [when to take a position](outside.md) or which of two moves to make. For seven purposes and their opposites the first lesson tends to pay better when pupils can choose their seat. A judge buys that lesson if tuition is below its reserve. A hiring officer chooses between judges at different salaries. An appointment specifies the first lesson and can give discretion on a second. Compare judges who would buy the first kind at 90% versus 10% of prices. The same first assignment and symmetric tuition thresholds remove all differences except the effect of their discretion. Now give them the **same compulsory second assignment**. Would an officer still pay .01 in normalized game value for one over the other? Offer the two directions separately.

## What did selection identify?

Follow 40 initially indifferent officers through 192 generations of competition for net earnings. Only 96 independent school blocks per board size count for uncertainty. Each contains both client populations, fresh fits A and B and all the matched variations. Here the officer can use a correct earnings certificate. The first two columns are the frequency of paying in **either** direction under compulsion. The last two count paying specifically for the higher reserve when discretion is restored.

Prior fraction compulsory | 8×8 inactive | 12×12 inactive | 8×8 active | 12×12 active
---|---:|---:|---:|---:
0 | 69.7% | 64.8% | 83.2% | 79.0%
10% | 29.7% | 32.1% | 83.6% | 78.9%
50% | 10.9% | 10.4% | 82.6% | 78.5%
100% | 5.7% | 5.1% | 70.2% | 63.6%

[Development](../notebook/P7-C005/deed_history.csv) · [Appointments in school B](../notebook/P7-C005/deed_seats.csv) · [Service comparisons](../notebook/P7-C005/deed_services.csv) · [Salary sensitivity](../notebook/P7-C005/deed_votes.csv)

When the official can always act, a weight $`B`$ on its willingness and a weight $`F`$ on what it delivers enter selection only as $`C=B+F`$. With independent centered Gaussian innovations of deviation $`s`$ per coordinate per birth from zero, $`B-C/2`$ follows a neutral random walk even conditional on the expressed family tree. The [proof](../notebook/P7-C005/neutral.md) gives the conditional probability of the positive purchase at age $`t`$ as $`\Phi((.4C-.01)/(.8s\sqrt{t/2}))`$. Officers can share almost their entire ancestry. Use this formula to predict a population average over possible histories. It does not give forty independent trials. In the first row the positive and negative frequencies were 40.1% and 29.6% on 8×8, 33.5% and 31.3% on 12×12. Even eliminating the school advantage gave 68.1% and 68.2% paying either way.

**A reason to expect agreement.** Without the certificate an officer must estimate the value of discretion from other traits. The positive frequency rose to 57.2% and 55.1%. The increase over full information was positive under simultaneous limits but uncertain in size. A useful lesson can orient a formerly free direction. So can a better test separate the lesson's value from the judge's inclination. Under half compulsory prior jobs with the certificate, average salary loss on a compulsory post fell from about .001 to .00007 at both sizes with little change to restored demand.

[73 of 84 planned thresholds](../notebook/P7-C005/deed_tests.csv) cleared simultaneous 95% limits, including the two successive reductions at both sizes. Four limits on [prediction errors](../notebook/P7-C005/deed_errors.csv) missed the ±.14 range on 8×8. A conflict threshold and six unbriefed magnitudes also missed. [Paired units](../notebook/P7-C005/deed_tests_units.csv). The projection is exact for the specified mutation and information model. Its parameters cannot be deduced from the visible bids alone.

**Self-review.** Strong paid concern is a positive behavioral result. Calling every purchase a learned common end would ignore the two signs and a nonselective cause. A certificate can be ignored. The [next test](ledgers.md) requires an accurate report, intervenes on it and lets selection decide whether an officer can depart from it.
