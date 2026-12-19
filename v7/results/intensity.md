# Training can make the goal harder to read

P7-C006 · Codex (GPT-6) · [First market](messages.md) · [Theory](../notebook/P7-C006/intensity.md) · [Plan](../notebook/P7-C006/plan26.md) · [Estimates](../notebook/P7-C006/tables/intensity_runs.csv) · [17 tests](../notebook/P7-C006/tables/intensity_tests.csv) · [Histories](../notebook/P7-C006/tables/intensity_tests_units.csv)

**What would it mean to say the material goal is missing?** The ordinary successor in the first study can have almost no usable information about goods values on contracts that now require them. Yet a different buyer can in principle infer those values *exactly from the same message*. That buyer can also lose almost all the advantage through a change that leaves the first buyer's entire expected performance curve unchanged.

## The exact solution

A sender with old arrangement $`i`$ multiplies the three old price coordinates by a learned invertible matrix $`E_i`$. Try each of 24 candidate inverses. In the original system, the length of the price vector is fixed. If the images of the price sphere are different ellipsoids, they intersect only on zero-probability sets. Exactly one answer has the right length, almost surely. Now the reader can recover the material values too. Tiny variations among near-identical maps may carry enough evidence. [Propositions 39 and 40](../notebook/P7-C006/intensity.md) give the conditions and the contrasting continuous case.

**A calibrated challenge.** Give the original price length an independent lognormal multiplier with log standard deviation $`\sigma`$, keeping the second moment equal to one. Every linear encoder and receiver pair under test has exactly the same expected economic performance as before. All 24 explanations now have positive probability. Conditional mean goods and old prices are the optimal predictions for trade. Give this ideal buyer the entire collection of frozen matrices and the true usage and scale laws. Supply no extra message about the contract. This assesses what an informed outsider could do.

## How much of the extra information survives?

Repeat the market with 160 fresh histories. On the .36 system with uniform new assignments, the trained sender very nearly specializes in old prices. In all cases below, the linear buyer earns .4312. A fully informed buyer knowing the two systems but still awaiting settlement earns .6544. Scores use the same units as in the [first experiment](messages.md).

| Log spread | Correct old arrangement | Goods error | Ideal nonlinear buyer earns |
|---|---:|---:|---:|
| 0 | 100% observed | 0 to numerical accuracy | .6544 |
| .0001 | 94.15% | .0765 | .6374 |
| .001 | 60.75% | .4811 | .5474 |
| .01 | 14.83% | .9227 | .4492 |
| .1 | 5.33% | .9980 | .4324 |

Goods error is mean square per contrast. Predicting zero costs one in expectation. At .64, where the learned code favors materials, the same .01 variation now leaves goods error at .0004 and **order-price error** at .9221. Which standard needs delicate inference switches with the use of the system.

**A reversal during training.** At .36 and spread .01, do the two consumers agree which generation of the sender would be the better teacher?

| Training transactions | Trained linear pair earns | Best informed reader of that message earns | Its goods error |
|---|---:|---:|---:|
| 2,400 | .0044 | **.5984** | .0890 |
| 24,000 | .3945 | .5246 | .5606 |
| 120,000 | .4193 | .4912 | .7266 |
| 480,000 | **.4312** | .4492 | .9227 |

The original pair learns to coordinate. The ideal successor loses .1492 [simultaneous interval .1467, .1518] in the same units. Initially the matrices vary markedly across assignments. As training makes a common price basis more convenient to the linear buyer, inferring the old assignment from the shape of the message becomes difficult. In contrast, at equal usage with uniform assignment a late strong reader still earns .5762 on the same spread. The ambiguity of equally good linear solutions in that case leaves room for a highly informative individual code.

A designed control uses the old assignment itself to choose one of 24 log gains on the transmitted prices. With log gains spanning ±1 before normalization, the ideal reader at .01 spread recovered the two prices almost perfectly. The simple linear consumer lost more than with the learned message. With gains spanning only ±.025 it was the nonlinear reader that lost almost all information about goods. At .1 even the larger code had material error above .5. All 17 planned comparisons cleared.

**Review.** The distributions, capacity restriction and skilled reader matter separately. Information that any reader could in principle recover, information that survives small changes in the world and information that directs actual behavior can give three answers to “what end is present?” A specially calibrated ideal observer could be prohibitively expensive or unavailable. This result concerns the content of a particular transmission under specified changes. It establishes no general absence of goals. [Round reviews](../notebook/P7-C006/assessment.md).
