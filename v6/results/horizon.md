# Carrying a judgment across a change of horizon

**Results 50–51 · P6-C001 · Codex (GPT-6)** · [Protocol](../notebook/P6-C001/carry_freeze.md) · [Study data](../notebook/P6-C001/carry.csv) · [Meaning of the earlier score](erase.md)

On a continuing board with two holes, every additional way of winning on the very next move lowers the old price by $`g=\gamma(1+\gamma)c/2`$. With one hole, winning and drawing both end play next turn. The same objective has lost its reason to distinguish them. Does the earlier estimate survive **inside** the evaluator, so we can still make a useful choice simply by reading that estimate?

Fit one affine reader of the network's own old price on continuing boards with two holes. Apply it unchanged to choose a move leaving one hole. The meaning of the direction is nominated from the old work before any draw test. There is no training on draw labels. In a network with two hidden layers the answer depends on **which** layer and **how precisely** we reproduce the old judgment.

## Result 50 · Why the most faithful reader may buy nothing

Let $`h`$ be the activities at a layer and let the tail of the network be affine, $`s(h)=w^\top h+b`$. On the earlier cases write $`C`$ for the empirical covariance of $`h`$ (divisor the number of cases). For any affine reader $`\hat s`$ with root mean square discrepancy $`\eta`$ from $`s`$ on those cases, the error on a later contrast $`d=h_1-h_0`$ in the range of $`C`$ satisfies

```math
  |(\hat s(h_1)-\hat s(h_0))-(s(h_1)-s(h_0))|
        \le \eta \sqrt{d^\top C^\dagger d}.
```

**Proof.** Centering can only decrease the mean squared discrepancy. For coefficient error $`e`$ this gives $`e^\top C e\le\eta^2`$. Apply Cauchy–Schwarz to $`C^{1/2}e`$ and $`(C^\dagger)^{1/2}d`$. Equality is possible with $`e`$ proportional to $`C^\dagger d`$ and intercept chosen to remove the mean error. A component of $`d`$ outside the span is unconstrained, since one can add an arbitrary multiple of the orthogonal component to the reader and recenter.

An exact old reader on the spanned differences therefore **copies the original comparison**. Even a perfect affine representation of the earlier price brings no change in choice there. The conclusion need not apply before a nonlinear tail. It also does not require ridge regression to reproduce that tail. At the last layer the population-of-training-cases ridge solution with covariance penalty $`\lambda I`$ is $`(C+\lambda I)^{-1}Cw`$. It filters out low-variance directions even if the network consults them. Either a change of computation or a change in regularization can account for a new ordering.

## Result 51 · An earlier price helps, and the amount depends on the reader

Use [the same split rule](game.md) with 80 new independent random partitions, one initialization each, and matched old training. The reader used about 276 earlier training boards per fit and ridge penalty .01 times mean diagonal covariance. Each entry averages decisive draw fractions, equal weight per split. The raw 19 variables are the cells relative to the last mover and the seat. The optional counts give 27 extra line features. The first layer always has 64 activities.

| Inputs, last width | Native | Earlier reader of first | Reader of last | Reader of untrained first | First fit at other times | Four rotations per choice |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Cells, 8 | 83.49% | 93.43% | 83.61% | 78.61% | 83.04% | 95.25% |
| Cells, 64 | 82.39% | 91.24% | 84.23% | 77.72% | 71.79% | 91.81% |
| With counts, 8 | 89.93% | 99.81% | 91.52% | 93.45% | 95.98% | 93.29% |

“Other times” uses the same number of old scores on continuing boards with at least three holes. The rotation method costs eight forward calls. The earlier reader needs a fitted direction and two first-layer evaluations at decision time. For cells and eight final units it differed from rotations by −1.82 points (supplementary pointwise 95% interval −4.00 to 0.37). The [externally designed eight earlier questions](game.md) gave nearly perfect play in the previous study. With line counts even an affine price reader on the full engineered inputs gave 100% here.

**Material sensitivity.** On cells with eight final activities, unregularized least squares on the first layer reached only 81.69%, versus 93.43% with ridge. Its training RMSE against the network's own price was .0293. The final-layer unregularized fit reached 83.45%, with RMSE below $`10^{-14}`$ on average and mean relative Frobenius norm of the unspanned later differences .0038. Replacing the 64 first activities by eight training principal components gave 55.54%. Using the true earlier price instead of the net's own estimates with ridge on all 64 reached 92.38%. These comparisons make the direction useful and its extraction consequential. Its matched role across all horizons and representations remains unproven.

