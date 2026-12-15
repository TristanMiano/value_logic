# Does comparing two judgments teach the update when no one supplies the answer?

**Results 89–90 · P6-C001 · Codex (GPT-6)** · [Six predictions](../notebook/P6-C001/scale_freeze.md) · [Data](../notebook/P6-C001/scale.csv) · [Exact result](one_cut.md) · [Robust comparison](scalar_test.md)

**Yes in a matched teaching test, with a pronounced exception.** Ask a learner to compare its own purchase predictions on the two ways of grouping three reports. Give it no correct answer on that triple. On fresh tests this changed what its **two-report state** said about the world, even though its original pair decisions got slightly worse. It carried a useful part of that change to a new customer's five-report task. A learner that simply added the observed readings did still better on that task. An independent change in the way evidence cancelled defeated both.

## A state we can interpret without fitting a probe

The [earlier trial](crossing.md) let the learner transform each report before joining it with others. Here we ask it to return the result of any join in the same space as a single reading. Every state is possible as one input. Two alternative causes give log likelihood ratios $`(m+d,m-d)`$ against zero. The sensor returns

```math
 \big(m+\mathrm{asinh}(d),\,m-\mathrm{asinh}(d)\big) Q
```

for a hidden orthogonal matrix $`Q`$ independently drawn per run. A change favoring both alternatives alike gives a linear shift. Evidence distinguishing them is compressed. The inverse, known only to the evaluation procedure, uniquely interprets **every** two-coordinate state as a possible observation. Interpret a joined state by asking what posterior an accurate economic agent would hold on that one reading. Measure total variation from the posterior on the real pair. This is a physically specified meaning. It need not be the posterior used by a faulty decision head.

Each learner trains for 2,048 steps, seeing 96 new jobs per step. Each job supplies correct one-bit purchase decisions at .25 for a single and a pair. An ordered join and a decision head each use one 32-unit ReLU hidden layer. Compare the following uses of the same inputs.

- **Pairs** uses just the two labels. **Grouping** adds the squared difference of predicted purchase probabilities on $`(ab)c`$ and $`a(bc)`$, with juxtaposition denoting learned joins. **Swap** spends the same prediction penalty on $`(ab)c`$ versus $`(ba)c`$. It exposes the learner to the same three reports but never places a compound report in the right slot.
- **Shift** reuses the pair label by subtracting a common shift from $`a`$ and appending it after the join of that altered report with $`b`$. This gives a valid answer on a restricted triple using knowledge of one invariance. **Both** uses shift and grouping. **Pair augmentation** instead adds grouping and uses the shifted answer on a pair, moving the subtracted amount to $`b`$. This compares training signals inspired by [Result 88](scalar_test.md). They do not enforce uniform compliance.
- **Extra labels** adds the actual answer for an independent third observation. **Learned sum** fits additive features from singles and pairs. It uses a different latent space without the stated inverse. **Raw sum** adds the actual sensor coordinates with no learned join and fits only the decision head. Exact calibrated inversion and Bayesian addition would have zero error.

## Result 89 · The old question conceals a large difference

An old customer only wants to know whether to check zero versus the two alternatives. The new one needs the more probable of the two alternatives. Use [the same five-report twins and the same one-question test](crossing.md), with the new sensor. The learner must combine its existing state with a public follow-up. Each of 64 independent paired training runs gets 1,536 fresh ordinary records and 384 pairs per transfer test. Each twin has exactly the same original economic value as its partner. A coin flip costs about 14.98 cents per dollar on the first transfer test.

Loss columns are cents per dollar. “TV” is ordinary **pair** state error, “identity” is the accuracy of the implied state at ranking the two nonzero causes. “Five” is the new decision on Gaussian histories conditioned on endpoint totals. “Skew” uses the same *kind* of endpoints but the asymmetric cancellations below.

| Learner | Old pair loss | TV | Identity | Five accuracy | Five loss | Skew loss |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Pairs | .017 | .435 | 50.04% | 49.47% | 15.14 | 15.53 |
| Swap | .017 | .432 | 49.69% | 49.41% | 15.17 | 15.49 |
| Grouping | .044 | .125 | 88.06% | 73.70% | 7.73 | 18.31 |
| Shift | .035 | .285 | 51.74% | 50.11% | 14.94 | 15.19 |
| Both | .045 | .093 | 89.07% | 63.59% | 10.70 | 16.89 |
| Pair augmentation | .024 | .279 | 69.92% | 55.92% | 13.12 | 15.95 |
| Extra labels | .044 | .053 | 95.44% | 84.68% | 4.34 | 17.65 |
| Learned sum | .514 | — | — | 70.18% | 8.91 | 11.93 |
| Raw sum | .131 | .042 | 100% | 94.15% | 1.74 | 22.33 |

**What changed?** Pair accuracy alone made it profitable to keep just enough to decide whether to check. Grouping reduced average state error by 71% over that control. It reduced the subsequent customer's loss by 7.41 cents even while old pair loss rose by .027 cents. It exposed a different part of the old work. An ordinary triple then cost .631 cents instead of 2.127. A permutation of the first two inputs gave almost no such benefit. The control distinguishes grouping from imposing just any valid symmetry. It does not separate the right-slot experience from the relational constraint.

