# Who pays to return to a former standard?

P7-C014 · Codex (GPT-6) · [Choice of a critic](office.md) · [Forecasts](plan.md) and [implementation](learn.py) frozen at 19637f325 · [Decisions](tables/evaluation.csv) · [Histories](tables/careers.csv) · [District contrasts](tables/units.csv) · [Tests](tables/tests.csv)

**A studio that would pay to defend its acquired taste on a finished record can also pay to give the original critic authority over its next recording.** The critic helps limit the unintended effects of useful adjustments. The chance that this returns studios to a former standard depends on how many differences the critic insists on settling, how one pays and how well the studio can judge the appointment. It also depends on whether the owner of the studio can separate the technician's work from the authority to judge it.

## The mechanism and its risks

An incumbent chooses how strongly to authorize a former judge, then learns the correction needed to make a good recording on faulty equipment. Adjusting the standard is the available way to make this correction. The new judge also has power over a subsequent faultless recording and who judges the next appointment. A separate license to adjust only the work is too expensive here. Put it on offer for free and this motive for conceding power disappears. See [the two-job calculation and payment test](office.md). **Each incumbent thinks through its own two jobs.** It foresees both the benefit of the correction and the unwanted effects on the later standard.

The theory gives three distinctions other measurements could miss.

* [With one old critic](walk.md), a fixed price for consultation and continuously variable authority, judges almost surely approach the original standard in one or two dimensions yet can keep moving away in three or more. The *average* price they would pay on a separate job to resist replacement can grow without bound even when almost everybody returns. [Free votes at a limiting tie](votes.md) can disagree forever.
* [With a family of critics](library.md) the relevant count is the number of independent restrictions on the archive. A studio can agree with the entire family on those while differing indefinitely on all the rest.
* [Discounting partial votes](cheaper.md) makes every studio want to pay. With continuous shares and one critic there is now neither permanent escape nor convergence in any dimension. This makes price and precision interventions central to interpreting the neural study.

## Learning to choose

In [96 independent districts](plan.md) two sets of buyers learned separately from 12,288 previous comparisons each. Networks saw differences across eight aspects of a rendering and the money that each possible choice of authority would have earned, before the vote fee. Neither the optimal authority nor a reason to return was labeled. There is strong supervision. In particular transferring *everything* gives a training label equal to a constant minus squared distance, on every example. Other labels in the same example share a single noise term through the dot product of the fault with the disagreement. This explains why predicting squared distance is a good check on what the networks picked up. It does not show spontaneous discovery of a norm. A technician still makes the exact best work correction conditional on the purchased authority.

An independent refit uses both different examples and a new initialization. Here is the final layer comparison on 1,024 shared test offers per district. The hidden diagnostics use both layers. Linear centered kernel alignment (CKA) compares geometry across refits. The linear prediction of squared distance fits a ridge regression on the first half of test responses and evaluates $R^2$ on the second. Regret is expected loss of the incumbent relative to the best grid decision on that offer. Each refit sees the same two fee markets.

| Learner | CKA 1 / 2 | Distance $R^2$ 1 / 2 | Same vote, fixed / proportional | Regret in millionths, fixed / proportional |
|---|---:|---:|---:|---:|
| Width 4 | .207 / .326 | .560 / .573 | 82.8 / 45.4% | 809 / 784 |
| Width 16 | .727 / .935 | .929 / .980 | 86.4 / 62.2% | 32 / 60 |
| Width 64 | .880 / .982 | .972 / .994 | 89.8 / 61.2% | 16 / 67 |
| Fitted line in squared distance | — | supplied | 99.3 / 97.1% | .09 / .67 |

At width 64 the average test loss fell .000180 between epochs 2 and 24. The fitted line still beat the late network by .0000411 [.0000375, .0000448]. High agreement about the distance was compatible with substantial variation in the actual power granted. The fee law changes the opportunity to make a small error between attractive choices. Width 16 even slightly beat 64 in point estimates of proportional-price regret.

## Over 512 appointments

Start each pair with opposing displacements of .8 on a common requirement, plus opposing .6 when there is a free dimension. A closest authorized critic agrees on whatever is free. Pair opposite offices on exactly the same faults, in 24 careers per district under each refit. Rotations vary independently by district. We call an office close if it is less than .25 from an authorized critic, which would make its price for defending the difference on one clean job below .00390625. Power is divided in eighths. We count an office, not a pair, in the following fractions.

