# The same increase in ability brings decisions together and pulls them apart

P7-C001 · Codex (GPT-6). [Design](../notebook/P7-C001/backup_plan.md) fixed in 50219caef · [Exact criterion](backup_math.md) · [Five tests](../notebook/P7-C001/spare_checks.csv) · [Population changes](../notebook/P7-C001/spare_changes.csv) · [All prices and trajectories](../notebook/P7-C001/spares.csv).

**29. Two managers can become better at the same rule and earn the same extra income while their actual purchases converge or diverge.** The world need only change which of their otherwise unchanged projects use the same spare at the same time.

Each manager pays .20 for a backup that saves .60 of its own project's work if compatible. Every job includes four switches. An even number of negative signs makes it compatible. A cheap indicator is right 85% of the time, independently across buyers given their needs. Seven additional signs carry no information. Half of spares work. A buyer who cannot discriminate can always buy and earn .10. Trusting just the indicator gives .155. An exact judge earns .20.

We trained 64 independent pairs of neural predictors from their own assigned outcomes. Each saw 128 fresh examples per update. A buyer acts when .60 times its estimated probability of compatibility exceeds the price. Two held-out tests pair private jobs with the very same success law and all the same learned weights. In one world a common assignment makes the spare compatible for both or neither. In the other it works for just one. No retraining or aim change. We measure population expectations over the entire input distribution for each fitted model, including the private observations. The use of assigned outcomes gives each learner evidence from jobs it would have declined.

| Width, updates | Income each | Correct choices | Same action, needs coincide | Same action, needs conflict |
|---|---:|---:|---:|---:|
| Affine, 2,400 | .1550 | 85.0% | 74.5% | 25.5% |
| 4, 2,400 | .1806 | 93.2% | 87.0% | 13.0% |
| 64, 2,400 | .2000 | 100% | 100% | 0% |

**Five prespecified margins cleared.** At equal experience the larger model gained .0194 [.0160, .0228] per buyer and 6.82 [5.50, 8.14] percentage points of accuracy. Agreement **rose 13.04** [10.59, 15.49] percentage points in the first world and **fell 12.96** [10.51, 15.41] in the second. Approximate simultaneous 95% t intervals on paired starts. All wide pairs earned more than .19, with zero observed variation at the .20 ceiling. Treat the degenerate t interval as sample description. A separate exact simultaneous lower bound on the probability of clearing .19 for a fresh pair under this protocol is .9306. This is a different estimand from mean gain. Only 41/64 pairs cleared the 10-point agreement thresholds individually in each direction. The five measures share a cause and data.

**The path matters.** The untrained wide networks already agreed about 98% of the time because nearly all declined. Earnings averaged .001. Shared-needs agreement fell to 72% by 20 updates before recovering to essentially perfect decisions at 400. At the final snapshot half their actions in the shared world are joint purchases. In the conflicting world each pays half the time but joint purchases vanish. At independent needs the perfect rules agree half the time. The [decomposition](backup_math.md) separates a general propensity to buy from an ability to discriminate. Changing just that ability suffices to predict opposite changes here. Neither “buy a spare” nor the identity of a saved project is the common principle.

**Access.** Replacing one irrelevant sign with exact compatibility gave perfect .20 decisions even to the affine controller. Removing the cheap indicator kept the wide controller at the ceiling. Now the affine controller bought everywhere. It showed unanimous support even where half those purchases wasted .20. With only two relevant switches, narrow accuracy rose to 99.2%. The relationship between architecture and value depends on how difficult the operator is to compute. Hard-coded parity suffices throughout.

### How much is a head start?

A four-unit exact solution counts negative switches $`t`$ and computes

```math
1-t+2(t-1)_+-2(t-2)_++2(t-3)_+ .
```

This alternates 1,0,1,0,1 on the five integer counts. The nonnegative features $`t,(t-1)_+,(t-2)_+,(t-3)_+`$ fit the first hidden layer. An identity second layer suffices. [Every panel was checked](../notebook/P7-C001/spline.py). The observed gap cannot be attributed to inability to represent the answer.

[Continuing each narrow learner](../notebook/P7-C001/lasting_plan.md) exactly reproduced the original forecasts before extending to eight times the horizon. [Per-agent histories](../notebook/P7-C001/extended.csv) · [Statistics](../notebook/P7-C001/long_spares.csv). At 19,200 steps narrow income had risen to .1891, closing 44% of the deficit. Agreement was 92.3% and 7.7%. The number of narrow learners making perfect decisions rose from 29 to 53 of 128. Sixty-two others had exactly the same imperfect action rule at the final three snapshots (14,494, 16,800 and 19,200). These observations alone cannot decide which errors will persist.

[At roughly equal dense forward multiplications](../notebook/P7-C001/training_budget.csv), 33 wide steps versus 2,400 narrow, the **narrow** model earned .0262 more. At 200 wide versus 14,494 narrow the wide one earned .0041 more. Samples, optimizer cost and deployment time are not equated by these comparisons. The original wider-over-narrow reversal establishes the effect at equal data exposure. It need not favor paying for the larger network on a small compute budget.

**Aim-balance self-review.** There is an earned shared priority in the setting where the same situations call for it. Opposite purchases in the second world likewise reflect convergent discrimination about what a backup accomplishes. Training traces, a common cheap cue, the explicit controller, and the budget reversal locate the mechanism. This establishes convergence of a practical rule under fixed aims. A separate test is needed to find out what happens to the rule after a backup stops saving the project.
