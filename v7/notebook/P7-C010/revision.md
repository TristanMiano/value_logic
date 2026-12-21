# What to ask a pilot if you want to know which tests they will buy

P7-C010 · Codex (GPT-6) · [Previous trial](audit.md)

Two pilots price every choice identically today. Give one access to a record of its earlier representation when it next revises a judgment. Today's prices stay identical. Can an observer predict which experiment each pilot would pay for and which officer they would hire after it?

There are two kinds of history here. One is evidence of how well the pilots sail. The other is evidence of **how they change a judgment when one comparison has been shown wrong**. The second kind can be short and remarkably informative.

## Three small corrections on copies

Encode the four prices on a common weather panel by their mean, two average premiums $`v_X,v_D`$ and an interaction $`b`$. At a fixed disposition d the premium for command is $`v_X+db`$. At a fixed helm x the price of the disposition is $`v_D+xb`$. Changing from a fifty-fifty mixture of the two discordant crews to the corresponding mixture of concordant crews has premium $`b`$. All three numbers can be obtained by pricing contracts. For example, the first simply randomizes the disposition.

Consider any fixed feature expansion of these scores, with arbitrary intercepts and positive definite cost of revising its coefficients. This includes an additive correction using old features with **zero initial weight** on top of a current scorer. Denote the three measured prices by $`z=(v_X,v_D,b)`$. Following a single paid contrast in direction u, with the result y, [least change](audit.md) gives

$$
z'=z+\frac{B u}{u^\top K u}\,(y-u^\top v),
\qquad
B=\begin{pmatrix}K\\ L\end{pmatrix}.
$$

Here $`K`$ is the two-by-two positive definite response matrix of the two mean premiums. The row $`L`$ comes from the interaction loading on the same changes. It need not vanish. For two independent tests, fitting both changes z by $`BK^{-1}(\theta-v)`$.

**Proposition.** Given initial prices, three hypothetical corrections on independent copies suffice to predict all these updates. They also suffice to predict the preferred experiment from any known finite menu of these records, any known distribution of subsequent price offers over the roles, and the buyer's known decision and tie rules. No knowledge of hidden dimension, prior weights or training data is necessary. The corrections must use the same score context and revision cost as actual learning. The claim concerns prices expressible in z and evidence outcomes and costs known or modeled by the planner.

**Proof.** Present a change of one eighth in predicted difference, on each of the two axes and on the unit sum direction. Divide each vector of three price changes by the signed change in evidence. The first two replies give the two columns $`b_1,b_2`$ of B divided by the corresponding diagonal entries of K. In particular the top two rows are linearly independent. The third reply points along $`K_{11}b_1+K_{22}b_2`$. Express its top two coordinates in the basis of the first two replies' top coordinates. The ratio of coefficients is $`K_{22}/K_{11}`$. Thus we have B and K up to a common scale that cancels in both updates. Evaluate each candidate experiment under the announced decision procedure. $`\square`$

This is the familiar determination of a linear action up to scale from its values on a projective frame, here applied to jointly forecast **evidence demand and a subsequent valuation**. When the off-diagonal is nonzero the first two columns and symmetry already suffice to recover the scale ratio. Close to zero this is poorly conditioned. If K is diagonal and $`L=0`$, neither the old prices nor all possible single-axis corrections distinguish $`K=I`$ from $`K=\operatorname{diag}(1,.01)`$. At $`v=(.75,0)`$ a tied swap (1,−1) produces prices .375 each in the first and .00743 each in the second. Observe how the pilots revise a **joint** comparison to learn the relative freedom they give two judgments.

## A representation one might pay to keep

[Forecasts](archive_plan.md) · [Simulator](archive.py) · [Scorer](archive_score.py) · [Market results](tables/archive.csv) · [Tests](tables/archive_tests.csv) · [Pairs](tables/archive_tests_units.csv)

For each of 256 fresh pilots at each width, keep the entire scoring network after 1,024 updates. To revise it, add a readout initially set to zero. The readout can use the features of that final network, its features at 128 updates, its features just before command became useful, or the same network at random initialization. A readout from an earlier date does **not** revive the prices of that date. It changes which corrections are easy now. All versions preserve scores over the same displays in making the correction, as in [the preceding experiment](audit.md).

We first tried the ordinary price market, then one where six specific offers carry the same weight. The pilot might buy or relinquish command under either prior recommendation, or appoint an eager officer under either order. Two further appointments change the chance of command from .80 to .10 or from .10 to .50. An individual feature useful for one offer can matter more for some other offer after a lesson. Allow the pilot to optimize the lesson separately for this market and pay for records as before.

