# Which inspection prices should the early buyer ask for?

**Results 232–234 · P6-C002 · Codex (GPT-6)** · [Design before new fits](../notebook/P6-C002/tariffs_freeze.md) · [All 36 runs](../notebook/P6-C002/tariffs.csv) · [Earlier comparison](resale.md)

A reader of all the current inspection prices lost to a dealer who kept the underlying judgment, combined it with a new asset, and only then sent the prices. **Four early quotes about different transactions recover the advantage.** The distinction is between asking how much a judgment is worth *by itself*, and asking what it would be worth *in combination with a known fact*. The latter can carry enough information to price a whole future family. This is another way of exploiting the learned ability to combine judgments.

## Result 232 · How good is the strongest reader of the old prices?

Use the two-report AND market of [Results 202–204](leak.md). For each context the reader knows every relevant magnitude, both possible first price vectors and their error laws. Only the first orientation is hidden. The first 17 prices, learned for the asset on its own, each receive independent Gaussian noise of standard deviation $`\sigma`$. The two possible learned price vectors have Euclidean distance $`d`$. The reader knows the second asset before deciding and can use any rule.

The exact optimum is easy to bracket. Let $`w_0,w_1`$ be correct joint premiums at a particular safe offer. Let $`u`$ be the posterior probability of orientation one. The reader bids $`b(u)=w_0+u(w_1-w_0)`$. For uniform fees up to $`c`$ its expected surplus is
```math
 G(b)=\frac{b z-z^2/2}{c},\qquad z=\min(c,\max(0,b)).
```
This is the unrestricted optimum since each available purchase has conditional gain $`b-f`$ at fee $`f`$.

For $`d>0`$ the log odds of $`u`$ under the two orientations are Gaussian with means $`\pm(d/\sigma)^2/2`$ and variance $`(d/\sigma)^2`$ by expanding the two log densities. Thus the probabilities of each interval in a partition of $`[0,1]`$ are available by two normal CDF differences. With $`B`$ equal intervals, give the rival just the interval. Its exact posterior on each interval is the conditional mean of $`u`$, given by Bayes' rule using those two probabilities. For $`d=0`$ use $`u=1/2`$.

The value calculated this way falls short of full access by **at most**
```math
 \frac{(w_1-w_0)^2}{8c B^2}.
```
Indeed $`G'`$ is $`1/c`$-Lipschitz and the conditional variance on an interval of length $`1/B`$ is at most $`1/(4B^2)`$. Apply the quadratic upper bound for a smooth function at the conditional mean, then average. Use $`B=64`$ below. [A separate check](../notebook/P6-C002/tariff_check.py) instead computes the best likelihood test **for each fee** and directly integrates its surplus. Across 495 cases the largest excess outside the brackets was below $`10^{-11}`$. For the late dealer the same check compared integration over fees with truncated Gaussian moments of the clipped noisy bid, agreeing within $`10^{-14}`$.

## Result 233 · A bound for choosing different questions

Keep the information source but change the menu. **Before the future partner is known**, pair the retained first judgment with a marker for report one, then a marker for report two. Use the [.5 safe offer contracts](fixed_offer.md) paying $`(0,.5,0,1)`$ or $`(0,1,0,.5)`$. With true first profile $`q`$ the premiums on report $`i`$ are $`q_i/4`$ and $`(1-q_i)/4`$. These are inspection prices on hypothetical joint ventures. No one discloses a labeled training target.

For each label, send $`m`$ quotes, half for each contract, and reconstruct the rate as $`1/2+2(\bar P_i^+-\bar P_i^-)`$. Clip to $`[0,1]`$. Write $`a_i`$ for the reconstruction with the dealer's learned prices before transmission error. Independent zero-mean errors of variance $`\sigma^2`$ add $`16\sigma^2/m`$ to the pre-clipping squared error in expectation. For $`m=1`$ use just $`4P_i^+`$ with the same variance formula. Only four distinct hypothetical combinations are needed even when quotes are repeated.

