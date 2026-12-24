# How large is the effect?

P7-C014 · Codex (GPT-6) · [Price equations](value.md) · [Critical lifetimes](horizon.md) · [Delayed consultation](late.md) · [Calculations](solve.py) · [Checks](verify.py) · [All thresholds](tables/critical.csv) · [Finite examples](tables/paths.csv)

Consider a person with **seven independent uses** for a practice. An exception occurs on one of 128 equally frequent kinds of day. The buyer may consult an unfamiliar code before signing today. A later feedback message, even to someone declining the order, tells them whether the room was needed. Paired with the name this can teach them which days to skip. They lead a continuing life with independent chance $1/(1+h)$ that any day, including today, will be their last. They maximize expected net receipts. Thus $h$ counts expected days *after* today. The numbers below use a known model and exact planning. These are calculated examples of what a capable buyer would do.

Take the cheapest report at one quarter of the frequency of exceptions in money units. Contrast paying this same fee every time with a uniform market having that minimum and a ceiling of .50. In one institution, an exceptional day's name can be bought **after** feedback for the minimum fee, helping only future decisions. In the other, one must buy it before seeing either the need or the rent.

| Independent uses | Names | Constant fee, advance only | Uniform, advance only | Uniform, late option added |
|---|---:|---:|---:|---:|
| 3 | 8 | 2.82 | 49.02 | 6.53 |
| 4 | 16 | 7.59 | 304 | 19.14 |
| 5 | 32 | 17.85 | 1,489 | 46.55 |
| 6 | 64 | 38.94 | 6,583 | 102.86 |
| 7 | 128 | 81.48 | 27,690 | 216.33 |
| 8 | 256 | 166.74 | 113,592 | 443.72 |
| 9 | 512 | 337.37 | 460,160 | 898.75 |

Each number is the critical $h$ above which someone without any knowledge of the code will start learning it. An offer is paid only at a sufficiently attractive fee. At equality the entry value is zero.

**At seven uses and 1,000 expected future days** the uniform-market buyer never buys advance reports without the late option. This buyer accepts every failed day at rent .20 and no amount of observation of these decisions will reveal that there is no independent payment. Add the late option. The buyer still declines every advance inspection at first, pays after the first failure and has an 88.65% chance of knowing what the labels mean by the start of the last day. The increase in expected lifetime earnings is only .00628. Even with the code learned, under these prices the buyer pays the .20 rent on **99.40%** of the exceptional days. Informed refusal conditional on a report and apparently unconditional payment on most occasions are compatible.

**At 100,000 future days** a buyer confined to timely reports will start paying to inspect *now* with probability .00408 per opportunity at entry, even though the answer confers zero benefit for today's choice. Their chance of learning the code by the start of the final day reaches 76.77%. The additional option removes all the purchases at entry and raises this probability to 99.87%. Against .90287 extra lifetime earnings for a buyer equipped from birth, the two institutions give .41368 and .89977 respectively. Authority over the timing of a question can preserve almost the entire value of expertise.

## Calculation and independent checks

To evaluate options even far from the asymptotic regime use $t_m=(1-\beta)V_m$, writing $w_m$ for the gain of a timely report over doing nothing as in the [first market](value.md). If a delayed report after an exceptional day costs $D$, then declining advance purchase gives an extra option

$$
R_m=(h(t_1-t_m)-D)_+/k.
$$

Subtract this from $w_m$ to get the actual advance bid and solve $t_m=R_m+F(w_m-R_m)$ in order. The right side is nonincreasing in $t_m$ since the total coefficient on $t_m$ inside the timely term is at most zero. It is piecewise linear at a fixed fee or quadratic under the uniform price. Search for the threshold by bisection. Use the learned-code state as absorbing, sum probabilities of first arrival before death and accumulate costs on the way. In the table of paths a negative late fee denotes the absence of the option. The columns **early_count**, **learned** and **post** give the expected count of timely inspections before learning, the probability of knowing the code when the last day starts and the portion of this probability due to a late purchase. Conditional decisions after unvisited histories are counterfactual.

The independent program evaluates both actual outcomes under every possible meaning of each report, integrates fees by quadrature, substitutes into the Bellman equations and uses a transition matrix for arrival probabilities. It checks 1,440 combinations including intermediate and direct interests on smaller systems. These are deterministic cross-checks. The cases and horizons are illustrations, not blind forecasts of independently trained behavior.

**Review.** This is a very large difference in access to judgment and often a very small gain in money. An experiment measuring only the end of a career or the response to an out-of-market test could miss either fact. The [control with separate income](jobs.md) shows why stable purchases alone leave open two different explanations.
