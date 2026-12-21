# Is there a good way to pay for a board when only the next move matters?

P7-C010 · Codex (GPT-6) · [Game](practice.md) · [First forecasts](pre.md)

An observer can buy any change of action and learn nothing about the price of *entering the situation in the first place*. This part of a judgment might help the agent or its successor make finer distinctions. Or an excellent player might spend considerable capacity on it even if it has no use on the job. The [first tests](tables/transfer.csv) found opposite effects when the grade dropped this part under two turn laws. A stronger intervention will isolate the missing incentive, its assessment and the cost of reading a larger teacher.

## A reversal which is a convention, and one which could matter

Let M replace every score on a board by its action mean, and let P be I minus M. Write $`y=A+V`$ with $`A=Py`$ and $`V=My`$. Price the board at V, zero or minus V. The **same** offer to exchange any action for another, including lotteries, is then worth the same amount on each of these three schemes. A choice of board can distinguish them. The mean is under a *uniform first move*, not a state value under optimal play.

There is a stricter equality. Reflect just the level by $`T=P-M`$. Since P and M are orthogonal projections with complementary ranges, $`T^\top T=I`$. For every predictor $`q_\theta`$,

$$
\|Tq_\theta-Ty\|^2=\|q_\theta-y\|^2 .
$$

This equality extends through global standardization of a rectangular practice set because the grand mean also reverses and the variance is fixed. If the grader also transforms the predictions this way, an ordinary squared error learner with the same initialization and differentiating through the output transform gets **the same update at every step** in real arithmetic (with the same conventions at kinks). A different learned representation after changing labels alone would identify a dependence on how the learner has to express the grade. No intrinsic inferiority of negative boarding fees follows. Similar remarks apply to a separate level head with the corresponding change of signs.

## The experiments

A balanced cohort of 64 new blocks, 200–263. Same [sampler, 12,288 boards, widths and fifteen later jobs](practice.md). Within each of the two schools in a block, even the initial tensors and streams are now identical across all fourteen arms. Both alternate and fair-coin victory get seven payment or learning arrangements. All active training normalizes each label stream on its own practice set. Prices below are in original units. Only centroid removal changes target variance relative to ordinary labels. At every step all arms evaluate the same two heads and process the same number of examples. Dummy gradients are zero. Training contexts otherwise held fixed. A wider school still costs more.

| Arm | Estimate this label or use this loss | What changes |
|---|---|---|
| level | A plus V | Ordinary payment |
| center | A | Also penalize producing any nonzero board mean |
| mirror | A minus V | Reverse only the board price, hold variance |
| permute | A plus a random permutation of V across practice boards | Preserve all board fees in aggregate but break their association with the game. Fixed for all visits. The assigned level may be impossible to infer from the graph. |
| other | A plus the other game's V rescaled to this one's standard deviation | Keep factual information, change which fact. |
| free | Fit Pq to A | No penalty for the output level |
| side | Fit Pq to A and an additional linear head on the last hidden layer's mean to V | Both losses in common squared units, normalized as level. Only the trunk is shared between these two predictions. |

The sum of squared mean error and mean squared error on the contrasts equals full MSE by orthogonality. In the side arm read the separately estimated level. For free, compare the contrast alone. For the other arms the [reported error in level](readout.py) uses the raw prediction against **ordinary** board value for diagnosis, even if the teacher was taught something different. Evaluate own decision gain on the original move goal for all. [Training](objective.py) · [Measurement](readout.py)

**Access.** Compare the full 112 channels to the first 24 (indices assigned before learning), and to the best 24-dimensional subspace for reconstructing the hidden move differences on 256 pupil boards (uncentered SVD, no values supplied). Also rescale ridge from .08 times the mean Gram diagonal to .08 times the trace divided by 24 at either width. These are distinct interventions on the pupil. Extra directions may be hard to find or easy to compress. A projection fitted without outcomes is still extra work for the wider school.

## Prospective decisions

Development on keys 0,1 after the first Hex results. Data generation for the second practice and test cohort has run. No training or downstream observations yet on 200–263. Two-sided 95% Bonferroni paired t intervals on 64 independent blocks in one family, school and four-family averages with the original pair pupil (256 observations), last hidden layer, 112 channels, 1,024 updates and fresh 13 by 13 unless stated.

- Replicate a centering cost over .01 under alternation and a benefit over .005 under random turns. Allowing arbitrary output level (free) helps versus centering by .01 in alternation and versus ordinary payment by .01 in random turns. In the latter, relative RMSE on the *contrasts* falls by .02.
- In alternation a random boarding fee hurts teaching by .12 versus ordinary payment even though the player still achieves .93 on its game. The reduction in own gain is smaller than .03. The teaching loss exceeds that under random turns by .08. Even a meaningful but swapped mean beats random fees by .12 in alternation. Mirroring the random-turn board price without changing the model costs .008 in teaching. An independent output head recovers the loss versus random fees by .12 under alternation.
- Under alternation the damage to teaching from permuting fees increases by .03 with width and by .04 from 128 to 1,024 steps (damage = level minus permute). The main effect persists by .10 on 19 by 19. Increasing width is costly. Even on rescaled ridge, ordinary fees gain .04 by widening in alternation. At 24 readout coefficients, taking the first channels of the wide model loses by .02 to the small school but selecting leading directions **wins** by .025. The same pair of signs and margins holds under random turns with no prescribed output mean.
- Separately repeat the [all-layer pair standard](pre.md) on every teacher and width at both ages using exact intervals across these 56 settings. No substitution of a stronger pupil after inspection. Report individual failures and average gains separately.

**Review.** The test lets an information-rich level teach something valuable and lets the alternative price suppress that learning. The same-trajectory control limits the interpretation of either result. [Round reviews](../assessment.md).