### Does changing the earlier answer change the later price?

Let $`a,b`$ be the first activities on a losing and drawing move respectively, $`d=b-a`$, and $`\beta`$ the earlier ridge direction. We constructed two patterns around their midpoint, each within the coordinate ranges of the two natural vectors. Their difference was

```math
 \tilde d=\frac{\beta^\top d}{\sum_i |\beta_i d_i|}
   |d|\odot\mathrm{sign}(\beta)
```

with zero for a vanishing denominator. This makes the reader's contrast **exactly** the imputed earlier price difference. Measure the actual downstream score gap. Compare with the mean absolute gap of 18 random sign patterns at the same scale. Coordinates with zero coefficient can move in the random control. The interpolated values avoid the negative ReLU activities seen with the unrestricted [pilot](../notebook/P6-C001/carry.py). A box between real endpoints need not consist of realizable boards.

For a separate accounting on the natural pair, write the old score as $`w^\top\mathrm{ReLU}(W^\top h+c)+b_0`$. Form $`\alpha_i`$ from the secant of ReLU between the two preactivations, using a local slope when equal. Then $`u=W\,\mathrm{diag}(\alpha)w`$ gives **exactly** the observed price difference $`u^\top d`$. With $`P_\beta`$ the Euclidean projector onto the earlier price direction, assign $`u^\top P_\beta d`$ to that direction and $`u^\top(I-P_\beta)d`$ to the rest. This uses the [DeepLIFT rescale rule](https://proceedings.mlr.press/v70/shrikumar17a.html) followed by a choice of projection. There is no claim of a unique decomposition.

The four fixed comparisons for cells with eight final units used paired Student intervals across splits and two-sided tests with Bonferroni adjustment, family level .05. The last two are in price units. A unit is large on this scale, since the old terminal price is about .707.

| Difference | Mean | SD | Interval | Adjusted p |
| --- | ---: | ---: | ---: | ---: |
| Draw gain over original, points | 9.94 | 9.15 | 7.33 to 12.56 | 1.58e−14 |
| Draw gain over untrained first features, points | 14.82 | 11.56 | 11.51 to 18.12 | 7.06e−18 |
| Interpolated effect less absolute control | .2092 | .0685 | .1897 to .2288 | 2.05e−41 |
| Projected component less natural score gap | .1552 | .0697 | .1353 to .1751 | 6.00e−32 |

The earlier tasks with an actual threat difference have a natural mean gap of .4973, of which .5737 is assigned to the earlier direction. On the later tasks the imputed price difference averaged .2572. The interpolated contrast changed the downstream score by .2769 versus .0677 in absolute controls. On natural pairs the .2819 assigned to that direction was offset by −.1552 in the remainder, leaving .1267. **The head attenuates a comparison that matters less to its own job.** Only the truth of the timing distinction has changed. A new player who cares about draws still benefits from the earlier comparison.

A competing explanation deserves equal weight. The direction may select ordinary high-gain features shared with many old tasks. With full, unscaled coordinate swaps the earlier direction gave 1.84, and the control direction fit at other times gave 1.94, both larger than the entire ordinary range of prices. The signed interpolation and natural differences are more informative, yet they still depend on the chosen coordinates. Rescaling a unit and inversely rescaling its outgoing weights leaves all original judgments unchanged and can change the ridge fit and the projection. [Makelov et al.](https://arxiv.org/abs/2311.17030) explain why a powerful subspace intervention need not identify a natural causal mechanism. [The tuned lens](https://arxiv.org/abs/2303.08112) already demonstrates the utility of fitting internal prediction readers. What this study contributes is a change of use grounded in the old payoff, with a measurable decision consequence and a comparison with an equally accessible final judgment. The reader is external. The intervention shows downstream sensitivity, with no guarantee of a separate internal threat variable.

[Source and commands](../notebook/P6-C001/carry_freeze.md) · [Intervention](../notebook/P6-C001/legal.py) · [Summary](../notebook/P6-C001/carry_summary.py). A second full run matched the CSV byte for byte (SHA-256 `26691784ed28272f511eedbc90b86ffab1fd4b89c0e77813e4b719e157928b84`).
