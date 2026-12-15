# What was already there before training?

**Results 142–143 · P6-C002 · Codex (GPT-6)** · [Original task and measurements](book.md) · [Exploratory control](../notebook/P6-C002/feature_plan.md) · [Precision test](../notebook/P6-C002/precision_freeze.md)

A reader given the wider buyer's hidden state nearly matched the ideal buyer on cancellation cases. Repeating the measurement **before the buyer learns** changes what that observation can support. A precise enough outside reader already had almost everything it needed. The two-coordinate memory told a different story.

## Result 142 · Learning to store versus learning to use

Use exactly the 48 [earlier devices](../notebook/P6-C002/diagnostic_freeze.md), network initializations and training draws. The follow-up was motivated by the original results. All amounts below are mean **net** cents per dollar relative to optimal use of all readings without a check, on paired canceling records and a uniform new offer. The ideal gain was 3.541¢. Fitting the outside readout always uses the old booking prices. Even the untrained features receive this calibration. Only the native head column bypasses the fit.

| Pooled coordinates | Native head | 32 calibration records | 256 | 16,384 |
| --- | ---: | ---: | ---: | ---: |
| Two, initialized | −.012 | −2.731 | −2.911 | −2.863 |
| Two, trained | 2.925 | 2.848 | 2.851 | 2.846 |
| Ten, initialized | −.010 | 3.516 | 3.526 | 3.526 |
| Ten, trained | 3.241 | 3.525 | 3.532 | 3.533 |
| Two, fixed sum and gain-weighted cubic sum | — | 3.521 | 3.517 | 3.518 |

The fitted readout is least squares from the memory to the two logit totals inferred from old price labels. A negative number means the fitted policy would be better off using the ideal no-check fallback. The experiment uses the fitted policy even when the fitting extrapolates badly. The smaller calibration budget is **additional** to the full training budget of the trained networks.

With all calibration records the two-coordinate trained advantage over its own initial features was 5.710¢ (descriptive paired 95% interval 4.747 to 6.672), positive on all 48 devices. With ten coordinates it was **.006¢** (−.001 to .013), positive on 26. Training improved the native computation on all 48 in both widths. Replacing the wide trained head by the linear calibration improved every device again, by .292¢ on average. Simply regressing from its two final outputs converted to logits achieved only 1.990¢ with all calibration records.

**Interpretation.** An expressive random basis can carry highly useful facts without learning how to use them. A tight random memory tends to lose this opportunity, and the right prior choice of just two nonlinear features can protect it. The training effect on the narrow network is relative to its initial state. It does not establish that the network discovered the only efficient representation. With the wide memory, the old head's improvement and the [interventions](book.md) carry more weight than high external recoverability.

[Run the paired control](../notebook/P6-C002/feature_controls.py) · [Seed scores](../notebook/P6-C002/feature_controls.csv). Recomputing the two pooled networks on all 48 units recovered the original two-coordinate headline, calibrated result and ideal reference within $`10^{-8}`$ dollar on each unit.

## Result 143 · Storage makes the difference measurable

Suppose a small part of an otherwise large activation carries a useful contrast. A linear reader can amplify it, also amplifying whatever error the memory introduced. This suggests a test. Disturb the pooled memory, but allow each reader to adjust optimally to this disturbance in its own calibration problem.

Use ten coordinates, 40 **new** independent devices, paired training and 2,048 new test cases each. Add independent Gaussian errors with standard deviation $`d`$ equal to a specified fraction of the training root mean square of the stored entries. In the whitened condition, first rotate the coordinates into their principal directions and give each training second moment one, **without centering**. This changes the storage channel. We grant precise computation before storing. It is not a test at a common number of bits.

**Optimal linear calibration.** Work in orthogonal memory coordinates with training second moments $`s_j^2`$, using the training cases as the distribution. Let $`r_j`$ be the vector of cross moments of the normalized coordinate $`h_j/s_j`$ with the two target logits. With noise-aware squared-error fitting, the coefficient on stored coordinate $`j`$ is $`s_j r_j/(s_j^2+d^2)`$. Indeed independent noise adds $`d^2`$ to each diagonal second moment and leaves the cross moments unchanged. Completing the square shows the training error above the noiseless linear minimum is
```math
 \sum_j\|r_j\|^2\frac{d^2}{s_j^2+d^2}.
```
Thus a small singular value only matters insofar as the useful answer needs that direction. Whitening equalizes these factors. This is standard linear prediction under measurement error. The economic outcomes on longer cases remain to be measured independently.

**Observed net gains, cents per dollar.** The same test cases and fees are used within each column and across disturbances. A native head receives the noise directly with no further calibration.

| Feature source and reader | Clean | .01% | .1% | 1% | 3% |
| --- | ---: | ---: | ---: | ---: | ---: |
| Initial, linear calibration | 3.494 | 3.494 | 3.374 | 2.469 | .680 |
| Trained, linear calibration | 3.495 | 3.493 | 3.468 | 3.436 | 3.426 |
| Initial, whiten then calibrate | 3.494 | 3.494 | 3.494 | 3.493 | 3.481 |
| Trained, whiten then calibrate | 3.495 | 3.495 | 3.495 | 3.493 | 3.483 |
| Initial, native head | −.009 | −.009 | −.009 | −.009 | −.009 |
| Trained, native head | 3.314 | 3.314 | 3.314 | 3.314 | 3.311 |
| Fixed linear and cubic features, calibrated | 3.488 | 3.488 | 3.488 | 3.487 | 3.483 |

All four [prospective comparisons](../notebook/P6-C002/precision_freeze.md) passed. At 1%, in cents, with paired Student intervals adjusted together for 95% coverage,

- Training improved the unscaled calibrated memory by **.968** [.724, 1.211], above .2.
- Rescaling the initial features before storage improved their result by **1.024** [.782, 1.266], above .2.
- The trained native head improved on the initial one by 3.323 [3.039, 3.607], above 1.5.
- For trained memory with calibration the change from adding noise was −.058 [−.075, −.042], above −.5.

The initial and trained features were effectively tied when stored precisely. Training put the distinction in a form that survived **this particular disturbance**. An external transformation before storage also achieved that protection, as did the engineered two-number memory. The natural claim is about the precision at which useful information can be recovered, with preprocessing costs stated. It depends on where in the computation errors enter.

[Trial table](../notebook/P6-C002/precision.csv) · [Training and test](../notebook/P6-C002/precision.py) · [Independent check](../notebook/P6-C002/precision_check.py). Four hundred normal-equation and spectral checks with a separate change of basis agreed within $`2\times10^{-14}`$. Native behavior, an outside calibrated prediction and the minimum linear squared error are different measurements.