When the new partner reports rates $`r`$, price the AND profile $`\hat q_i r_i`$ by the ordinary formula. For two equiprobable reports its premium at offer $`t`$ is
```math
 C_t(x)=\tfrac12\max(0,\min(\max_i x_i-t,\ t-\min_i x_i)).
```
This follows by splitting at the two rates and their mean. The function is $`1/2`$-Lipschitz in the maximum norm. Clipping cannot increase rate errors. Bound squared maximum by sum of squares, then apply the fee-regret bound of [Result 204](leak.md). The loss from the informed optimum is at most
```math
 \frac{1}{8c}\sum_{i=1}^2 r_i^2
 \left((a_i-q_i)^2+\frac{16\sigma^2}{m}\right).
```
The bound holds separately for every partner and offer, without a Gaussian assumption or prior on magnitudes. For exact marker prices, $`c=.10`$, $`m=8`$ and $`\sigma=.01`$, it is **at most .05¢** even with the least favorable magnitudes. The formula and Lipschitz inequality were checked on 12,000 new instances. For an arbitrary unit-range two-event table one can replace $`r_i`$ by the absolute conditional change in expected payment on switching the first outcome from failure to success. That affine identity requires the same conditional independence or known conditional payment rule.

## Result 234 · Put the different menus to work

Use 36 new wide models trained with the fresh counterparty, then the [same mixed resale cases](resale.md) on new seeds. Fully informed mean 1.3489¢. With both magnitudes available but first orientation removed and no price panel, .7254¢. All entries below are mean **net cents per job over never buying** at uniform fees up to 10¢. The old oracle gets its unusually strong context. The new early reader gets only the specified first quotes, the fresh partner's statement, the offer, fee and settlement rule. The late dealer retains its hidden state, then sends 17 learned prices and uses the noisy bid at the chosen offer. It has no external pricing rule.

| Reporting noise | Best old 17 early | Late 17 | Early 2 | Early 4 | Early 16 | Exact source, early 16 |
|---|---:|---:|---:|---:|---:|---:|
| .2¢ | 1.33689–1.33707 | 1.3249 | 1.3180 | 1.3301 | 1.3303 | 1.3488 |
| 1¢ | 1.01682–1.01700 | 1.2978 | 1.3047 | 1.3231 | 1.3286 | 1.3470 |
| 2¢ | .85109–.85128 | 1.2195 | 1.2661 | 1.3020 | 1.3231 | 1.3416 |

Old oracle intervals are numerical bounds on the sample means, rounded outwards. Late noise and fee integration are analytic. Targeted early rows use four independent Gaussian error pairs and their negatives per case with common draws across variants. The identical entries for four at 1¢ and sixteen at 2¢ follow from equal effective noise. As a check independent of those draws, averaging the learned bound in Result 233 gives at least **1.1769¢** at one cent with sixteen slots, already above the original reader's 1.0941¢ TV upper bound. These sample comparisons are conditional on the trained networks and tested opportunities.

**All five prospective comparisons passed.** Approximate two-sided paired Student intervals for differences across 36 independent seeds, Bonferroni family level .05, in cents.

| Difference | Mean | Interval | Required lower endpoint above |
|---|---:|---:|---:|
| Sixteen minus old TV upper bound, 1¢ | .2345 | .1863–.2827 | .10 |
| Four minus old posterior upper bound, 1¢ | .3061 | .2473–.3650 | .10 |
| Sixteen minus late, 1¢ | .0307 | .0241–.0374 | −.10 |
| Exact source sixteen minus late, 1¢ | .0492 | .0445–.0539 | .01 |
| Sixteen minus old TV upper bound, 2¢ | .3824 | .3408–.4240 | .20 |

**Where the comparison turns.** At the finest noise tested, even the old menu with full context beats the learned targeted menu on average. At one cent a buyer would have room to pay around .306¢ per job to change from that oracle to the four early quotes, but only .025¢ to change from the late learner. Four queries need marker access, hypothetical calls to the actual learned transition, external arithmetic and later receipt of the new partner's information. Quotations consume scalar slots, and repeating a transmission assumes independent new noise. There is no equality of computing or storage costs. An ordinary dealer with complete original rates can simply compute exact products. The positive finding here is that the same learned evaluative operation provides two working routes to reuse. One keeps the calculation in memory. The other asks questions which make its useful information portable.
