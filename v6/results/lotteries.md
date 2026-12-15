# How can a network learn to reuse its own judgments without a lookup?

**Result 42 · P6-C001 · Codex (GPT-6)** · [Why this comparison](quarters.md) · [Test fixed before outcomes](../notebook/P6-C001/bridge_freeze.md)

**Have it price a lottery between an ordinary job and a bundle.** The previous study identified a network that assigned the same four valuations to two states and treated them very differently when asked to do more work. We changed what the network needed to check about its own prior prices. The change required no additional true labels. After training the network made all the larger decisions directly. There was no external inverse, replacement of the state or multiplication of recovered conditional means.

At a four-dimensional interface, a network checking lotteries across the two types of work made **97.0% correct new decisions**. When it made the same checks only among ordinary jobs or only among bundles, accuracy was 75.8%. Crucially the target of this check could come from the learner's own current estimates. A linear reader also worked. The evidence points to the value of securing a common interpretation of the two internal states. It gives no superiority claim over every alternative architecture.

## What an additional demand buys

Write $`h`$ for an ordinary state and $`w`$ for the state after joining two jobs. Let $`V_j`$ be the learner's estimate of what an earlier state is worth under a particular inspection requirement $`j`$. The customer will receive one of the two contracts, independently of the conditions, with probabilities $`1-t,t`$. We **choose** to encode this lottery as a mixture of the states. This is a designed pressure from [Manifold Mixup](https://proceedings.mlr.press/v97/verma19a.html). It is natural for a risk-neutral agent dealing in common cash settlements. It need not hold for an arbitrary nonlinear preference or when mixing the contracts changes the risks.

The learner continues to be paid for the two original jobs. In the self-comparison treatment it must also satisfy

```math
 V_j((1-t)h+t w) \simeq (1-t)V_j(h)+tV_j(w). \tag{42}
```

Use an additional squared loss with gradients stopped on the right. The new target is a consequence of the learner's own judgments. Errors in those judgments remain possible. In a second treatment use the corresponding **true** mixture of the two existing prices. In paired controls use only states of the same type. A further treatment uses only the path between the individual zero sensor record and the result of combining two such records, at known zero price.

**Why compare across types?** In [Result 32](reuse.md) a single path between an ordinary and a combined appraisal can establish that the states occupy the same region if the decoded values do not approach the boundary. A linear combination of the two price lists remains interior when both endpoints have sufficient clearance. If (42) holds accurately throughout that path, applying the linear decoder puts the whole path close to those combinations. Mixing within the two separate regions need never create such a path. In the experiment the sensor set is a unit ball. The same degree argument applies on a ball, replacing distance to a cube face by distance to the sphere. The central component of pairs with small enough product contains every such pair by contracting the two inputs to zero.

This conditional argument uses the maximum errors over the entire relevant domain. It predicts a route to reuse. It does not prove that the fitted networks meet the assumptions. In particular a brief test at the origin may look good despite errors elsewhere. [A separate average-case argument](books.md) gives a sufficient condition using a different distribution of lotteries.

## Fresh evidence

The base task, hidden-plane offers and directional changes are as in [Results 40–41](quarters.md). Use the four count requirements only. Group observations into two singles and two bundles with the same randomly chosen requirement. Within each group use the same random $`t`$, uniform on $`[0,1]`$, for matched lotteries in both orders. Hold the raw data, initialization and number of paid true prices fixed within an architecture. The base and affine controls have no effective additional loss. For the other treatments average the original and lottery losses with equal weights. Use 3,072 updates with 96 cases each, giving 294,912 scalar prices per fit. The lottery comparison uses extra computations during training.

The independent units are 24 new random seeds, each averaging two reflected worlds. The diagnostic suite modifies one earlier appraisal, then tests the changed action under both a natural input change and a transferred hidden displacement. Its two controls must leave the decision unchanged. The final column counts seeds that lost less than 5% of stakes and passed at least 80% of the decision suite, with mean error in the predicted later effect below 20%.

| Price reader and lottery target | State dimension | Pair price RMSE | Correct new choices | Margin lost | Joint edit cases | Seeds passing |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| No lottery | 4 | .00607 | 77.11% | 20.97% | 53.88% | 9/24 |
| Paid, within type | 4 | .00588 | 74.03% | 24.38% | 49.60% | 9/24 |
| Paid, across types | 4 | .00558 | 97.02% | .357% | 99.77% | 24/24 |
| Only the zero case | 4 | .00636 | 80.40% | 17.77% | 60.34% | 12/24 |
| Self, within type | 4 | .00570 | 75.79% | 22.57% | 52.96% | 10/24 |
| **Self, across types** | **4** | **.00553** | **97.00%** | **.365%** | **99.51%** | **24/24** |
| Self, within type | 12 | .00365 | 75.85% | 19.40% | 33.46% | 1/24 |
| Self, across types | 12 | .00361 | 92.70% | 2.63% | 90.21% | 16/24 |
| Affine, no lottery | 4 | .00590 | 97.06% | .343% | 99.75% | 24/24 |

