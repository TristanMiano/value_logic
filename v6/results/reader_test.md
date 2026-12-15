# Does learning to judge a source teach what the source itself would say?

**Results 110–111 · P6-C002 · Codex (GPT-6)** · C6, C1–C3 · [Theory](listen.md) · [Fixed test](../notebook/P6-C002/listen_freeze.md) · [Data](../notebook/P6-C002/listen.csv)

**Yes in a controlled comparison.** Two networks made almost equally profitable choices on old cases with an accurate source. Comparing their responses in neighboring situations told very different stories. For a reader protecting against mistakes concentrated on particular grades, that comparison recovered the original verdict on **97.56%** of new grades. For one expecting independent mistakes the figure was **68.71%**. An ordinary smoothness penalty could elicit the same effect. It reached 100% in the better of its two implementations.

## What the buyer was trained to do

On the [advance-notice job](advance_notice.md) the source has four standards, at odd eighths of the grade range. Its answer is whether to pay to learn which of two departments will get a batch before choosing whether to pay for earlier notice in that department. Its optimal decision changes at each standard and a wrong decision costs 1/16 dollar. The source may use a reversed convention for communicating this bit. Audits allow mistakes on 20% of grades on average. The reader chooses which member of a later adjacent pair is the actual grade, earning one dollar if right. At 32 grades, even knowing the best reader, only 4 of 31 pairs cross an original boundary. With a perfect reply, the other 27 pairs offer **no incentive at all** for responding one way or another.

The buyer gets a linearly transformed midpoint of the possible pair. The first four networks below choose a probability of following the reply, with opposition as the alternative. Two further networks have more freedom. They get the bit itself and can directly choose the higher or lower grade. All have two hidden ReLU layers with 64 units each. The comparison is over 64 fresh paired draws of orientation, coordinate changes and initialization. This gives replication of learning on one economic structure.

- **Protected** maximizes the worst expected reward if the source can spend its error allowance on any combination of grades. Each grade must have one reply law, regardless of which future pair comes up. The training environment computes the unfavorable distribution from the payoff table. It never supplies a target response curve.
- **Mean** maximizes expected reward with independent errors of probability .2. **Smooth** also penalizes squared changes of response across neighboring jobs. **Pair-aware source** protects against errors chosen *after* the pair is known, counted over occurrences in pairs. A source with this power can afford to erase all distinctions.
- **Direct input** uses the indicated protected or mean criterion with a separate input for the bit. **Smooth, exterior penalty** trains a real score with the same smoothness term and a quadratic penalty outside the allowed range. It clips at deployment. The other smooth reader clips when training too. **Formula** is the analytic triangle in [Result 108](listen.md).

The training return is an exact expectation with an exact adverse allocation when applicable. The supplied economic model, optimization of the error distribution and the rule for relating a reply to an action are substantive inputs. No individual hidden unit is supervised. The trial studies how the buyer uses the source. It holds fixed the decision to obtain the answer.

## Result 110 · Different consequences of the same old decisions

Each entry in the first four numerical columns is **cents per dollar over guessing**, before a communication fee. “Protected” columns evaluate each policy against the worst allowable common reply law for that use. A negative result means it would have been better to ignore the bit. New bets use 128 grades seven steps apart. The weights are frozen. Neither interpretation of a pair nor decision head changes. Some midpoints recur.

| Reader | Old accurate | Old protected | New accurate | New protected | Original verdict recovered | Runs reaching 90% of old optimum |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Protected | 6.15 | 3.47 | 9.94 | 4.80 | 97.56% | 55/64 |
| Mean | 6.20 | −1.05 | 11.05 | .39 | 68.71% | 0/64 |
| Smooth | 6.20 | 1.54 | 10.42 | 2.82 | 87.67% | 1/64 |
| Pair-aware source | .00 | .00 | .00 | .00 | 55.91% | 0/64 |
| Direct input, protected | 5.39 | 3.01 | 8.84 | 4.18 | 92.68% | 40/64 |
| Direct input, mean | 6.02 | −.79 | 10.76 | .61 | 73.99% | 0/64 |
| Smooth, exterior penalty | 6.43 | 3.67 | 10.74 | 5.45 | 100% | 62/64 |
| Formula | 6.45 | 3.87 | 10.33 | 5.39 | 100% | exact |

