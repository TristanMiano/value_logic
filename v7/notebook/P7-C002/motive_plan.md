# How long do the two habits last?

P7-C002 · Codex (GPT-6). Freeze after [derivation](../../results/motive_runs.md) and a pilot. The pilot ran 128 independent coupled pairs per cell, 16,384 single steps or 8,192 batches, using [these 39 choices](motive_paths.py) of step size, fee, exposure, batch size and independent checks. It suggested that reaching **some** demand and recovering sustained full demand can be dramatically different. It also suggested large persistence effects from batching. The unit below is an independent simulated history of reviews, prices and choices within a specified model. Fresh seeds test finite-time forecasts. No claim of independent domains.

## Test

At .30 payment for service and .10 penalty, use 32,768 records per assessor. Reevaluate the price after each batch. Compare coupled learners starting at opposite poles K and H with identical independent uniform numbers. Record conditional probability of private purchase on the guaranteed job and expected outside fee loss, averaged over the last quarter of the path, plus the proportions ever leaving initial saturation and ever reaching the other saturation level. The same uniform is used for both learners at each record, with common regions for forced plus and forced minus. The two order bounds cover any common start in the square. Their expected purchase probabilities bound stationary mean purchase, even if convergence would take longer than the study. Report uncertainty over **whole histories**, including the paired gap.

Use 2,048 new pairs per cell, starting seed 49301 as below. Compare eight predictions. Require the indicated margin beyond **three** across-history standard errors. For a fraction use at least the uncertainty of a smoothed fraction with one observation added on each side. Treat these as diagnostics, without a claim of simultaneous coverage. All other comparisons are exploratory.

1. Single records, step .25, max fee .15, s = 0, e = .02. Final-quarter demand starting high is below .03.
2. The same number of records in batches of eight gives a gap above .90.
3. Raise e to .08 in those batches and the gap falls below .05.
4. Keep e at .02, update after **every** record and choose the step matching the batched decay of a direction with no evidence. The gap remains above .90. A success here means the memory horizon is a serious rival to batching itself.
5. With single records, e = .002 and s = .20, over .95 of low starts leave zero at some point but fewer than .10 reach full demand at step .25. Both required.
6. With s raised to .56 at that step, final-quarter demand from below exceeds .85. This concerns the same fully insured private job.
7. At s = .20 raising the step to .455 increases demand from below by over .08 relative to step .25.
8. At step .25, batch eight and e = .02, the high-start buyer incurs over .06 outside fee loss per private offer in the last quarter. This checks the magnitude on the original scale. It is mechanically linked to prediction 2.

Run seeds 49301–49305 at e = .02 for N = 1,2,4,8,16, then seeds 49306–49310 at e = .08 in that order. Use matched step sizes at N = 1 with seeds 49304 and 49309, reusing respectively the draws of N = 8. For s = .20,.56 and e = .002 use seeds 49311 and 49312, pairing the .25, .40, .455 steps within each seed. Fee bound .15 throughout. For the difference in 7 use the paired history difference.

Also check how ordering the very same independent reviews can steer the price, and whether the finite-batch formula matches enumeration. Separate these exact exercises from forecasts about frequencies.
