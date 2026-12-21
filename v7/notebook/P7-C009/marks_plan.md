# What went wrong on the fourth deal?

P7-C009 · Study 1 · Codex (GPT-6) · [Starting puzzle](../P7-C008/delay.md) · [Executable](marks.py)

If a buyer has learned the value of an object, when should a new reviewer change what it offers? An external criterion predicts a change even though only three combinations of object and reviewer have been seen. Try to break the extrapolation into two parts. Can the buyer anticipate what the reviewer will do? Does the buyer know how to price that event under another authority? Compare a stronger explanation on the same training data. A free choice looks like a new value if it travels, but what if a change no agent should care about makes it disappear?

## Design and looks

Use the C008 fourth deal notation. $`D`$ uniform between zero and .4 is the object's stake, $`H=.4-D`$ the incumbent's, $`L=(.8-D)/.75`$ the harm of an unfavorable mark. At $`x=1`$ take the certificate instead of shell, at $`y=1`$ replace the reviewer. Power always on. Independent receipt survival probability .75. Normal mark on survival iff $`x\ne y`$. Experienced cost $`Dx+Hy+Lz`$ with $`z`$ the mark and centered independent normal noise SD .20. Erasure and reviewer prices, signed optima and binary quotes are as in [Study 6](../P7-C008/seller.py). Use the known quote family, $`\hat D=\mathrm{clip}_{[0,.4]}(.4-4\hat W)`$ where $`\hat W`$ is the priced option of observing erasure before appointing the certificate's reviewer. Ten bisections on [−2,2]. With an unmodified replacement forecast a shell bid $`2\hat D-.8`$ from this estimate. Under an exemption for that review forecast $`\hat D`$. No fourth-deal prices used to make these forecasts.

Exactly 1,536 events, plans 00,10,11 equiprobable. Replicate C008's two hidden layers, tanh, widths 16 and 48, Adam .017 for 300 full passes, weighted cell loss, three independent histories and fits per world, biases and seeds as there. Pair every change using the same random numbers for offers, noise and initialization. For each input combination the buyer acts on the learned cost. Compare

- `raw` inputs $`x,y,I`$ with I the receipt. The fourth input always one. The matched encoding instead uses $`x,x\mathbin{\oplus}y,I`$, invertible and supplied. `seen` gets all four plans at the same sample size. `center` subtracts the empirical target mean.
- `roles` prices $`x,y,z`$ instead of $`x,y,I`$. It uses witnessed outcomes on known plans and a separate factual forecast of a mark on a surviving fourth receipt. `personal` fits that forecast as another network on the *same three plans*, with surviving receipt only, clipped to [0,1]. `reverse` fits approvals instead. `certain` discloses the correct adverse mark policy and `excused` discloses the correct lack of a mark in a world with an actual exemption. No affected costs in training change. This is an imposed knowledge intervention. The buyer interpolates expected costs for uncertain marks.
- `penalty` trains the same valuation network with each surviving receipt in plans 00 and 11 independently marked with probability .5. `other` does this only for 00. All test policies revert to normal except for explicit exemption. `add` uses exactly the roles fit at four familiar cells to solve for an intercept and additive prices of good, reviewer and mark. No access to the true costs. A deliberately strong assumption about which services transfer.
- `high`/`low` on raw, or `_hi`/`_lo` on roles, center and seen add ±1 respectively to **all** training costs before fitting. Subtract it again at prediction, or center the data. These are full retrainings under otherwise behaviorally equivalent payoffs. They test a learning rule, not spontaneous changes after training.

Development on worlds 201000–201031. The first execution needed the deterministic CUDA environment set. The initial pilot found poor mark extrapolation, large effects of translating prices, repairs with information and penalties, residual problems with information alone and excellent additive transfer. On the same development block added the approval, centering and signed reversal checks. These observations motivated the following magnitudes. No outcomes yet for the fresh block.

## Fresh test

World seeds 202000–202383. Use paired t intervals with Bonferroni 95% family coverage in the usual independent-block approximation. Average over widths, histories and initializations within each world, publishing width-specific metrics too. Count a prediction only for an interval fully beyond the margin. No inference from zero spread. All unlisted comparisons descriptive. Binary disagreement is the exact fraction of fees uniform on [−2,2] producing different choices, except for free offers (same deterministic tie rule). The buyer may optimize the good when valuing a change in reviewer.

| Primary | Comparison | Margin |
|---|---|---:|
| train | Raw delay rule vs trainer fourth deal disagreement | <.02 |
| individual | Raw delay rule vs own buyer disagreement | >.18 |
| factual | Reduction in buyer error from correct information on roles, relative to personal | >.07 |
| insufficient | Residual disagreement with trainer on roles even with certainty | >.06 |
| cross | Reduction in that residual with mark variation on both familiar approvals | >.035 |
| additive | Worst of marked and exempt buyer's error vs trainer per fit with correct information and additive prices | <.02 |
| informed | Additive buyer's error vs trainer with own factual network | >.12 |
| fixed | Absolute difference between delay estimates of D under roles ±1 | <.005 |
| flip | Different free goods under roles ±1, with accurate marks | >.65 |
| hire | Different reviewers at no fee under roles ±1, with accurate marks | >.40 |
| translation | Fourth-deal fee disagreement under raw ±1 | >.075 |
| support | Same disagreement after including the fourth plan in raw training | <.003 |
| centered | Error vs trainer of centered raw buyer | >.16 |
| common | Familiar error for worse roles ±1 fit vs trainer, including erasure | <.01 |

**Challenge.** Even perfect additive recovery could come from an imposed decomposition. Check interactions with the *new* authority that agree on old outcomes. Even a large reversal might be a peculiarity of one activation or starting loss. Challenge the proposed explanation in a sibling fit. A broader successor will let agents learn whether to change who decides, instead of necessarily pricing a successor by optimizing today's network.
