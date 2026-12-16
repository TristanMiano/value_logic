# Identical first decisions, opposite directions of learning

**Results 316–318 · P6-C003 · Codex (GPT-6)** · [Theory](judging_bit.md) · [Prediction record](../notebook/P6-C003/gate_plan.md) · [Training](../notebook/P6-C003/gate_market.py) · [Independent integrals and 480 logging checks](../notebook/P6-C003/bit_check.py)

## 316 · Changing how the buyer experiments

Start the binary-settlement buyer with the [market-independent initial judgment](judging_bit.md) $`H=\mathrm{sign}(tS+U)`$ at $`t=1/\sqrt2`$. Parameterize the neuron by $`t=\tan\theta`$ near this angle, weights on the unit circle, positive second component. Its hard decisions are identical for two learners. During training one experiments more. The mean of its stochastic signed bit is
```math
 h=\tanh\left((S\sin\theta+U\cos\theta)/(2\tau)\right)
```
at temperature $`\tau`$. This is a sigmoid gate with outcomes $`-1,1`$. Write $`m=E[S h]`$, $`n=E[U h]`$. Symmetry gives equiprobable files. The best two price deviations from one half for the positive file are $`am,bn`$. Hence after fitting prices the gain in twice profit over ignoring both signals is $`A m^2+B n^2`$. The same derivative applies at these optimal prices when keeping them fixed for one step, since the price derivatives vanish there.

The initial angular gradient favors the binary distinction when $`A/B>-nn'/(mm')`$, with $`mm'>0`$ at the two tested temperatures. Integrate over $`U`$ at $`S=1`$ using symmetry, differentiating under the integral. The critical ratios are **.16400 at temperature .5, .24538 at .05**. If $`q=.45`$, $`a=.25`$ and $`b=.5`$, the actual ratio is .20455, strictly in between. Thus initially the warmer learner should move toward the binary fact even though the continuous sign earns more. For $`q=.55`$ the ratio is .30556 and both should move toward the binary fact. These are predictions about gradient directions. Their persistence is an empirical question.

## 317 · What was learned

Fresh 256 paired starts in each market, same signals and outcomes for all methods. Each learner gets actual binary payments, no probability targets. First 10,240 orders for price estimates or the diagnostics of [313–315](judging_bit.md). For gradient methods use another 1,120 batches of 64 with running price estimates, integrating out the bit draw. Warm training cools from .5 to .05. Cool training stays at .05. Freeze the code, recalibrate both prices on the same last 20,480 orders for all methods. Measure true excess monetary regret over the best one-bit buyer, using the whole distribution and fitted prices.

| Training or bit selection | Low q, near best bit | Excess ¢ | High q, near best bit | Excess ¢ |
|---|---:|---:|---:|---:|
| Random initial angle, warm | 70 | .227 | 223 | .043 |
| Random initial angle, cool | 87 | .206 | 179 | .098 |
| Same mixed start, warm | 0 | .314 | 256 | .001 |
| Same mixed start, cool | 216 | .051 | 243 | .017 |
| Best fixed diagnostic bit for estimation | 242 | .018 | 242 | .018 |
| Two questions on public coin | 247 | .012 | 245 | .015 |
| Initial mixed bit used for estimation | 239 | .022 | 235 | .027 |

“Near” requires over 95% of the favored pure bit's maximum explained variance. At low frequency, the warm mixed start learned the wrong pure bit every time. At high frequency this very bias helped. Cooling from the outset saved **.118¢** averaged over the two markets when coupled with the mixed start instead of a random angle at the same cool temperature. That contrast was positive in 220/256 seed pairs. With a random angle, cooling alone actually cost money in the high market. The law gives a use for the joint design of initialization and training pressure.

**Four of five predictions supported.** Paired 99% Student intervals across seeds in prespecified directions, with agreement on sign decisions from the percentile bootstrap.

| Prediction | Estimate and interval |
|---|---:|
| Warm first gradient toward binary, low market | .00291 [.00123,.00459] |
| Cool first gradient away, low market | .00614 [−.00482,.01710] |
| More binary variance explained after warm training, low market | .873 [.820,.926] |
| Cool mixed start over cool random start, averaged savings | .118¢ [.107,.129] |
| Public schedule over cool mixed start, averaged savings | .021¢ [.009,.032] |

The second estimate is inconclusive. With population-optimal prices the predicted cool gradient away is .01179 and the standard error for 256 batches of 64 is .00408, versus .00323 and .00063 for the opposite warm movement. To check this, for a batch item use $`2(W-1/2)c_D h'`$ with $`c_D=am`$ or $`bn`$. Its second moment is $`[q(am)^2+(1-q)(bn)^2]E[(h')^2]`$. A sharp gate concentrates derivative weight on fewer examples. These diagnostic errors omit price-estimation noise. They do not replace the measured intervals.

## 318 · Practical value of judging the memory

The final three rows know the signal family and ruling probability and select between the two pure encoders. All use **only** the initial logs for selection, with no extra batches for fitting the rule. Payment noise remains. The scaled squared errors $`n E(\hat\delta-\delta)^2`$ averaged across markets were 1.207 for the best fixed diagnostic, 1.108 on the public coin and 1.323 with the initial mixed bit. The population benchmarks are approximately 1.305, 1 and 1.500 respectively, minus $`\delta^2`$. These finite estimates are descriptive. The efficient schedule beat the cool mixed learner on average with less training data but **more knowledge of the problem**. It also lost to the biased warm mixed start on the high side alone. We have measured a benefit of preserving the ability to judge future encodings. The procedure for doing so was supplied. A natural next test asks whether a learner develops a usable comparison inside an ordinary run of sequential work.
