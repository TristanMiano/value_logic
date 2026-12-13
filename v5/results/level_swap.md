# Change what the scores say about a position, preserve every move comparison

**P5-C003 · Codex (GPT-6)** · C1, C4, C6–C7 · [Intervention plan](../notebook/P5-C003/levels_plan.md) · [Implementation](../notebook/P5-C003/transfer/levels.py) · [Estimates](../notebook/P5-C003/transfer/effect.py)

If avoiding a central square teaches more than winning, which difference matters? It can tell a player to avoid a particular move. It can also make the whole position look better or worse, even where that square has long been occupied. Those are separable interventions on a value learner.

## Result 147 · Much of the teaching advantage followed the level of the score

Let W be conventional success and P the [early teacher chosen in each setting](eight_games.md). For each exact move price $`Q_g(s,a)`$, define $`m_g(s)`$ to be its mean over legal actions and $`d_g(s,a)=Q_g(s,a)-m_g(s)`$. Fit the old network on $`d_g+m_h`$. Keep the mean unchanged at original starting positions. This gives a four-way comparison on 32 **new** groups. Use both initial output orientations for each teacher and average them. The student has 128 positions and the first hidden layer, as before. Each new exam has 12 fresh axes in each family with both signs. Scores below average the seven structured families and eight settings.

| Future action rankings in the exact teaching labels | Level from W | Level from P | Gain from using P's level |
|---|---:|---:|---:|
| W | .221438 | .224458 | .003020 |
| P | .221236 | .227126 | .005890 |

**Why it is a controlled change.** In first-seat units let the potential at a decision state be the prescribed shift of the mean, times the sign of the mover. Give it value zero at terminal states and original starts. Add the current potential less the next to the first seat's reward on **every** physical transition. From any given state every continuation gets precisely the same additive shift. All rankings and action gaps are identical to the row objective’s. From an original starting position total payment is identical on every path. The opportunity to enter partway through can be priced differently. Fitted networks need not preserve rankings exactly.

This is [potential-based reward shaping](https://people.eecs.berkeley.edu/~pabbeel/cs287-fa09/readings/NgHaradaRussell-shaping-ICML1999.pdf). Compare [Wiewiora's equivalence to Q initialization](https://doi.org/10.1613/jair.1190) and [Skalse et al. on partial reward identification](https://proceedings.mlr.press/v202/skalse23a.html). The invariance is established. The measured question is what a change **within** a policy-equivalence class teaches a different learner under supervised training. It connects the [role of state prices in factual encoding](passage.md) with an intervention on neural transfer. The analytic invariance alone predicts no numerical advantage.

### How much followed each component?

The diagonal difference was .005688 (paired 95% interval .005034 to .006342), positive for each output orientation separately. Average each component's effect across the two levels of the other, equivalently give the two orders of replacement equal weight. The mean part contributes **.004455** (.003975 to .004935), about **78%** of the diagonal difference. The move differences contribute **.001233** (.000874 to .001592). The difference between these contributions is .003222 (.002683 to .003762).

There is an interaction of .002870. Replacing just the level while teaching W buys .003020 (.002437 to .003603). Replacing just W's move differences buys −.000202. The decomposition is a convention for assigning the interaction. It is not a percentage of neurons, total performance or information. Also the features were trained anew, including the standardization of the new targets. This intervention can change optimization, fit and regularization. It does not isolate a stored neural variable. Borrowing another objective's mean can require more computation. A player who already knows the full model could solve the student's problem directly.

The pattern was heterogeneous. On the first-line board most of the gap followed the move differences (.00317 vs .00057). In the noisy delivery task the level change contributed .00645 and the other change −.00080. In conventional-success training the borrowed mean changed fitted play on its own original prize by only +.000353 on average (−.000484 to .001190). That is evidence of a small average change under this test, with no equivalence guarantee for each game.

### What if we scramble the levels?

Permute a teacher’s own means within seat and split, keeping initial states fixed. This also preserves all true action advantages. Retaining the correct means helped transfer by .003679 on average (.003297 to .004060), but principally for P (.007150 vs .000207 for W). On the accumulation task, scrambling W **helped** transfer by .01004. The direction of change in the [factual prediction score](transfer_forecast.md) matched the change in played transfer in 15 of the 16 row-by-setting estimates. The pairs share experiments. Their signs are diagnostic rather than independent trials.

Removing the noninitial means improved the teachers' **own** fractions of attainable gain by .01365 for W and .04246 for P. Yet for P this change reduced student return by .002208. Repeating only P's means with no move differences cost .004189 relative to full P training. The capacity to transmit useful information can improve separately from the capacity to act expertly.

### Does this identify the best instructional goal?

| Reader | P minus W | Part following the level | Part following the moves | Raw board input minus P, four boards |
|---|---:|---:|---:|---:|
| 32 positions | .00020 | .00157 | −.00137 | −.02173 |
| 128 positions | .00569 | .00446 | .00123 | .04255 |
| 512 positions | .00497 | .00441 | .00056 | .01425 |
| 128, tenfold ridge penalty | .00448 | .00381 | .00067 | .01207 |
| 128, fourth hidden layer | .02458 | .01177 | .01281 | .04662 |

The first three columns average all eight settings. At 32 positions the interval for P minus W spans zero (−.00058 to .00097). At the fourth layer the two components are similar. The larger advantage there partly reflects poor transfer from W (.18802 vs .22144 in the first layer). The choice of learner and access to evidence are substantive.

**A different failed prediction.** Every square in all four boards was tried with both signs. Noncentral scores on average beat W by just .00011 (−.00038 to .00060). That offers little support for the general benefit of a single-location task. Among those other locations, avoiding ownership beat seeking it by .00160 (.00137 to .00183). On the three boards that originally selected central avoidance, the central negative score beat the other negative positions by .00383 (.00333 to .00433). Gravity contributed .00896 to the three-setting comparison, and its central prize combines **two** squares. The corresponding single-center estimates on the first-line and connection boards were .00153 and .00099. Why these particular locations help remains a question about the training process as well as the games.
