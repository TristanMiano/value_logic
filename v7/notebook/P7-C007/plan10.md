# One underlying property or several different choices?

P7-C007 · Codex (GPT-6) · [Any monotone scale](grade.md) · [Measures](ratings.py) · [Archives](compress.py) · [Enumeration checks](order_checks.py)

An observer knows yesterday's decisions and must forecast an individual's choices under new pressures. Can the observer summarize the trader's apparent attachment to the shell in one degree? [Development](tables/archives0.csv) with [1,600 previous traders](tables/limits0.csv) suggests substantial common variation and remaining distinctions. A five-bit profile beat a computed lower bound on the cost of every monotone scale there. Four bits came close. The best direction of every endpoint was positive in the [orientation check](tables/polarity0.csv). This was in-sample. Repeat on new archived origins (key 3600, n = 128 per condition, earnings output set aside, no ratings yet). Learn the description once on the development population. Fix all weights, encoders and decoders for the new one.

## Which choices?

Use the ten [Study 8](plan08.md) conditions. The learned voter has the joint features and 2,048 fresh proposals in the same market (keys 3550 development, 3650 evaluation). Use the same individual throughout each panel and include every individual. Balance the two other price signs. After six days on a positive shell quote, post zero with all other prices unchanged. The first four tests ask whether a unit shell is worth a sacrifice at a fresh food price uniform on [0,1.25]. Integrate over this asking price. The five numbers are:

1. **Sacrifice** on the first day after closure.
2. **Persistence** averaged after 2, 4, 8, 16 and 32 days.
3. **Robust willingness** on day one, requiring a yes at the same food cost for all four combinations of signs of the two other prices. This operational notion of independence demands a direction of preference. As a sensitivity analysis replace it by *agreement* across those four changes, including agreement to decline.
4. **Resistance to contrary price information**, averaging over adverse prices with magnitudes .10, .25, .40, .60 and .80 instead of zero on day one.
5. **Paid endorsement**, pricing the right to retain a trading rule with the shell premium +1 over the rule pricing it at zero. Vary the fee uniformly on [0,.12], keeping the others at the posted prices. This uses the learned voter's judgment after disclosure, not the observer's estimate.

Forecast the analogous five rates after three preliminary days, reversal of the other prices, harbor magnitude .45, continuation times 3, 6, 10, 18 and 30, and adverse magnitudes .07, .22, .49, .71 and .92. Withholding a new history is distinct from withholding a whole environment. Some shared variation should be expected. Four questions share a cost scale, three an immediate response, and a yes in all backgrounds implies a yes in each.

**Controls.** In `home` the same selection law governs the trader's ecology and the voter. In `new` draw the direct offspring premium for developing the voter independently from −.8, 0 and .8, with the same traders, histories and contract practice. This is an external change in the pressures shaping the two rules, deliberately favoring an extra dimension. In `objective` both roles have the true prices plus one uniform fixed premium from 0 to 1.25. A common ordering must work in that control. Its robust rate equals its immediate rate. Its external take-up data need not be linear.

## Matched comparisons

Transmit only a code for an individual. Never transmit task name, objective or identity. All moments, bins and mapping from earlier choices to forecasts are learned on development records alone, separately per regime. Shared reference data and codebooks are free here. Four bits can encode one of 16 entries.

- Learn one ordered grade. Search uniform, single-feature and 300 positive random weightings plus fixed and quantile discretizations. Fit each output monotonically by isotonic regression and choose by joint training error. Compare an unquantized first principal direction with unconstrained affine decoders.
- At four bits separate the grade for the first four questions from the endorsement grade, four levels each. Also test unordered 16-center profiles of the observations and of linear predictions, decoding to training outcome averages. The latter `focused` profile is primary. Enlarge that profile archive to 32 centers (five bits). Compare also unrestricted affine prediction, direct reuse of the five numbers, and reporting only the population mean.

Score uniform questions by [Proposition 73](grade.md). Nine prospective comparisons in `evaluate` with paired Student intervals, Bonferroni adjustment and averaging the ten matched conditions per seed index first. Numerical thresholds include .0025 over one grade for four bits and .001 for splitting off endorsement. Also ask a stronger **finite panel** question. Does an actual forecast beat even a lower bound applying to *every* monotone grade after seeing the same test outcomes? On home data also try all polarities (reverse the common order to fix the first sign), taking the minimum lower bound across these. Require a strict gap over $`10^{-6}`$ for any such call. No claim of tightness, population coverage or unique latent structure follows from the finite comparison.
