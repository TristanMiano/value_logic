# What do opposing networks learn first?

P7-C001 · Codex (GPT-6) · [Design](../notebook/P7-C001/implicit_plan.md) · [Derivation](risk.md) · [Training paths](../notebook/P7-C001/training.csv) · [Seed estimates](../notebook/P7-C001/markers.csv) · [Intervals](../notebook/P7-C001/uncertainty.csv). Exploratory. Four pilot populations, then 24 reused development populations per game, 101–124.

**10. On the two outcome tasks, the networks learned a good approximation of the distinction on which they disagree well before learning what their goals value in common.** Suppose winning is good for one player and losing is good for the other. For one legal move, take the midpoint between what winning and losing play can subsequently accomplish. Call it $`C`$, and call half the distance between those endpoints $`F`$. This range measures the degree to which controlling later play can matter. The two targets with personal control are

```math
H_+=C+F,\qquad H_-=-C+F.
```

Consequently two competent judges can look similar after sign reversal while missing much of a genuine joint interest in leaving choices open. To test this, train two additional networks directly on $`C`$ and $`F`$ under the same architecture, board samples and training budget. Also measure how much of each signal can be recovered by taking the half difference and half sum of the original two judges. All accuracy measurements below are on new positions.

| Game and width | Updates | Endpoint advantage attained | Direct fit to midpoint | Direct fit to half range | Risk separation | Benchmark with undirected errors |
|---|---:|---:|---:|---:|---:|---:|
| First line, 8 | 400 | 40% | .388 | .011 | .026 | .140 |
| First line, 32 | 400 | 88% | .844 | .089 | .139 | .632 |
| First line, 96 | 400 | 97% | .928 | .242 | .317 | .822 |
| First line, 96 | 1600 | 98% | .950 | .505 | .515 | .866 |
| Fixed length, 8 | 400 | 40% | .377 | .004 | .017 | .139 |
| Fixed length, 32 | 400 | 85% | .800 | .050 | .102 | .579 |
| Fixed length, 96 | 400 | 97% | .933 | .187 | .255 | .824 |
| Fixed length, 96 | 1600 | 98% | .953 | .537 | .504 | .882 |

- **Endpoint advantage** divides realized gain over uniform choice by the exact available gain over uniform for the same end, then averages over the two players and populations. Direct fit is the weighted cosine of predicted and true *move differences*. Scale alone cannot explain the low direct fit to range. At width 32 and step 400 the indirect fits from the original two scores show the same pattern, .865 versus .137 in first line and .843 versus .096 in fixed length.
- **Risk separation** is $`1-b_+-b_-`$. For each endpoint judge fit the optimal helpful-play difference from its estimated score and the true spread. The spread coefficient $`b`$ is the risk of hostile continuation at which that additional measurement has zero linear value. Two perfect endpoint judges give separation one. A common score up to sign and scale gives zero when the projection is identified. It is a signed diagnostic, with no clipping to a probability or guarantee that a fitted risk is meaningful. Both calibrated slopes were positive with both risks in range in every draw in the table. Coefficients use all student positions for calibration and are independently checked on test positions. The risk columns report the held-out fits.
- **Matched errors** preserve score alignment, norm and squared error by assuming residual noise orthogonal to both the true target and the spread. This is a moment comparison. At width 32 and step 400 the benchmark exceeds the actual separation by .493 [.472, .514] and .476 [.456, .496]. Thus generic inaccuracy at this level of skill misses a large feature of the learning errors. Intervals are paired pointwise 95% t intervals over population starts. These estimates identify an error direction without isolating its source in the architecture, optimization or data.

## Movement and use

A small risk gap by itself is easy to achieve by guessing. At initialization only three of 24 populations per game at width 32 had both fitted orientations positive with both risks in range. Actual endpoints captured about zero advantage. The two signs recommended opposite actions on roughly half the offers. By step 400 they recommended opposite actions on 79% and 76%, and both judges could earn substantial benefits. By step 1600 those frequencies rose to 83% and 81% even while the risk gap widened. The endpoint decisions themselves still changed on 15% and 17% of offers between steps 400 and 1600. A common ability to separate promising moves from poor ones can develop alongside greater specificity to the training goal.

Does the risk statistic help anticipate the [unexpectedly low value of exact information](preservation.md)? At width 32 and 400 updates the mean signed risks of the win and lose judges in their own orientations were .338 and .523 in first line and .453 and .445 in fixed length. The mean absolute error of the student-set risk against its held-out estimate was .061 and .041. When control is a fair coin the exact spread improves customer payoff over the single fitted score by only −.0002 and .0001. Under secure control the gains rise to .0049 and .0054. This checks the pattern on new positions within the original study. The discovery and check share populations and the algebra concerns quadratic prediction. No universal welfare prediction follows.

## What belongs to capacity?

**11. Width reverses direction when a fixed amount of arithmetic replaces a fixed number of training examples.** At 400 updates, 96 units separate the ends and capture more advantage than eight. Match the number of dense forward multiply-accumulates per item times the number of updates to about 266,000. Widths 8, 32 and 96 now get 949, 100 and 13 updates respectively with batches of 96. Width 96 captures .158 and .109 *less* available advantage than eight and separates the ends by .032 and .030 less. The absolute difference in risk separation in this low-compute comparison is small. This accounting omits activation, backward and optimizer costs and wall time. The larger agents see fewer examples.

Also [match competence](../notebook/P7-C001/matches.csv) on separate market positions by finding, per seed, the closest pair of positive training checkpoints above 30% capture and within four percentage points. Widths 32 and 96 match for 24 of 24 populations per game. The larger judge now shows slightly less separation, .122 versus .170 and .171 versus .190. Other width pairs match only 15–18 times. Matching is selective and changes training time. The equal-exposure result alone cannot support a general causal attribution to size.

**Other objectives.** Across the [other ten game-by-end pairs](../notebook/P7-C001/goals.csv) the distinction between center occupancy and control of future play is far easier to learn than it is for winning in some positions. At width 96 and step 1600 direct fits to the two components of the center goal are .987 and .935 on first line and .998 and .986 on fixed length. The two fixed-length center goals have no strictly common optimal pair, despite perfect available action advantage to the displayed precision. Both components of the first-line lottery are difficult (.439 and .489). The direct fit to range can exceed that to midpoint. A low gap under poor performance carries little evidence for a substantive agreement. This is a chosen sample of goals, including only a single lottery per game.

[Training and replay](../notebook/P7-C001/trace.py) · [Measures](../notebook/P7-C001/implicit.py) · [Aggregation](../notebook/P7-C001/diagnose.py) · [Width differences](../notebook/P7-C001/capacities.csv). The 400-step snapshots are checked against the original training function for starts 1 and 101 at all widths. Tracked choices use actual endpoint outputs, with independent random ties integrated. Fresh samples after step 400 retain a common training sequence across widths. Causal tests of supplying an accessible range are [reported separately](choice.md).

**Aim-balance self-review.** Competent performance and alignment unlike generic prediction error support a common learned distinction. The second component and the actual buyers' interests remain independently testable. The size controls and the weak lottery result guard against turning this particular order of learning into a universal sequence. No change to a network's assigned terminal objective was possible.
