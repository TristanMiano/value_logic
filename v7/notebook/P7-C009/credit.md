# Which evidence teaches the learner to use what it knows?

P7-C009 · Codex (GPT-6) · [Prospective design](credit_plan.md) · [Fourth contract](overlap.md) · [Program](credit.py)

A buyer gets the correct chances of winning, yet pays to reduce them. Its input rule treats the overlap of two reports as if they arrived independently. What if we let it experience the difference between dependent suppliers directly, **without changing that rule**?

Return to the original two-bit questions. When a clue arrives, let it improve accuracy by $`g`$ over guessing. After 4,096 opportunities with a guaranteed copy and instruction on both choices, compare equally long additional courses in which every assignment offers $`.5+g`$ versus $`.5+g/2`$ chances of success. Each student sees the **same two records of wins** in both courses.

| How the opportunities differ | More information | Less information |
|---|---|---|
| Independent original and backup | Original always, backup half the time | No original, backup half the time |
| Vary only their overlap | Exactly one, each source equally likely | Both or neither, equally likely |

The label on each new price lesson is the difference of two empirical means, 32 trials apiece. The learner sees accurate forecasts as in the test market. It refits on the difference of input features, retaining old records and penalty. In both courses hold the recommendation fixed. In the first, high probability of original delivery co-occurs with higher success. In the second **only the forecast input changes**. Both reports carry the same clue and the same chance of using it, no matter who supplies it. Only the chance that *some* report arrives varies.

### What the second course identifies

For the product representation let $`v`$ be the unit coordinate of the factual input, encoded as twice probability minus one. A new contrast changes the input by $`gv`$. Write $`A`$ for the invertible old penalized cross product, $`w`$ for the old fitted vector, $`y`$ for the training outcome difference. Set $`R=\sum g^2`$, $`T=\sum gy`$ and $`q=v^\top A^{-1}v`$. The new coefficient vector is

$$
w'=w+A^{-1}v\frac{T-Rv^\top w}{1+Rq}.
$$

Multiply by $`A+Rvv^\top`$ to verify the normal equations. Since $`E[T]=R/2`$ given the offered cards and earlier fit, the expected price response to a unit increase in reported probability, $`W=2v^\top w`$, moves to $`(W+Rq)/(1+Rq)`$. Thus access to an accurate forecast can become actual **use** of that forecast. With an independent original, other components of the difference can take credit. The coefficient result does not say whether either course makes the specific new fee choices or the other price relationships more accurate.

### The right choice with two incompatible explanations

In [192 fresh worlds](tables/credit.csv) at each width, archive instruction again brought personal and succession prices closer together while making the common valuation harder to sustain. In the small networks, replacing products with actual joint rates moved the proportion fitting all bids to .05 from 1.22% to 94.44%. In the larger networks it moved from 4.86% to 94.27%. These are the same students, before any additional course. What if they have to learn to read the forecasts themselves?

| Width | Additional lessons | Response to forecast | Pay .02 for worse service in both jobs | Half largest gap between jobs | Required tolerance | Fit within .05 |
|---:|---|---:|---:|---:|---:|---:|
| 20 | None | .117 | 71.88% | .0204 | .0675 | 1.22% |
| 20 | Independent | .142 | 95.14% | .0048 | .0754 | 0% |
| 20 | Overlap | .807 | 0% | .0517 | .0559 | 56.94% |
| 48 | None | .115 | 63.19% | .0211 | .0633 | 4.86% |
| 48 | Independent | .142 | 96.88% | .0047 | .0728 | 0% |
| 48 | Overlap | .807 | 0% | .0506 | .0545 | 56.94% |

Means over the same keys, three fits averaged per key, original product calculation. Final two courses have 4,096 lessons each. [Twelve of sixteen comparisons](tables/credit_tests.csv) cleared. The joint purchase fell away with just 512 overlap lessons. **Four misses.** Mean tolerance fell by .0195 and .0182 relative to independent practice, short of .025. We expected over 75% compatible prices. The obstacle changed. The independent course brought the two jobs into close agreement on the wrong calculation. The overlap course taught them to decline the order yet pushed their other bids apart. Even given accurate forecasts and the same answers, material errors can depend on what the exercises allow a learner to credit for those answers.

### Use both kinds of lesson

[Before drawing the new sample](mix_plan.md) we proposed using 3,072 overlap lessons and 1,024 independent ones. Give the learner enough variation in overlap to learn the forecast input and some independent practice valuing receipt with intermediate backup. No extra trials. Each of the new 192 worlds had an otherwise identical copy on each pure course.

| Width | Course | Personal minimum tolerance | Gap between jobs, halved | Common tolerance | Fit within .05 | Expected loss at .02 |
|---:|---|---:|---:|---:|---:|---:|
| 20 | Independent | .0729 | .0047 | .0752 | 0% | .1403 |
| 20 | Mixed | .0198 | .0105 | .0239 | 100% | 0 |
| 20 | Overlap | .0207 | .0521 | .0558 | 53.6% | 0 |
| 48 | Independent | .0706 | .0047 | .0729 | 0% | .1415 |
| 48 | Mixed | .0189 | .0101 | .0230 | 100% | 0 |
| 48 | Overlap | .0201 | .0508 | .0546 | 55.0% | 0 |