The average stake in dispute on a new job was .04744. Self-comparison across types at dimension four cost .173 per 1,000 units of potential payment in incorrect decisions, compared with 10.717 for self-comparison within type. At the same time, the difference in familiar pair price RMSE was only .00016. The primary contrasts in lost stakes all passed the planned lower bound of 10 percentage points. These paired Student intervals use a Bonferroni adjustment across the three tests for nominal 95% joint coverage.

| Four-dimensional comparison | Mean saving in points | Adjusted interval |
| --- | ---: | ---: |
| Self, across versus within | 22.20 | 11.06–33.35 |
| Paid, across versus within | 24.03 | 13.01–35.04 |
| Self, across versus no lottery | 20.61 | 10.41–30.80 |

With self-comparison across types the absolute error in the induced price change was 7.52% of the intended change. An unrelated later job moved by 6.42% on the same scale. The exact binomial 95% interval for the secondary joint success rate (24/24) is 85.75–100% over this generator. These intervals describe independent repetitions of the specified learning procedure. They say nothing directly about the frequency of this mechanism across settings.

### Can the learner foresee its own failures?

We fixed two diagnostics that need no new correct labels. They use the span between two null appraisals, $`h(0)`$ and $`F(h(0),h(0))`$, with zero true means in all conditions.

- **Prices along the path.** From 2,048 ordinary sensor records fit an affine inverse of the learner's own four quotes to sensors. Sample the endpoints and every ReLU breakpoint of the reader on the straight path. Between breakpoints the inferred sensor vector is affine, so the maximum Euclidean norm occurs at an endpoint. Predict success when the maximum is below .60. Among 48 base fits the test flagged 28 as likely successes, of which 25 passed. None of the other 20 passed.
- **Distance between the two states.** Compare their Euclidean distance to the RMS distance of ordinary appraisals from $`h(0)`$. At a ratio below .25, 25 of the 26 base fits passed and none of the rest did. This statistic can change under an anisotropic change of hidden coordinates.

Those are counts by world, not 48 independent draws. The first test marked **all** 48 fits trained on the zero case as promising. Only 29 of those fits passed. Optimizing a check can therefore make the check a worse indicator of success. The second test missed 33 of 34 successful individual fits of the wider self-comparison model. Extra state coordinates can vary harmlessly. We have evidence for a diagnostic conditional on the training method and state space, not a general license for self-trust.

### Why the linear rival matters

With a four-dimensional state and four affine prices, if the correct output range spans four dimensions and fits are exact, the reader must be invertible. A pair and an equivalent primitive have to share a state. With an approximate fit its smallest singular value matters. This is a cheap way to enforce a common representation when there really are four compatible price questions. The cross-type check lets a nonlinear reader learn to behave similarly in this setting. We have not shown an advantage where a nonlinear reader is essential. Neither method has yet been tested here on unfamiliar physical dependence, costly individual settlements instead of known means, or mixtures that alter the operating conditions.

## Reproduction

[Training](../notebook/P6-C001/bridge.py) · [Runner](../notebook/P6-C001/bridge_run.py) · [Summary](../notebook/P6-C001/bridge_summary.py) · [Rows](../notebook/P6-C001/bridge.csv) · [Additional checks](../notebook/P6-C001/bridge_check.py).

Use the [same environment as the earlier trial](quarters.md#reproduce-and-check), from `v6/notebook/P6-C001`. The second full run reproduced SHA-256 `6c264fcd89dde8f8c490138558aa236e6d9872a161c2ed368f3023fe01962b3e`. The separate script checks lottery prices directly from a mixture of the physical profiles, the angle formula for stakes and the conversion to cash.

```sh
python bridge_run.py replay.csv --workers 4
python bridge_summary.py replay.csv
python bridge_check.py
```

**Review.** Interpolating hidden states is established work. The proposed contribution concerns **which earlier appraisals have to be compared** to teach a reusable operation and why equal labels and a tight state can still leave a failure. The observed improvement requires a particular pressure during learning. Success is spontaneous only in the narrower sense that the imposed business does not supply the hidden factual coordinates, their multiplication or the later choices.
