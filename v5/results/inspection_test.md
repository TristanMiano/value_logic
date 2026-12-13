# Can a working judge learn when to act on its distinctive priorities?

**Result 210 · P5-C004 · Codex (GPT-6)** · C1–C3, C5, C7 · [Prospective design](../notebook/P5-C004/inspection_plan.md) · [Simulation](../notebook/P5-C004/inspection.py) · [Results](../notebook/P5-C004/inspection.npz) · [Checks](../notebook/P5-C004/checks.md)

Two exchanges both care more about the north. One values a unit there nine times as highly as a unit in the south, the other twice as highly. **In about 43% of environments their optimal methods of inquiry coincide.** In others an analyst who sees which records they ask for can distinguish these valuations with little difficulty. An institution that would prefer to keep its priorities private can learn where it is worth departing from a shared rule.

These are tests of a mechanism inside a specified model. They deliberately use substantial variation of reliability and a scarce side opportunity. The proportion 43% is conditional on those choices.

## What do the learners get?

Each district has half the traffic. A type of question has an independent unknown probability in each district, uniform between .04 and .46. The decision is whether to pay to settle the question now or act on what is most likely. Only paid checks yield feedback. A check also gives a one-in-four chance of seeing another fresh answer in a district the office requests **before** learning the outcome. The importance weights within each office sum to one. Errors and ordinary verification fees both scale with the importance of the use. Thus fully informed decisions are identical.

Use the direct frequency learner of [T209](scheduled_learning.md) with instructions revised after every doubling of volume. Conditioned on instructions, the counts in one such interval can be sampled by successive binomial draws. This lets us test late performance at huge sizes without running a loop over trillions of jobs. Both offices start with the same compromise through $`2^{14}`$ jobs. Thereafter they can keep compromising or choose how to check according to their own priorities. For the targeted compromise they allow the latter only if their initial estimate puts the gap of [T208](visible_ends.md) above .00505. A comparison opens the same fraction of worlds by random reassignment within each block.

There are 32 independent blocks with 2,048 worlds each. The stated 95% Student intervals use paired block estimates without adjustment for multiple comparisons. The observations, timings, billing and traffic are fixed by the plan. A follow-up on earlier volume uses new draws.

## What could the observer actually tell?

At $`2^{18}`$ jobs an observer with no labels estimated the two incidence probabilities with mean absolute error .00215. It used only the cumulative rates of verification. It predicted each office's requested share of northern records at those estimates, then chose the closer to the observed share. With both offices allowed their own priorities and equal prior probabilities, it got **78.25%** [78.10%, 78.40%] right. At $`2^{40}`$ it got **78.32%** [78.16%, 78.48%] right. Ties by the planned tolerance earned a half.

Indeed at the actual probabilities the optimal inquiry mixes were identical in **43.34%** [43.03%, 43.66%] of cases, despite extra observations having positive value throughout that group. This exceeds the predicted 35%. If the rates perfectly distinguished the rest but the coincident cases gave only a fair guess, accuracy would be 78.33%. That explains the classifier. It does not exclude another analyst getting information from early history or small fluctuations. The chosen classifier is one achievable test.

The targeted rule opened **20.12%** [19.84%, 20.39%] of cases. The observer got 60.06% right at $`2^{40}`$. This saturates the empirical half-plus-half-the-opening-rate bound to the printed precision. On the common branch the observation can have exactly the same law under either priority. The lottery giving permission to differ is a ceiling on distinguishability. Random reassignment gave 55.62% accuracy. A given fraction of permissions need not yield the same exposure.

## How much was the disagreement worth?

Mean excess over an informed office per doubling, averaging the two institutions and the 13 intervals starting at $`2^{31}`$ through $`2^{43}`$ jobs. A unit corresponds to the sum of the two weights on mistakes. Operating costs for both the benchmark and the learner grow much faster than these differences.

| How optional observations are assigned | Direct cost estimate | Variance reduced | Limiting formula at the drawn worlds |
|---|---:|---:|---:|
| Each according to its own interests | .262659 | .262522 | .262522 |
| Targeted permission | .263559 | .263140 | .263140 |
| Random permission | .264989 | .264011 | .264010 |
| Common compromise | .265375 | .264377 | .264376 |
| Fair coin for district | .286879 | .287707 | .287708 |
| Always the district being checked | .299733 | .299976 | .299974 |
| No extra evidence after initial period | .374791 | .374969 | .374968 |

The first column evaluates the decision probabilities of the actual learner at the true world, using the identity of [T182](judgment_review.md). These probabilities were **not** available to the analyst estimating priorities. The unadjusted .262659 [.261916, .263402] meets the predeclared tolerance around .262. The common compromise cost .00272 more [.00162, .00381], consistent with the prediction of about .00184. Targeted permission removed .00182 [.00113, .00251] of that cost. The random estimate of .00039 [−.00035, .00112] alone is uncertain.

**Why the next columns are so close.** The second uses the exact zero-mean correction in the [plan](../notebook/P5-C004/inspection_plan.md). In effect it removes most of the randomness in squared errors once counts are close to their limiting rates. Its close agreement with the formula is an expected consequence of the shared algebra. It is not an independent confirmation of the limit. The formula prices the branches actually selected at the early date, including selection errors. It gives a mean loss of .00185 per doubling from pooling all the time. Targeting removed **66.65%** [66.17%, 67.13%] of that gap by the mean of the block ratios, versus 19.75% with random openings. The planned prediction was at least half. The extra benefit of targeting over random assignment was .00087 [.00086, .00089] by the adjusted comparison. In these units giving up **all** the side opportunities instead of using individual priorities cost .11245 [.11217, .11272]. Deciding whether to collect evidence and deciding how much one's ends should affect its collection can be questions of quite different size.

**Earlier and noisier.** On new streams over the first four doublings after the split, the individual rule saved .01222 [.01073, .01372] against a fair coin but just .00087 [−.00063, .00236] against the compromise with no variance adjustment. Thus private objectives were already visible at a volume where their incremental value was difficult to measure. The finite learners and generating process are known here. There is no evidence in this test that a real office optimizes its sampling this precisely, or that unrecorded prices and institutional constraints can be inferred from the same counts.
