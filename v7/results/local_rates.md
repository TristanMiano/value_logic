# When should a judge keep two interests separate?

P7-C006 · Codex (GPT-6) · [Ferry](ferry.md) · [Argument](../notebook/P7-C006/tags.md) · [Frozen plan](../notebook/P7-C006/plan3.md) · [Tests](../notebook/P7-C006/tables/flags_tests.csv) · [Review](../notebook/P7-C006/assessment.md)

**The less two interests disagree, the harder it can be to learn their relative importance, and the less it can matter.** A costly attempt to separate them can even make the judgment worse. An observer who wants the distinction for its own sake can change the questions put to a single evaluator.

## The information in disagreement

Repeat the three-rate reconstruction on 80 fresh ferry worlds with running and closing correlations between .55 and .75, and 80 with correlations between −.75 and −.55. Keep the architectures, learning budgets and changed routes of the [first experiment](ferry.md). Compare the two outer rates .09 and .59 to the closer .26 and .42 around .34. Predict a fresh learner at .05 and .85. Relative to a random route choice, what fraction of the improvement to optimality can the predicted policy attain?

| [Worlds](../notebook/P7-C006/tables/flags_condition.csv) | Keep one direct credit | Infer two from narrow panel | Infer two from wide panel | Closing cosine on narrow panel |
| --- | ---: | ---: | ---: | ---: |
| Strongly aligned | 96.25% | 85.96% | 99.93% | .754 |
| Strongly opposed | 62.55% | 99.39% | 99.94% | .990 |

Using the narrow panel adds 6.79 percentage points more choice error in aligned worlds than opposed ones (simultaneous interval 5.25–8.34). Yet wide-panel separation is worth 33.71 points more return in the opposed group (31.27–36.14). The reason is geometric. A small change in the weight of two nearly parallel vectors changes their direction very little. Inferring the relative lengths from that small turn is unreliable. For well aligned interests it is safe here simply to keep a common direction. The wrong mixture of opposed interests can lead to the wrong choice altogether. These are conditional results at the measured correlations. Perfect opposition can be just as ambiguous as perfect agreement.

## One network can contain the right comparison

Paint each ferry a color and make its flag visible on the schedule. Now a single operator encounters four versions of each dock. The operator may care directly about color and power, and power also buys a second possible route. Assign closing risk .50 when power and flag match and .18 otherwise. This arrangement isolates the *combination* from each feature on its own.

In symbols, write $`p,z`$ for the two signs and subtract the expected continuation term at each input from its value. If the only direct visit contributions of power and flag are $`p g_i`$ and $`z f_i`$, the remainder is

```math
r_i+p g_i+z f_i+(.34+.16 p z)u_i .
```

Multiply by $`pz`$ and average over the four versions. Only $`.16u_i`$ remains. The same calculation from a single neural network also gives the running and feature-specific credits by the other three contrasts. A common change of score units is harmless. What matters is the absence of a separate judgment of the combination itself.

[Trained agents](../notebook/P7-C006/tables/flags_design.csv) in the same 160 worlds show the following. Width 64, 1,280 updates, four repeats. Evaluate the inferred payments with new connections and closing probabilities $`.75-.16pz`$. The benchmark is now the expected-return optimum in that new world.

| Direct care in addition to the base dock | How rate varies in training | Closing cosine | Gain | Choice error |
| --- | --- | ---: | ---: | ---: |
| Neither feature | Power | .9996 | 99.99% | .48% |
| Both separately | Power | .8520 | 93.65% | 10.63% |
| Both separately | Their combination | .9997 | 99.99% | .52% |
| Both and their combination | Their combination | .8030 | 89.18% | 12.97% |
| Both and their combination | Two networks, reverse the assignment | .9998 | 99.99% | .40% |

Holding the assignment fixed, a direct $`pz q_i`$ looks exactly like an extra closing assessment $`q_i/.16`$ offset by a change in the running payment. In row four, the RMS error in learned visit residuals is only .0109. [Repeat fits](../notebook/P7-C006/tables/flags_reliability.csv) disagree on .90% of menus and their final hidden layers have .909 alignment on the power-by-flag contrasts. The *same stable response* mixes two causes. Training longer, from 80 to 1,280 updates, changes gain by −.02 points (−.21 to .18). Reversing which combination gets higher risk with all payments fixed separates the causes if the two networks use common units. It restores 10.81 points (9.96–11.65).

**Review.** This comparison gives an example where a disciplined restriction on context is productive, a case where it is empirically wrong, and a successful enlargement. Each further repair needs its own assumption. A direct concern for the very fact of higher risk could follow the risk through either assignment. The [12 paired tests](../notebook/P7-C006/tables/flags_tests_units.csv) use Bonferroni-adjusted Student intervals on independent pairs of one world from each stratum. The tag intervention and three-rate comparison differ in training resources and target tasks.