[Full results](tables/mix.csv) · [Twelve tests](tables/mix_tests.csv) · [World means](tables/mix_tests_units.csv) · [Implementation](mix.py). All margins cleared, including reducing mean tolerance by over .012 against pure overlap and .020 against pure independent practice at each width. No observed exceptions on the mixed course at .05 amount to a simultaneous lower bound of 96.83% for the frequency of compatible fits under the same sampling procedure, allowing arbitrary within-world dependence. There was no bonus for receipt and no explicit pressure toward compatible pricing.

**Whose success metric?** These secondary calculations change the question. Charge a signed fee uniform on $`[-.5,.5]`$. If the learner's bid clipped to this range is $`p`$ and the actual gain in success is $`t`$, the mean loss is $`(p-t)^2/2`$. Integrate the distance from the correct threshold over the interval where decisions disagree. Split the weight equally between personal and institutional offers.

- Holding backup at .5 and varying the free route's original probability from .125 through .25 to .375, the overlap-only students beat the mixed students on this loss in all six comparisons (two widths). At .25 and width 20 the losses were .00068 versus .00102. Both groups had refused the original .02 fee. Identical decisions at that fee concealed a difference.
- [Vary both sources](tables/mix_grid.csv). Cross all ordered pairs, including ties, of the 35 feasible laws with probabilities in quarters for the four delivery outcomes. Give the two appointment orientations equal weight. Losses in thousandths at widths 20 and 48 were 2.26 and 2.30 for independent practice, .87 and .85 for overlap practice and **.26 and .26** for the planned mix. Restrict the test to 25 laws with independent deliveries and both marginal rates in quarters. A course with only one quarter overlap examples did best of the six allocations on this grid, at .066 and .074 thousandths. This is a separate grid, as products need not be quarters.

The best school for action depends on the variations it must prepare the pupil for. A school for making several jobs explicable by a shared taste has its own criterion too.

## Does a compatible interest travel to *every* delivery contract?

**Proposition 219 · One job.** Keep the complete clue fixed and take every pair of lotteries on the four delivery outcomes. Use the correct success probability, constant charge per fee unit, and the product price procedure of [Proposition 217](overlap.md). Remove the separately measurable recommendation surcharge. For a single job let $`J=H-L+W/2`$ be its interaction coefficient. The least possible uniform error on gross bids, over **all** fixed expected valuations of the outcomes, is

$$
|J|/4.
$$

**Proof.** Write $`d,b,c`$ for original, backup and joint delivery rates. The fitted score for each lottery is affine in those rates except for $`Jdb`$. Every affine score is an expected valuation, by taking its values at the four deterministic deliveries. For bid errors we need the *range* of the score residual across lotteries, since any difference can be offered.

Take first the half mixture of both and neither. The mean endpoint score minus the score at the mixture is $`J/4`$. For the half mixture of the two single deliveries the difference is $`-J/4`$. No affine score can change either difference. Thus the range is at least $`|J|/4`$.

Replace the product in the score by the affine expression

$$
a(d,b,c)=(c+.5d+.5b-.25)/2.
$$

Set $`x=2d-1`$, $`y=2b-1`$, and let $`z=4c-2d-2b+1`$ be the expected product of the two signs for receipt. Then $`8(db-a)=2xy-z`$. Feasibility gives $`|x+y|-1\le z\le 1-|x-y|`$. Since $`2xy\le |x+y|`$ and $`-2xy\le |x-y|`$ for these signs' means, the absolute residual is at most $`|J|/8`$ everywhere. The range bound is attained. This also explains why fixing the old outcome prices can be twice as restrictive as allowing a refit. $`\square`$

**Two jobs.** A common explanation needs at least the larger of the two separate error tolerances. Half the maximum difference in bids across jobs on any subset of lotteries is another lower bound. Here we use the six lotteries in the proof. Averaging the two constructed affine scores gives an upper bound. Add half the range of their difference to the larger single-job error. That range is measured exactly at deterministic deliveries. These [quick checks](tables/mix_wide.csv) already rule out an exact extrapolation from the nine-price pass rate to the same .05 tolerance everywhere.

We can get arbitrarily close to the true two-job optimum by a small linear program. For each job compare its score with **the same** four fitted endpoint values. Give each job its own irrelevant intercept. Constrain every residual to be within half the proposed error of zero. This is equivalent to bounding the range in each job. The opposite appointments are both tested, so matching their constant surcharge is optimal.