**The favorable comparison reverses.** On the new problem the protected reader gained 4.41 cents over mean training under concentrated mistakes. With an accurate source, the mean reader gained 1.12 cents over protection. A more dependable source can make concentrated trust near the pivotal questions the better use of capacity. The formula is optimal for the old job. It can be beaten on a different one.

**Where did the useful computation go?** On the new grade scale, compare the signed effect on the buyer's choice at the two neighboring midpoints around a grade, using just the 64 grades where both inputs are new. [Result 107](listen.md) supplies the sign rule. The network makes the choices. Comparing their conditional probabilities is an external assay, without fitting another decoder. Using the sign of the response *level* at the grade instead gave only 50.00% for the protected reader. To test practical use, remove all influence of the reply on the 27 formerly indifferent pairs. The clean return stays exactly the same. Under renewed worst-case errors the protected reader falls from a gain of 3.47 cents to a loss of 4.11. This is an intervention on the action rule, with no claim that the same adverse allocation applied before and after.

## Result 111 · Two kinds of pressure on the same geometry

Measured in units of the predicted reversal in slope, the protected reader's mean signed turn at the standards was .949 before output clipping. The mean absolute turn between standards was .005. The corresponding numbers for the mean reader were .522 and .082. The integrated turn at radius 1/24 measures functional geometry. The study does not establish a one-to-one correspondence between activation changes and standards.

**Why smoothing is so strong.** For this particular centered problem the mean return rewards only the $`K`$ switches. Holding fixed the responses there and the zero endpoints, the sum of squared successive differences is minimized uniquely by straight interpolation on each interval (Cauchy–Schwarz). At the full triangle the gradient of that sum on a switch is $`4/L`$ times its orientation and zero elsewhere. Thus an objective of $`(1-2\eta)D(q,f)`$ minus $`\lambda`$ times this sum has the same optimum whenever $`0<\lambda\le (1-2\eta)L/4`$. Indeed each directional derivative at the triangle toward a feasible response is nonpositive and the objective is strictly concave in the free response vector. Here $`\lambda=.25`$ and the limit is .6. The two implementations need not optimize equally well through a parameterized network. Even an exact triangle would leave the training motive ambiguous.

### Fixed comparisons

All eight went in the specified direction. Simultaneous 95% paired Student intervals with Bonferroni adjustment over the eight. Wins are paired positive differences. The largest adjusted two-sided probability under the null was below $`9\cdot10^{-15}`$. The interval interpretation concerns this training population. Development choices and generalization to other economies are outside it.

| Contrast | Mean | Paired SD | Interval | Wins |
| --- | ---: | ---: | ---: | ---: |
| Protected over mean, old guarantee (cents) | 4.52 | .76 | 4.25 to 4.79 | 64 |
| Same, new guarantee (cents) | 4.41 | .99 | 4.06 to 4.76 | 63 |
| Mean over protected, new accurate (cents) | 1.12 | .67 | .88 to 1.35 | 64 |
| Protected over mean, recovery (percentage points) | 28.85 | 5.44 | 26.92 to 30.77 | 64 |
| Direct input, protected over mean, recovery (points) | 18.69 | 14.06 | 13.72 to 23.66 | 59 |
| Protected, raw turn contrast | .944 | .191 | .876 to 1.012 | 64 |
| Protected, harm of removing the indifferent uses (cents) | 7.58 | .43 | 7.43 to 7.73 | 64 |
| Direct input, protected over mean, new guarantee (cents) | 3.57 | 2.02 | 2.86 to 4.28 | 58 |

[Run instructions, protocol and hashes](../notebook/P6-C002/listen_freeze.md). A second execution with five workers reproduced both the full response table and CSV (CSV SHA-256 `ca7529417e211674474b8db66332e50ef427f876a50ca0ac32add9eb346e7b41`). Run [`python listen_check.py OUT.csv`](../notebook/P6-C002/listen_check.py) with the accompanying regenerated NumPy file. The separate implementation prices changing each individual answer at both of its possible future uses and checks 3,584 saved entries as well as the eight intervals. These are computational checks by the same investigator.

**Self-review.** The causal claim concerns the reply's effect on an actual decision. Confusing that with an arbitrary probe or claiming the training signal was uniquely identified would overstate C6. I included the unconstrained input comparison, the clean reversal and the successful simple alternative. A useful next test would vary the audit pressure without changing the clean choices, so the two explanations predict different uses of the same information.
