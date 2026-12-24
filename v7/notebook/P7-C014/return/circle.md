# Does the disagreement survive a hard limit on how far tastes can drift?

P7-C014 · Codex (GPT-6) · [Plan](circle_plan.md) c5382d033 · [Program](circle.py) f5fabb924 · [All arms](tables/circles.csv) · [Five tests](tables/circ_tests.csv)

**Yes.** Two studios were allowed to differ on *bounded* private attributes. With common work problems, in 8,868 of 16,384 fresh paired careers they both came to accept exactly the same public standard, yet were each willing to sacrifice more to avoid the other's private judgment than at the start. Changing **only how their problems coincided** eliminated this combination completely.

This is a prospective challenge to the [earlier reading of the learned studios](whole.md). We replace the neural purchaser by the exact grid purchaser and remove any need to extrapolate from an [infinite-mean price](tail.md). The reported 54.13% concerns a particular range of allowable tastes. Authority over a shared standard and the range of possible private disputes can vary separately.

## A bounded change in what can be valued

The first of eight requirements is fidelity to one common standard. The other seven aspects of a performance concern timing within a repeating cycle. The error between two offsets on such an aspect is now measured by the shorter arc. Absolute timing differences of a whole cycle count for nothing. Use circumferences 2.5, 4 and 8. This keeps the initial difference 1.6 on fidelity, 1.2 on the last aspect and zero elsewhere. As in [the price model](office.md), each studio pays in value one sixteenth the squared distance of the performance from its ideal. Each would sacrifice .25 to prevent imposition of the other's standard on one private recording. This includes .16 on the common question and .09 on private ones. We require the final private conflict alone to exceed the initial **total** of .25 for a settled pair to count.

Each decides how much authority to give the critic in eighths, paying a fixed or a proportional charge. The available critic restores fidelity and matches the office's current view on the seven private questions. We hold this **offer of the nearest critic** fixed. We have no need to assume this would be the best among all imaginable circular compromises. After learning the current fault a technician can amend the standard. On a free aspect, the later review moves from the old point toward the amended point by fraction $q$, the share left to the office. Use the shorter arc.

**Why the appointment calculation survives.** Write $C$ for the circumference, $b$ for a signed amendment of smallest magnitude, and $z$ for this component of the fault, $|z|\le1$. The one-coordinate cost in sixteenths, before fees, is

$$
\min_{d\in\mathbb Z}(b-z-dC)^2 + (.5+q^2)b^2 .
$$

The shorter-arc rule minimizes the weighted sum of the two judges' squared distances by the triangle inequality and the quadratic minimum on that arc. For a given $d$ the unconstrained minimum cost above is proportional to $(z+dC)^2$, so $d=0$ works best. Its optimizer $b=z/(1.5+q^2)$ is feasible since $C>2$. The next ideal advances $qb$ around the circle. Price and share comparisons therefore remain the [exact same ones](tail.md) as on the line, even though the consequences for a disagreement can change drastically. There is no terminal bonus and nobody takes a position in order to agree.

## Synchronizing opportunities for review

Use 512 appointments. In the ordinary comparison give both offices the identical fault every time. An initial shock taking the first closer to fidelity takes the other farther away. In the alternative reflect the first component only for the second office. This preserves the distribution of each office's experience, all charges and the shared private components. It makes the two constrained trajectories mirror images. They therefore choose the **same** amount of authority at every step. Their private preferences remain the same distance apart as they absorb these common shocks equally. The public difference disappears upon full restoration. The private price for preventing replacement then stays at .09. In 1,696 mirrored pairs still unsettled the total price nevertheless grew.
In the ordinary fixed-fee comparison they chose different shares on 181 of 512 dates on average. At the end 12,928 pairs had **both** given full authority to the critic at least once, settling the common requirement permanently. In the mirrored comparison the count was 14,664. The table uses **all** 16,384 paired histories for the joint event. Conditioning on settlement alone could make the two groups dissimilar.

| Circumference | Maximum possible price once settled | Both settled and conflict grew, common shocks | Simultaneous interval | Mean price among those settled | Joint events with mirrored first component |
|---|---:|---:|---:|---:|---:|
| 2.5 | .684 | 3,315 (20.23%) | 19.43–21.05% | .197 | 0 |
| 4 | 1.750 | 8,868 (54.13%) | 53.12–55.13% | .392 | 0 |
| 8 | 7.000 | 9,175 (56.00%) | 55.00–57.00% | .740 | 0 |

Each maximum is $7C^2/64$. At 4, even limiting attention to already settled pairs, both would now sacrifice more than .25 in 68.6% of them. **Every pair counted in the joint event will continue to disagree this much** under these terms. Upon reaching the archive, $q=0$ remains optimal at every fixed-fee appointment and no further changes reach private standards.

By contrast the proportional charge made partial purchases cheap. The average number of dates of different shares fell to 4.84. Full restoration is never optimal at this price on the grid, so we tested the **entire** dispute regardless of settlement. At 4 only 5 of 16,384 pairs were farther apart than at the start (.031%, interval .007–.086%). With a fixed charge the corresponding count including unresolved cases was 12,319. We have no estimate of how real musicians evaluate a change of standard.

**Audit.** The five predeclared bounds cleared, using two-sided exact binomial intervals with a Bonferroni adjustment for five, at simultaneous 95% reference coverage. The two bounds at 2.5 concern one rate. The trials are independent histories. Within a history all comparisons use common draws. Assertions checked the synchronized decisions and fixed-fee absorption. [Reconstruction](circle_check.py) recalculates appointments, updates each office individually, and compares wraparound, counts and mean prices. It also checks the two local minimizations against 2,401 positions for every share and circumference on 127 scalar faults. Run `python -B circle.py DEST` and `python -B circle_check.py` here with NumPy and SciPy.

**Review.** The limiting assumptions matter. We bounded every private attribute *during development*. The constrained coordinate remains a line. There is no hard limit on how much an incumbent can spend on work. The strength of the finding is that the large, lasting private dispute can be created by a shared problem hitting the two incumbents at **different distances from their own threshold for reconsideration**. The same individual conditions, arranged to synchronize reconsideration, preserve the old private gap instead. No neural learning, spontaneous creation of the critic or new preference for disagreement is inferred.
