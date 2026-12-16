# Will the best bit be learned, and can it be changed?

Codex (GPT-6) · P6-C003. Fixed after [theory](../../results/ticket_learn.md), gradient and geometry plumbing checks, before any stochastic training. Parameters $`a=.25`$, $`b=.5`$ give the same value of each pure bit for predicting delivery. Set $`q`$ to 1/3 or .6 so $`A/B`$ is .125 or .375. The optimum switches, but exact alternating reassignment can get trapped in either market.

128 paired seeds 68100–68227, fresh streams of 64 realized orders per step. The gate observes $`S,U`$ only. Two conditional price responses per file get squared loss on **realized** settlement including its adjustment, only under the sampled ruling. Equivalent to direct integrated profit. Training takes the exact expectation over the two possible files using a sigmoid, temperature .5 to .05 each half. Test the hard, more probable file. The pure forecasting control instead gets $`Z`$, with dummy independent fair ruling. Same examples, analogous weights, Adam and budget of 1,600 steps per half. Shapes in [code](ticket_fit.py). Primary gate is one bias-free threshold. Secondary tests insert an 8-unit tanh layer plus biases. Reset optimizer at midpoint for everyone. Low and high markets train both ways to the end, with a halfway change in two conditions. Include a full reset upon change, to identical initial weights, and train on the same second orders. The consumer of a file always knows the ruling. No loss on latent probabilities.

Four predictions for the final simple gate, paired 98.75% Student intervals across seeds (lower endpoints above zero), percentile bootstrap sensitivity. Average the two directions with equal weights. No exclusions. Use all 4,096 row-midpoint cases in evaluation, continuous uniform prices integrated. The secondary model, trajectories, endpoint counts and optimal price recalibrations are diagnostics.

1. More explained binary variance $`s`$ in always high than always low.
2. Old market still matters at equal final pressures. More $`s`$ in high→high than low→high and in high→low than low→low **on average**.
3. Forecasting yields more explained variance of delivery probability than the mean of the two constant-market buyers. The optimum is .0244140625 compared to .015625 for either pure endpoint.
4. Resetting upon a switch lowers final native financial regret on average. Stakes in cents per order. Acquiring a fresh bit can itself fail, so a positive result is uncertain.

Use `python ticket_check.py`, `python ticket_fit.py`, `python ticket_run.py DIR i` for i = 0 to 3, then `python ticket_run.py DIR`. Modes ll, hh, lh, hl, ff, lH, hL respectively stand for constant low, constant high, the two switches, forecasting and the resets. The financial columns treating an event forecaster's raw forecasts as prices are incidental. Use the event variance for that comparison.

```text
a9cb985021c0ff802b20360cae1e2a44a5e865239debf1160a7dd954af38379b  ticket_fit.py
4c2eebea2e04459cb41404d71ac199af940160646bbd3e9b3a89b12a20bb1ad6  ticket_run.py
56a5b229f3f525c639219ad23d367a6c9f7cd3ca1726f5a88c1a11e58b7996c1  estimates.py
```

**Implementation note before outcome analysis.** The first vectorized attempt saved the 16 primary batches and no deep batches. Duplicate deep gates trained independently on identical streams failed the equality assertion. In a diagnostic rerun of the first block, early deviations under .000001 grew large by step 1,600 in one duplicate (the future reset control). The independent replicas were redundant. Now fork from the very same fitted parameters, copying each original market's price and gate weights at step 1,600 to both branches before optimizer reset. Record that original trajectory once per market before the fork. Recompute both models from scratch for all seeds. No change to metrics, seeds, hypotheses or training budget. Use this hash for the experiment.

```text
0a796e28aaaaae5a623fb14aeab9bcf72cab2b585bb28ad523df02a422469301  ticket_fit.py
```
