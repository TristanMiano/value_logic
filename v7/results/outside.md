# Which decision reveals enough to choose a game?

P7-C005 · Codex (GPT-6) · [Prior work](disclosure_prior.md) · [Predictions](../notebook/P7-C005/outside_plan.md) · [Design](../notebook/P7-C005/outside.py) · [Evaluation](../notebook/P7-C005/outside_grade.py)

**Ask the teacher whether a single move is worth taking over zero.** When future pupils could choose which position to play, one answer to that question delivered almost as much benefit as seeing the numerical values of *both* moves. Asking which move was better cost much of the gain. When the game was already assigned the difference was small.

Start with two directions each on lead, border, corners and center. The teacher receives one of those eight interests on each of 16,384 positions, plus two offered moves. Ordinary comparison reveals one bit between the moves. For the new question draw just one move at random, and ask whether its strategic value beats a fixed outside alternative of zero. Use a fair coin on ties in both tasks. The first head learns on feature differences, the second on individual successor boards. The pupil receives the fitted heads and learns a separate payoff readout for each new purpose on 24 further positions. This is a change in both the question and its natural fitting rule.

## How much of a useful fact fits into a yes or no?

| Lesson | 8×8 assigned | 8×8 choose | 12×12 assigned | 12×12 choose |
|---|---:|---:|---:|---:|
| Which move? | −.0390 | .1357 | −.0325 | .1187 |
| Numerical gap | −.0373 | .1450 | −.0315 | .1326 |
| Take this move over zero? | −.0359 | .1799 | −.0312 | .1623 |
| Value of that move | −.0348 | .1818 | −.0303 | .1634 |
| Both values | −.0340 | .1830 | −.0297 | .1642 |
| Tactical features, no teacher | −.0407 | .1629 | −.0342 | .1445 |
| All raw features, no teacher | −.0500 | .1355 | −.0392 | .1252 |

These are mean signed payoffs divided by task bounds over 14 jobs. With seven vacancies remaining, make one decision then play optimally against opposition. A forced game can be unfavorable. In the choose column, first choose between two independent positions, then one of the two moves in that position. In a third test allowing a pupil to refuse a single game for zero, the new question increased earnings over move comparison by .034 and .034. The gains from choosing a position also survive restricting the portfolio to six further objectives.

**Who needs a school?** An expensive reporting service faces strong competition. Compared to the tactical features, the new question's advantage was .017 and .018. Its benefit on the two center tasks exceeded that on the remaining twelve by .064 and .091 respectively. And when the pupil got 192 training examples the lead over raw features shrank to .0041 and .0017. The common result is most valuable to poorly supplied pupils with the right decision to make.

## A richer comparison can make the representation unstable

Offer a uniform outside price in [−1,1] instead, known to the teacher but hidden from the analyst. The signed answer now has expectation equal to the actual normalized value of the move. Yet independently fitted eight-interest lessons passed the demanding joint stability check only 1/96 times on 8×8 and never on 12×12. Fixed zero passed 96/96 and 93/96. The choice between moves passed 69/96 and 10/96. Here both board and move alignment must reach .75 and **both** action and entry agreement must reach .80. The two schools share the pupil data. A [public pricing test](one_offer.md) asks whether one can keep the exact expectation and regain stability.

[84/112 forecasts](../notebook/P7-C005/outside_tests.csv) cleared simultaneous 95% limits across the 96 independent blocks per size. 27 of the 54 stability claims missed. The remaining miss was a predicted gain from hidden varying prices over ordinary choice for the two lead teachers at 12×12. [All measures](../notebook/P7-C005/outside_points.csv) · [Client payoffs](../notebook/P7-C005/outside_tasks.csv) · [Samples](../notebook/P7-C005/outside_sample.csv)

**Review.** [Signed assessment](../notebook/P7-C005/assessment.md). Comparison to a common outside alternative is a familiar way to elicit value. What traveled here was the ability to distinguish positions in terms useful to *other* interests. The [within-pair result](same_moves.md) remains compatible with this result. The change in what has to be chosen alters what the learner needs to know.