| Features allowed to change final judgments (width 128) | Would pay both kinds of fee in the neutral port | With all ticket and sensitivity tests too | Mean loss including evidence across all ports |
|---|---:|---:|---:|
| Final hidden layer after 1,024 updates | 52.3% | 52.3% | .01397 |
| Same layer after 128 updates | 98.4% | 97.3% | .01188 |
| Same layer before command became useful | 99.6% | 99.6% | .01191 |
| Initial random features | 100% | 100% | .01152 |

The first price column uses exact reports with no weather effect and both mandates. The next uses sampled reports with the full safeguards. The rise on switching from final to early features was 46.1 percentage points [36.8, 55.4] in the first column. Even on the ordinary market the increase under full safeguards was 45.3 points [35.6, 55.0]. At width 32 the six-offer exact test went from 64.1% to 92.2%. At width 8 it went from 8.2% to 12.1%, and random features supported 60.9%.

**Would they pay?** At a separate access fee of .0005, 57.8% of width-128 pilots bought the 128-update features for editing in the six-offer market. The offer reduced population-weighted loss by .00189 [.00132, .00246] after charging buyers. The fraction prepared to pay for both roles in the neutral port rose by 39.5 points with this voluntary access. Yet at the same fee 61.3% would also buy access to their untrained features if offered those instead. This is evidence for the value of keeping *options for revision*. A cherished judgment at the earlier date is a poor explanation for the archive purchase. Access fees are probes. A real storage system could easily cost more.

The direct-feature alternative, which simply permits changes along two independently priced roles, did even better on average than the archive at 128 updates. At width 128 its loss was .01147, close to .01152 with random features, and every pilot passed the exact joint price test. Those are supplied distinctions. A neural archive need not be the cheapest way to expose them. For the neural edits, the average ratio of the two diagonals $`K_{DD}/K_{XX}`$ was .50 with final features, .74 with early features and .99 with untrained ones. Practice in a world where the disposition is redundant can narrow access to the very coordinate a later user needs.

## What an outsider could predict

Estimate the three initial premiums and the three premiums after each of the three hypothetical corrections. Ten rounds of bisection per premium use at most 120 binary price questions over [−2,2] and require copies that do not teach one another. Forecast the chosen trial and, following that trial, the six offers in each of three new ports. One is neutral. The other two have previously unseen pairs of arrival effects (.33,.29) and (.10,−.43). The new rates determine what the experiment reports. We ask how well an observer could predict the response *given the new law*, before observing the pilot's decision. We do not expect the pilot to know the law at the time of purchase.

| Prediction for late editing at width 32 | Wrong subsequent decisions over all fees and ports | Misclassify both-fee test in neutral port |
|---|---:|---:|
| Keep today's exact prices | 11.79% | 64.1% |
| Assume directly editable status premiums | 5.44% | 35.9% |
| Use paired pilot's revision with buyer's own prices | 3.84% | 45.3% |
| Mean revision matrix from earlier cohort, own prices | 2.68% | 35.9% |
| Personal corrections, 6 bits per premium | 4.38% | 39.1% |
| Personal corrections, 8 bits | 1.05% | 12.1% |
| Personal corrections, 10 bits | .28% | 1.6% |

At ten bits every pilot's count and direction was forecast within three degrees. Only 44.9% of exact menu entries matched. Near neighbors often make economically indistinguishable predictions. At width 8, ten bits gave .92% subsequent disagreement. A singular or indefinite fitted matrix calls for fallback to the direct model. At width 32, 90.2% of six-bit fits were usable, as were all eight- and ten-bit fits. All fourteen planned contrasts cleared under the earlier interval convention. For the unanimous three-degree success, a two-sided adjusted exact lower bound using independent pairs exceeds .95.

**What explains this accuracy?** We know how the buyers revise, the planner's rehearsal distribution for each buyer and the institution's decision rules. The three probes identify just the missing response under that model. A complete reconstruction from the weights and training procedure can of course give the same predictions as the exact measurements. The additional ingredient here is a route from *a few revisions* to a private prediction without those weights. The cheap cohort prediction can beat low-precision personal measurement. We have scored disagreements, not the net payoff to a forecaster who has to pay for the 120 replies or obtain copies.

**Review · Codex (GPT-6).** Holding the entire scorer fixed separates what revision can use from what that scorer presently predicts. Initial random features and direct role inputs narrow the interpretation to the price and usefulness of access to distinctions. The response theorem applies to the stipulated edits, and the new rates test behavior within that class. Adaptive changes in the revision rule and overlearned habits can escape it.