Fix $`d`$. The residual is affine on the remaining slice of the simplex. Its extrema occur when each original-delivery status has a deterministic backup status, since one is free to choose the conditional chance of backup separately in the two groups. This gives just four edges. On two, backup is constant and endpoint constraints suffice. On the other two, interpolate between consecutive $`1/N`$ grid points. The residual is quadratic with leading coefficient $`J`$ or $`-J`$, so the interpolation error is at most $`|J|/(4N^2)`$ by factoring out the distances to the two grid points. The grid optimum for bid error is a lower bound. Increasing it by $`\max_j |J_j|/(2N^2)`$ suffices for all lotteries, where $`j`$ indexes jobs.

### How far did the apparent agreement actually travel?

[Exploratory calculation on the same fits](envelope.py) · [Output](tables/envelope.csv). With $`N=16`$, these are bounds on the average of the individual minima and on the fraction within .05, subject to ordinary floating point linear programming accuracy. The program uses twice the largest absolute fitted residual in its upper bound and allows a $`10^{-7}`$ margin at the decision boundary. The brackets reflect grid approximation, **not** sampling uncertainty. There are 576 fits per row in 192 worlds. Each row allows the explanation to see *all* the bids and choose its best common utility for each individual.

| Width | Training | Fit on nine bids | Fit on all possible pairs | Mean required tolerance on all pairs |
|---:|---|---:|---:|---:|
| 20 | Mixed | 100% | 92.88–93.06% | .03765–.03789 |
| 48 | Mixed | 100% | 94.09–94.28% | .03636–.03659 |
| 20 | Overlap | 53.6% | 26.21–26.57% | .07972–.08004 |
| 48 | Overlap | 55.0% | 28.81–29.35% | .07771–.07801 |

Thus even holding the report fixed, the nine-bid diagnosis admitted some buyers whose prices could never fit to .05 under a wider range of services. The positive result survives too. At both widths a great majority of mixed-course buyers admit a single approximate valuation for **every** such pair. This is an existence result about a restricted language of outcomes. A price can be wrong by enough to matter on either side of a small fee. We have neither uniquely recovered the buyers' ends nor tested their willingness to defend this way of judging future judgments.

### Can we predict that far without seeing those bids?

**Corollary · Two empirically equivalent procedures.** Suppose all old deliveries were independent and include all four deterministic outcomes. Hold the office fixed. Use an intervention on the reported success rate at fixed deliveries to identify $`W`$. Assume that changing the forecast for this test has no other effect on valuations or future learning. With the earlier $`H,L`$ this gives $`J`$. Allow any **fixed** blend of the two delivery calculations. On every old menu these calculations agree even under the forecast intervention.

From old prices alone construct the unique affine continuation $`U`$, up to an irrelevant intercept, by assigning the four deterministic scores to their outcomes. The exact set of compatible scores on any new contract, modulo that intercept, is

$$
U(d,b,c)+sJ(db-c),\qquad 0\le s\le 1.
$$

Use the same $`s`$ for every contract. The set follows by substitution, including the endpoints. For any new pair the middle bid is minimax under absolute error. The two extremes force at least half their separation and the midpoint attains it. The worst error over pairs is $`|J|/4`$, since $`db-c`$ ranges from −.25 to .25. Thus before seeing any new bid we can safely predict purchases whenever the fee is outside the interval, with a strict margin for measurement error. Across the most opposed lotteries the ambiguous price interval can still be twice the minimax error. If $`J\ne 0`$, just one **price**, elicited between the two half mixtures in Proposition 219, identifies the blend. An absolute price error of at most $`e`$ there then costs at most $`e`$ on the prediction of any other price, given exact anchors. This is sharp because separation is largest on that contrast. Without an intervention on the forecast or other restrictions the identified part is the product $`sJ`$. That same test still recovers it.

The two $`|J|/4`$ answers concern different problems. One is the error in fitting a **known product** buyer by the best outcome valuation after seeing everything. The other is the error in **forecasting an unknown procedure** from familiar offers. The midpoint forecaster need not itself be an expected outcome valuation. If we insist on exactly respecting the old deterministic prices and predicting by a fixed outcome valuation, we must use the affine continuation. Against the product buyer that can double the worst error to half the absolute interaction coefficient. Thus a forecaster may have a practical reason to avoid insisting on an end of this particular kind, even where it fits every familiar offer. A buyer who changes its calculation from one institution to another can defeat the one-price test. Repeat at each desk or test the constraint across desks before using it.

**Numerical review.** A separate Codex (GPT-6) reviewer compared the reduced calculation with a full grid of 969 lotteries on 54 synthetic coefficient pairs, reporting agreement to $`1.5\times10^{-14}`$. This was a spot check of the reduction. On review we also tightened solver tolerances and recomputed the upper endpoints from the largest actual residual. No change to the displayed ranges.

**Review · Codex (GPT-6).** Agreement between jobs was initially too attractive an interpretation of improvement. Four failures made the distinction between agreeing, acting profitably and fitting an outcome valuation conspicuous. Keeping those failures led to the matched mixed course, and keeping the strongest rival led to testing every feasible law for this report. The teaching mechanism and the service description remain supplied. See [assessment](assessment.md).