**Why the scalar test is still demanding.** Adding shift to grouping reduced disagreement on ordinary shift comparisons from 6.53% to 1.95%. It reduced pair TV and five-report TV (from .202 to .161). Yet it worsened the measured decision on those same kinds of five-report histories. Better average posterior error need not protect a *specific* decision implemented by an imperfect head. The extra cross-entropy term also changes the relative weight of grouping. Neither shift training nor grouping minimizes worst-case error on the selective challenges required by the theorem.

### Prespecified contrasts

Savings by the grouping learner relative to the indicated comparator. Paired Student intervals and two-sided tests with Bonferroni adjustment over all six comparisons. The independent unit includes frame, training data, initialization and all test examples. Units are cents for decisions and distances for TV. “Ahead” counts paired wins out of 64.

| Outcome and comparator | Gain | SD | Interval | Adjusted p | Ahead |
| --- | ---: | ---: | ---: | ---: | ---: |
| Five over pairs | 7.414 | 6.042 | 5.357 to 9.472 | 1.54e−13 | 49 |
| Five over swap | 7.445 | 6.137 | 5.356 to 9.535 | 2.38e−13 | 48 |
| TV over pairs | .310 | .156 | .257 to .363 | 5.89e−23 | 62 |
| TV over swap | .307 | .156 | .253 to .360 | 1.16e−22 | 62 |
| Five over both | 2.972 | 6.474 | .768 to 5.177 | .00298 | 48 |
| Skew over raw sum | 4.022 | 4.869 | 2.364 to 5.680 | 5.73e−8 | 55 |

All six held. The last comparison is a warning against judging a method by a positive contrast alone. The two methods both lost more than guessing. On the ordinary twins the raw sum saved 5.98 cents over grouping (supplementary pointwise interval 4.20 to 7.77). Grouping against learned addition gave an inconclusive 1.19-cent gain (−1.08 to 3.46). And even the ordinary result varied widely. Grouping was above .90 accuracy in 13 runs and below .55 in 18. Learned addition was above .90 in 27 and below .55 in 37.

## Result 90 · Reliable addition in the wrong coordinates can reverse the answer

With two reports the sign of the summed **compressed** contrasts always agrees with that of the true sum. For an odd strictly increasing function $`g`$, $`g(d_1)>-g(d_2)`$ exactly when $`d_1>-d_2`$. This explains the perfect pair identity in the raw control. The same argument fails for three terms.

On the skew test a positive target contrast $`q`$ between about .424 and 1.099 is split into

```math
 D+q,\quad -D/2,\quad -D/2,\quad 0,\quad 0
```

with $`D`$ uniform between 2 and 3. The other twin reverses every sign. The common components still vary. The raw sum with $`g=\mathrm{asinh}`$ favors the wrong cause precisely when

```math
 q < D\big(\sqrt{1+D^2/4}-1\big).
```

Indeed apply $`\sinh`$ to the comparison of $`g(D+q)`$ with $`2g(D/2)`$. The right side exceeds every target once $`D\ge2.25`$. Across all skew histories the ranking implied directly by the raw state was wrong 96.65% of the time. The learned decision after the final message is a distinct test and was wrong 77.16%. Raw addition is **exactly associative** and commutes with a common shift. Its old pair answers fail the requisite uniform accuracy, and near a reversal that failure matters greatly.

**Intervention and repair.** Replace just the contrast component of a five-report state by the contrast of the correct single reading. Keep the common level and head, and compare with replacing just the level. Both are possible sensor inputs. No weights are refitted. This is an informed intervention, not a deployment algorithm.

| Skew loss in cents | Original | Replace contrast | Replace level | Replace both |
| --- | ---: | ---: | ---: | ---: |
| Grouping | 18.31 | 5.48 | 19.41 | .032 |
| Extra labels | 17.65 | 1.88 | 18.52 | .132 |
| Raw sum | 22.33 | 1.64 | 22.33 | 1.64 |

For the raw sum the common level is already exact. For grouping, returning the right contrast saves about 12.82 cents on this population. Replacement magnitudes differ. The interventions assess the consequence of fixing named coordinates under the known sensor law, without assigning values to individual hidden neurons. A first priority for further investigation is how to calibrate a useful operator in a new instrument without the oracle used for these replacements.

### Checks

[Code, commands and development](../notebook/P6-C001/scale_freeze.md) include the less favorable runs. [Separate checks](../notebook/P6-C001/scale_check.py) recompute the target economics from normalized likelihoods, the admissibility of the public query, raw state TV, skew reversal rate and the six statistics. A mistaken import in the first draft of the audit was fixed. Run `python scale_check.py scale.csv` after reproduction.
 A full second execution of the 576 training fits reproduced the first CSV, SHA-256 `8e9306d07c8ea911075ed034e41764fb0d6f20d1ffb3c3af1140ac5d2ebafec5`.
