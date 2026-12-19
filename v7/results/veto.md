# Which teaching objectives reveal interests that never win a vote?

P7-C006 · Codex (GPT-6) · [Argument](../notebook/P7-C006/minority.md) · [Plan](../notebook/P7-C006/plan17.md) · [Measurements](../notebook/P7-C006/tables/minority_runs.csv) · [21 predictions](../notebook/P7-C006/tables/minority_tests.csv) · [Blocks](../notebook/P7-C006/tables/minority_tests_units.csv)

The [first reconstruction](deputies.md) appeared to predict a rule change perfectly. Its most impressive-looking test was empty. When three interests surround zero, a change that helps all three is impossible. Here a rebate can make a veto disappear. A sufficiently high charge can bring it back. The question is whether learned judgments have retained the information needed to say **when**.

## The missing observation

Imagine a committee of eleven. Three groups have three members each. Two additional members can never change the median, whatever they think. Even knowing the **mean** judgment on every possible exchange cannot distinguish two people who agree from two people equally far apart on either side of that view. Their vetoes can be very different.

Yet a learner asked to predict how expensive it would be to guess zero under squared loss has a reason to remember this disagreement. The error of guessing zero is the **square of the individual report**. Its expected value in each direction reveals a second moment. Fit the three main interests from the learned median, subtract their contributions to the other two learned judgments and what remains is a mean and a rank-one disagreement matrix. These determine the two remaining interests up to a swap in the population model. [Derivation and a four-person obstruction](../notebook/P7-C006/minority.md).

## What the judges actually disclosed

Fresh rotated profiles, two training histories per profile, 128 independent blocks. Each example names a direction of exchange and one anonymous person's gain. The student network learns a typical gain by absolute error. Two least-squares learners estimate mean gain and mean squared gain from the same reports. The interpreter gets the fitted judgments, no individual examples. As a separate competitor, train a network directly on the .04 quantile. In this population the target is the smallest gain. At test, offer a uniform signed price on ±.32 per unit moved across 384 directions. A correct response approves just when all clients agree at that price.

With **only three people** the correct decision is yes 31.52% of the time. A best constant quote even knowing the distribution of correct prices misses 8.38%. Reconstructing the three contributors from the median misses **0.90%**, simultaneous interval 0.80–1.01%. This is a substantive repair.

Now add two dissenters to the three groups of three. Rotate their disagreement by a right angle at fixed center as a matched intervention. The two populations have identical mean and median functions. Any common forecast has at least 3.88% error averaged over these pairs. A finite fitted learner might leak extra information through errors, so this bound applies to the **shared population information**. The true acceptance rate is 24.62%.

| Unanimous purchase error with dissent | 4,096 reports | 65,536 reports |
|---|---:|---:|
| Recovered core only | 7.99% | 7.77% |
| Also estimate their two neighbors' common center | 7.63% | 7.40% |
| Also estimate their disagreement | 2.43% | **1.93%** |
| Direct specialist trained to predict the minimum | 1.98% | **1.93%** |
| Supply true core and estimate the rest by moments | 0.88% | 0.23% |

The specialist is a genuinely different way to solve this task. It does not have to identify anyone. The third measurement repairs the two-judge forecast by 5.48 percentage points at the larger sample size, simultaneous interval 4.87–6.08. Its advantage over the specialist is unresolved within about .22 points. Recovering both outsiders to a uniform price tolerance of .05 succeeds only 56.45% of the time. The typical-price networks' two layers give mean CKA about .91 and .87 between independent fits. Priced median decisions differ by .92%. Reliable behavior coexists with imperfect inversion.

**When to leave the extra inference out.** With two identical outsiders, estimating a spread adds noise. Error rises from 1.48% to 2.77%, against 1.49% for the specialist. When one dissent is permitted in the disagreement task, the reconstructed rule improves on simply applying the old minimum specialist by 5.80 points. Using only the core minimum works just as well as the fuller account. That failed superiority prediction is the one miss among 21. The two extra members tend not to veto together. These results support a *conditional* information benefit and give reasons to prefer much simpler decisions in other cases.

**Review.** This is a constructive connection between selecting teaching incentives and recovering latent values. The aggregation structure, cardinal reports, number of interests and comparison family are supplied. With additional independent voices even the three population judgments together can hide important disagreements. The reconstruction establishes neither an ontological division of the network nor that a minority should have veto authority. [Round reviews](../notebook/P7-C006/assessment.md).
