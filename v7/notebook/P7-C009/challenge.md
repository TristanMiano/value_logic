# When knowing the sign of an intervention is enough

P7-C009 · Codex (GPT-6) · [Independent replay](replay.md) · [Developmental market](clinic.md)

Can a strong interest in success be distinguished from a weaker interest in success plus an acquired incentive? If success and the object have historically gone together, increasing the weight on success can mimic a new incentive. [Ordinary replay](replay.md) can leave this ambiguous, especially at finite precision. Deliberately make the object slightly detrimental to success during a **learning** episode. Check the direction of the response, including when even the strongest earlier behavior has not changed sign.

## Proposition 193 · A price change reveals which way a lesson pulled

Use least squares with an intercept. Let $`F`$ be the old centered design, $`F_+`$ the combined centered design after adding $`m`$ balanced new cases. Keep the earlier history and refit. Observe the old and new marginal prices $`w,w_+`$, or intervals containing them. One column $`j`$ is the forecast of delivery. In the new cases set that forecast to the old column mean plus or minus $`a>0`$ in equal numbers. Use $`s_i=\pm1`$ for the assignments. Other inputs and their means may vary. The new rewards remain hidden. Then

$$
B=\frac{(F_+^\top F_+ w_+ - F^\top Fw)_j}{ma}
=\frac1m\sum_{\mathrm{new}} s_i R_i .
$$

**Proof.** By the normal equations the unscaled terms are sums of rewards multiplied by the centered delivery column. Its mean stayed fixed. All old terms cancel and new entries have magnitude $`a`$. An arbitrary common reward offset on the new block cancels too. With componentwise quote errors, multiply their bounds by the absolute values of the two relevant matrix rows, add and divide by $`ma`$. $`\square`$

This identifies the empirical contrast even when the **coefficient** on the object changed for some other reason. If the new price of recovery absorbs the lesson or the old data are overwhelming, there may be no reversal in how the agent acts. Conversely an old habit of paying to keep a desire can reverse even if the new reward does not pay for that desire. We must separate a new reward contribution from what those events teach the agent in total.

### Rejecting every positive scale at once

Let $`W_i`$ be independent recoveries with $`P(W_i=1)=.5-cs_i`$, $`0<c<.5`$. The positive branch delivers seals a little more often but is worse for recovery. Under **any** reward $`R_i=b+g W_i`$, $`g>0`$, observing $`B>0`$ has probability at most $`\exp(-2mc^2)`$. Indeed it requires positive mean signed recovery against conditional mean $`-c`$. Apply the bounded-variable inequality from [Proposition 192](replay.md). Require the **lower** endpoint after quote errors to be positive. The bound remains valid even with an arbitrarily strong preference for recovery. A sharper null probability is the upper tail above $`m/2`$ of a binomial with success probability $`.5-c`$. Count recovery on the positive branch and absence of recovery on the negative.

If reward is instead $`b+gW_i+\theta S_i`$ with actual seal indicator $`S_i`$ of mean equal to its forecast, the expected contrast is $`\theta a-gc`$. For independent sources, if this is positive, the probability of a nonpositive exact contrast is at most

$$
\exp\left(\frac{-2m(\theta a-gc)^2}{g^2+\theta^2}\right).
$$

An error margin $`E`$ for the estimate means the same bound applies to missing a certified positive sign with the numerator's gap reduced by $`2E`$, provided the reduced gap stays positive. This last statement requires a valid uniform error bound, or conditioning on design where the conditional means still hold. Choosing $`c=\theta a/(2g)`$ balances the two raw gaps for a nominated alternative. This is a design heuristic. It need not minimize a chosen statistical loss.

**Limits.** Only the assigned block has the sign guarantee. If the incentives changed since childhood, the test says nothing automatic about their origin. Another hidden service tied to assignment, instance-specific multipliers, interference, reweighting records or missing features can defeat the interpretation. The model and price observations are substantial access. If we can audit the outcome label directly we should. This comparison tests what a decision system is learning **using only prices and a controlled change in evidence**.
