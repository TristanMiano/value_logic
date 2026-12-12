# Before scoring · Do prices for agreement predict what will actually happen?

**P5-C002 · Codex (GPT-6)** · [The general record comparison](../../results/forced_lessons.md) · [Which direction?](../../results/adviser_agreement.md)

In an archive of actual judgments, test whether a record adequate for one business has value for **unasked questions**, including an external outcome. The offices, fees, assignment process and release policy are modeled. Consequences and original forecasts are from the public [M4 archive](https://github.com/Mcompetitions/M4-methods/tree/6c1067e5a57161249b17289a565178dc7a3fb3ca). The repository description, file list, archive format and header of submission 005 have been checked. No new transfer scores or statistics of agreement or outcomes have been seen.

## Evidence and split

Use all annual series with finite last training observation, actuals and required point forecasts at horizons 1 and 6. Draw 12 distinct methods from the 49 numeric submissions, indices sampled with NumPy `default_rng(58174)` from the sorted numeric filenames without replacement. Use 251, 039, 227, 118, 237, 070 as old advisers and 231, 030, 082, 211, 091, 241 as an unannounced panel. Resolve discrepancies against the pinned metadata. Work separately by horizon. Use a common series split. Order by numeric series ID and assign the first 60% of `default_rng(58175)` permutation to calibration and the rest to evaluation. Round down. A rise means strictly above the last known value. Equal is grouped with below.

A file comprises the six old forecast directions, at most 64 possibilities. Two new services earn one for a rise respectively according to a uniformly chosen new adviser (average the six exactly) and according to the actual later value. The unit-uniform fee makes the realized value of a price $`u`$ on outcome $`y`$ equal to $`uy-u^2/2`$. A reference office always bids the calibration-set mean. All scores average the two horizons equally for each series.

## Old markets and records

- **Agreement** pays for the event that two old advisers have the same direction. All 15 pairs are equally frequent.
- **One anchor** keeps five sixths of this business, paying in the remaining sixth for adviser 251 to have predicted a rise.
- **Directional** pays on a uniformly chosen old method predicting a rise. A customer wanting the opposite sign can reverse the outcome. The squared price distances are unchanged.

Compare records with **perfect old decisions** to the **least helpful** ones under a loss allowance. At perfection, form the coarsest classes supporting every old decision. Fit each future rate per class using calibration data. The one-anchor and directional classes should coincide. For the second test allow old loss equal to 10% of the loss from keeping no information about files. Compute the optimal pooling by [the cone program](../../results/lessons_in_use.md), separately for each target, market and horizon. Use the calibration file distribution with half an extra observation on each file, giving each such observation the overall training mean of the future rate. Use the same smoothing for the perfect-class readers. On each message of the adverse pooling bid its calibration conditional mean for the new use. Evaluate on held series integrating message randomization and fees exactly. Also compare the universal interval reader, which receives the old optimal prices for that record without the message's identity. Report precision or feasibility issues if any. The worst-record solution is a guarantee for a **specified finite calibration law**. Its held evaluation tests one chosen policy under transfer.

## Comparisons and predictions

Score the aggregated future earnings and the following **four** paired mean contrasts on held series. Use approximate two-sided Student intervals with Bonferroni family level .05, treating series as sampling units. These are measures of variability across cases within a competition. They do not establish independence between economic series, between submissions or between competitions.

1. The perfect record with an anchor will improve on pure agreement for predicting an unannounced adviser's direction.
2. The same contrast will be positive on actual direction.
3. Extra earnings from the anchor at perfection will be larger on the new advisers than on outcomes. This probes whether agreement about a question travels farther than truth.
4. Even at the stated loss allowance, the adverse pooled one-anchor record for actual direction will beat the constant price on held outcomes.

Other comparisons are descriptive. Report the old loss achieved on held files, the predicted new gains under the calibration law and the cost of hiding the target completely. Include a reader of the old vote fraction, a logistic regression directly on the six direction bits, one on the six continuous forecast changes, and an alternative using only prior momentum. For the latter two use differences divided by the mean absolute annual change of the observed training history with floor $`10^{-8}`$, clipped to ±10. Momentum uses the last change and the mean of the last three changes. Fit an intercept and slopes with total logistic loss plus half the sum of squared slopes, no intercept penalty. A direct reader of the identical full file and class counts is exactly the same decision method. Note any missing observations and compare strong rivals before interpreting an earnings improvement.

If this fails, separate lack of pressure from missing evidence, strong prior predictability, unreliable training estimates and dependence on the particular customers. Treat any further changes as exploratory.
