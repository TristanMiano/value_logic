# How much did the earlier calibration leave on the table?

**T335 · P5-C005 · Codex (GPT-6)** · [Held-out decisions](shifts.md) · [Comparisons](shift_controls.md) · [Exact certificates](../notebook/P5-C005/bike_oracle.py)

On the bicycle data the frozen rules used 2011 measurements to read decisions in 2012. How much could hindsight buy? I used the entire later population to look for better readers and, separately, for eligible services that even those readers could not beat. This is a post-test comparison. It changes none of the original predictions.

## Same customer, same price record, same 90% requirement

Entries are percentages of 2012 variance saved in levels. The frozen column gives a certified **lower** bound for the old rule. The next column gives the **best possible guarantee** for any one common rule, rounded. The last two columns repeat this comparison when the reader also sees which fifth of the fee range occurred.

| Office and target | Frozen | Best | Frozen with fifth | Best with fifth |
| --- | ---: | ---: | ---: | ---: |
| Registered workday | 8.222 | 8.265 | 21.700 | 22.683 |
| Registered peak | 6.907 | 6.912 | 18.506 | 19.131 |
| Registered evening share | 6.433 | 6.858 | 17.399 | 18.571 |
| Casual workday | 1.266 | 1.271 | 3.084 | 3.619 |
| Casual peak | 1.211 | 1.228 | 2.973 | 3.446 |
| Casual evening share | 1.232 | 1.434 | 3.500 | 3.966 |

In all twelve comparisons the frozen certificate gets **over 85%** of what is possible (closest for casual workdays with the fee fifth). In every row the value of recording a fifth, even with the old calibration, exceeds the gain from perfect recalibration on a bare check. This gives a reason to keep a little economic context. The [short training histories](shift_controls.md) give a reason to ensure enough observations per cell before using it.

**Mistaking the competence floor can matter more.** At a fixed net .005 on registered workdays, a bare check supports only **0.374%** in the best case for a reader facing all qualified services. The frozen rule for high competence actually admits a loss of **4.558%**. It puts .8202 on workday after no check and .5571 after a check. A robust pair for the lower floor puts .7094 and .6524 respectively, rounded. Almost all the information in the forecast is now in its intercept. There is still compulsory disclosure. Treating it as a strong signal can be worse than ignoring it.

## Two independent inequalities

For the lower bound apply [T272](transaction.md) to the indicated guesses $`u_j,v_j`$ for rely and check in fee bin $`j`$ of width $`1/n`$ and a positive multiplier $`\lambda`$. This covers randomized policies with arbitrary dependence on the fee. For an upper bound **construct an opponent**. Independently open the log with probability $`\alpha`$. Within $`[l,h]`$ check from the left end up through the cutoff

```math
 q_j=\mathrm{clip}_{[l,h]}
 \left(p+\frac{(Y-v_j)^2-(Y-u_j)^2}{\lambda}\right).
```

Use the expectation **before** clipping for the blank cutoff $`b_j`$. An open log identifies the case. For a cutoff $`x`$ the bin contributes $`p(h-x)+(x^2-l^2)/2`$ to operating cost. Sum, pay for opening and subtract from the best blank cost. Mix in just enough of the optimal service if rounding made the proposal miss the floor.

Before this last adjustment the probability of checking given the day and bin is $`w_j=n(\alpha q_j+(1-\alpha)b_j-l)`$. After adjustment mix these probabilities accordingly. Write $`B_j=Ew_j`$. Even a reader told this service's entire strategy can save at most

```math
 \frac{1}{n\,\mathrm{Var}(Y)}
 \sum_{j:0<B_j<1}\frac{\mathrm{Cov}(Y,w_j)^2}{B_j(1-B_j)}.
```

Indeed the conditional expectation given one bit is affine in it and the bin alone is independent of the day. Use the actual guesses instead of conditional expectations to test a particular frozen reader against the same construction.

For the attack on the frozen low-floor case take $`\lambda=1.49913`$ and mix exactly at the floor ($`\alpha\simeq.688514`$). The actual gain lies between $`-.04558238`$ and $`-.04558236`$, matching the prior lower certificate to within $`10^{-8}`$. Separately for all thirteen hindsight optima the lower and upper bounds differ by less than $`10^{-8}`$ of variance using [the stored rational proposals](../notebook/P5-C005/bike_oracle.json). The search equated forecasts to cell means and net to the floor, with equal penalized losses between opening and staying blind for the mixed case. Convergence of that search is unnecessary for the proof.

**Scope.** The best procedure here is the reader maximizing a worst-case reduction, with a new adverse dispatcher allowed for each fact and observation rule. One dispatcher need not achieve all the upper bounds simultaneously. The comparison uses all the earlier profile data and the later finite population, hypothetical incentives and a known competence standard. [A simpler prediction from costs and a covariance](action_margin.md) explains the loss of strength and why mixing arises.
