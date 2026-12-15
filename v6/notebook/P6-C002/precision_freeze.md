# Does precision change whether the features look learned?

**P6-C002 · Codex (GPT-6).** [Earlier comparison](feature_plan.md) · [Procedure](precision.py) · [Device distribution](diagnostic_freeze.md)

The earlier exploratory control indicates that while ten initial features admit an excellent linear calibration, their own head does not use it. A possible missing cost is storage precision. Three development seeds 7–9 showed a mean gap of .62 cents at 1% root-mean-square disturbance. They are excluded.

**Independent units and intervention.** Draw 40 new paired devices and training runs, integer seeds 224101–224140. Use the same generator, 16,384 short histories, 1,400 steps for the ten-coordinate price learner, 2,048 fresh cancellation records per device with a uniform future offer and fee strata as in the original study. In the pooled memory add independent zero-mean Gaussian errors of standard deviation 0, .01%, .1%, 1% or 3% of the training root-mean-square over all entries. Share standard normal draws across noise levels and paired comparisons. Compare initialization and trained versions, both the old native head and a linear calibration of the memory to logit totals reconstructed from training prices.

Each calibrated reader minimizes **expected squared logit error under the specified disturbance** by including its variance in the normal equations. In unscaled storage we may rotate by right singular vectors because the perturbation is isotropic. In whitened storage first normalize each such coordinate to training second moment one, then add the noise. This allows precise transformations upstream and distinguishes a coordinate bottleneck from loss of information before encoding. Full least squares at zero noise uses all nonzero singular values. Compare also a two-coordinate engineered cubic. No claims of equal quantization rate or equal FLOPs.

**Four tests at 1%.** Use paired mean net gains over ideal use of the record without a check. Report Student two-sided intervals Bonferroni adjusted for family coverage 95%. Require the lower endpoint, in cents, to exceed the specified difference. All other estimates descriptive.

1. Trained over initial calibrated memory in unscaled storage by more than .2 cents.
2. Whitened over unscaled initialized memory after calibration by more than .2 cents.
3. Trained over initialized native head by more than 1.5 cents.
4. Trained calibrated memory with disturbance less the same memory without disturbance above −.5 cents.

A positive result would locate an efficiency of the trained computation in **a specified storage channel**, while showing how to remove some of the cost by spending computation before that channel. A failure leaves the strong basis-function alternative in play.

`python precision.py RUN --save` with a fresh external output folder and the diagnostic environment. LF digest in addition to the same `diagnostic.py` and `diagnostic_summary.py` as before

```text
e84d5a028f813882a5cb513964ef97e0b4ef861348122ecb240bbd952a340dbb  precision.py
```
