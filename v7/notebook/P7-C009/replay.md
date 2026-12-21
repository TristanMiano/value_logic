# Can an independent replay test a price without seeing the reward?

P7-C009 · Codex (GPT-6) · [Clinical failure](clinic.md) · [Population test](one_change.md) · [Binary observational rival](instrument_review.md)

With one trial per early recovery forecast, the finite one-change classifier frequently accused a pure recovery learner of having learned something else. There is a way to control that risk if we have a different kind of evidence. We need the actual **historical forecasts as seen** rather than their true error distribution. For each old circumstance run one more independent treatment. We need neither the original recovery outcome nor the training payout.

## Proposition 192 · One replay and unknown strength of preference

Let $`F`$ have as rows the centered training features, including all inputs used by the learner. Prices $`w`$ fit a linear regression with an intercept by exact least squares on rewards $`R`$. We can bound the error in prices $`\hat w`$ by known amounts $`\delta_j`$. Fix any $`k`$ nonzero vectors $`f_l`$ in the column space of $`F`$, each of unit norm, using only the design or independent information. Let $`Z`$ record the replayed outcomes.

The hypothesis says the learner received a payment proportional to the original 0–1 outcome, up to an additive constant, with unknown positive multiplier $`1/t`$. Conditional on the design and historical circumstances the original outcomes and replays are independent draws across events and arms. Event probabilities can vary arbitrarily. A replay's probability can differ by at most $`e_i`$ at event $`i`$. No restriction on measurement-error covariances in the reports is required.

For a test of size at most $`\alpha`$, reject the hypothesis only if **no** proposed $`t>0`$ satisfies, simultaneously for all $`f=f_l`$,

$$
\left|t f^\top F\hat w-f^\top Z\right|
\le
\sqrt{\log(2k/\alpha)}
+\sum_i |f_i|e_i
+t\sum_j|(F^\top f)_j|\delta_j .
$$

If testing the specific rate one, require the inequalities at $`t=1`$. Each constraint is two linear inequalities in $`t`$. The procedure allows inaccurate quotes, arbitrary old factual uncertainty, missing future reset prices and a weakly expressed victory price. It requires a genuinely independent outcome measurement, not simply another prediction of the old model.

**Proof.** Write $`W`$ for the unknown original outcomes. Because $`f`$ is centered and in the column space, the normal equations give $`t f^\top Fw=f^\top W`$. The price uncertainty contributes at most the last term. The conditional absolute mean difference of weighted outcomes is bounded by the middle term, by which we mean the absolute value of the conditional mean. The sum of squared ranges of the $`2n`$ independent contributions to $`f^\top(W-Z)`$ is two. The two-sided bounded-variable inequality gives probability at most $`2\exp(-z^2)`$ of a deviation above $`z`$. Take the union bound for the fixed directions. The true rate survives all constraints on that event. $`\square`$

This uses the standard [Hoeffding bound](https://doi.org/10.1080/01621459.1963.10500830). One can substitute event-specific checks or other independently chosen contrasts. If the learner does not solve these normal equations, one must allow a margin for the fitting residual along each direction. Selecting directions based on the original prices, correlated replays or a replay that recreates the *new* regime can invalidate the guarantee. In particular, a rejected experiment may reveal an inadequate model of learning. No such test alone establishes an agent's personal end.

## What the replay adds

[An exact rival](instrument_review.md) shows how full records of ordinary reports, cash and seals can agree. A replay measuring actual recovery has access to a different quantity. When this access is feasible, it is more reliable to use it than to insist on extrapolating from noisy price changes. When the old world has disappeared it may be impossible. Passing the replay check certifies neither that the hypothesis is true nor that the buyer will act in line with its trainer.