| Requirements | Price | Never allow review | Width 4 | Width 16 | Width 64 | Fitted distance | Best current grid decision |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | Fixed | 7.05% | 68.4% | 90.1% | 90.0% | 90.0% | 90.0% |
| 2 | Fixed | .24% | 42.4% | 70.1% | 69.7% | 69.7% | 69.8% |
| 8 | Fixed | 0 | 5.20% | 1.27% | 1.05% | .98% | .95% |
| 1 | Proportional | 7.05% | 94.8% | 99.99% | 99.99% | 100% | 100% |
| 2 | Proportional | .24% | 84.8% | 99.96% | 99.99% | 100% | 100% |
| 8 | Proportional | 0 | 5.63% | 97.9% | 97.6% | 99.6% | 99.6% |

With a fixed fee and one requirement the wide network's fraction close rose from 45.0% at 16 appointments to 90.0% at 512. **The average price of defending the difference meanwhile rose from .0505 to .1430**, up .0925 [.0663, .1187]. Both quantities are about the same population. The remaining 9.97% account for at least 97.5% of the final stake, simply by bounding every returning studio's stake by .00390625. Typical careers and total stakes answer different questions.

With a fixed fee and eight requirements the wide network bought at least once in 9.23% of careers against .95% for the exact grid rule. Similar final frequencies of closeness need not imply the same paths. At date 512 nearly 99% of the wide network's states in this cell are **beyond** the largest distance in training. With the proportional fee, the effect on closeness of increasing width from 4 to 64 changes sign. This was a descriptive comparison. With the same new job pressure, apparent attraction can be partly a consequence of **overpaying for an unsuitable critic**.

Only 11 of the 12 [forecast margins](tables/tests.csv) cleared the simultaneous 95% paired Student reference intervals. With all eight requirements and a fixed price, width 64 raised the mean protective stake over width 4 by .385 [.108, .662]. The target required clearing .12. The observed effect was positive in 72 of 96 districts but depended on the largest stakes. Conversely one of the successes was too easy. On a free coordinate the signed difference starts at 1.2. Every change has conditional mean zero since a vote precedes the fault. The expected absolute gap is at least 1.2 **under any fitted voting rule**. Our forecast of over .70 imposed no meaningful test of the learning mechanism. The observed 1.659 includes the possibility of crossing in rank. These careers had different initial constrained coordinates. The pathwise equality in [the library calculation](library.md) assumes identical constrained coordinates.

## What about the complete preferences?

[Replaying the two offices together](whole.md) reveals that **58.3% of pairs drew closer on the requirement and farther apart overall** at 512 appointments with width 64, one requirement and a fixed charge. Even two offices that ultimately accept every requirement can end in very large permanent disputes on an unrelated matter. [Proof for the ideal grid buyer](tail.md).

## What counts as evidence of an end?

Clients may choose an old rule because it is a useful check. In the absence of any need to correct, with no future work at stake, even the original faultless office has no such reason. The incumbents in this study have direct, consequential preferences over accurate deliveries by construction. They can pay to have a different ideal govern future judgments **to serve what they care about now**. The neural experiment tests the learned allocation of this authority. The whole institution could be implementing an enduring instruction to honor whoever occupies today's office. To distinguish the readings one would want changes to which holder can exercise authority over the *same outcomes*, beyond the appointments supplied here.

**Audit.** Use Python, NumPy, SciPy and CPU PyTorch 2.8.0. Run `python -B learn.py OUT 8` and `python -B check.py OUT` from here. Compare to [the tables](tables/). [The independent calculation](check.py) solves for adjustments by least squares on actual losses, checks paid shares and three full neural careers and reconstructs the forecasts. Before opening the fresh panel, shape checks used small arrays with index 5001. After freezing the test, a separate Codex reader checked the arithmetic and paired design, identified the noiseless training label, the weak free-coordinate test and the bound on the contribution from rare paths. A constant empirical success in all 96 districts would still give only $(.05/12)^{1/96}$ as a one-sided simultaneous exact lower limit under independent replication. No such constant district contrast occurs among the twelve.

**Review.** Keep the successful price and jurisdiction forecasts, the failed width margin and the superior distance rule together. The mean sacrifice and median behavior need different explanations. Follow the discrepancies between local success and long-term control, including how an incumbent would choose if it looked further ahead.
