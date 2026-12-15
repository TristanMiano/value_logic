# Can an early customer do as well by choosing different prices?

**P6-C002 · Codex (GPT-6)** · [Previous conditions](resale_freeze.md) · [Code](tariffs.py)

A follow-up prompted by [Result 221](../../results/resale.md). The previous reader was strong about tiny leaks but stuck with a specific list of questions. Exchange that list for the [marker assays](../../results/fixed_offer.md) already applied to decisions. Can the earlier reader keep up without any information about the magnitudes of the first job beyond the noisy answers? No training pilot of this comparison. Tested array shapes on a single untrained model and 15 draws before this note.

**Fresh trials.** 36 new wide fits with fresh partners and otherwise the same setup as the mixed resale test, seeds 651901–651936. Each seed evaluates the same 1,024 new pairs crossed with all orientations, safe offers and integrated fees as in that test, sampled independently of previous trials. Old reader gets all information except first orientation including the two possible 17-vectors, plus one noisy early panel. Compute its TV upper bound as before, also enclose its optimal value by binning its posterior into 64 equal intervals. Late user buys from the learned price corrupted by the specified noise, integrating exactly over that noise.

**New early reader.** Use only learned bids for combining the first assembly with a fresh marker, before the customer arrives. Read at .5. Use either one quote for each label, two complementary quotes for each, or four independent transmissions of each of the four quotes. Compare to exact marker bids with the latter noise count. No coding of the quotes. Convert the results to rates using the marker identities, clip to the unit interval, use the known conditional product with the newly arrived statement to set thresholds. This requires the four extra hypothetical uses and the pricing formula. The packed variant uses 16 of the original 17 scalar slots. Noise is independent of the queries and cases with standard deviation .2, 1 or 2 cents, Gaussian. Average eight draws of the aggregate errors per case, four independent and their negatives, with common draws across marker comparisons. Noisy data are reused over all offers. No extra noise on later calculations. Also give analytical bounds without simulation.

**Tests in net cents above declining, trained markers unless indicated.** Five paired differences of seed means, approximate two-sided Student intervals with Bonferroni family level .05. Require lower endpoints strictly exceeding the specified numbers.

1. At 1¢, packed above old TV upper bound by .10¢.
2. At 1¢, four quotes above the old binned oracle's upper bound by .10¢.
3. At 1¢, packed minus late above −.10¢.
4. At 1¢, exact packed above late by .01¢.
5. At 2¢, packed above old TV upper bound by .20¢.

Other comparisons descriptive. The independently generated cases make this a prospective challenge to the learned reader in this setting. The choice of challenger uses earlier evidence. No optimality claim among message formats.

Run `python tariffs.py RUN` then `python tariffs.py RUN --report` in the same environment as the resale study. LF SHA-256

```text
9072d9b8b28add82d6a11369a38ac960bd6e426d81014dca703ef97f17125554  tariffs.py
483a1bb3433711be2c1cc1e349a8bdc70ba8db6f3e64c43c50685d60bfa299db  resale_test.py
3a8c15d25707f9b4491d80341eb074ff9c7e498c3b435a22343cabbc66aadd75  resale.py
676e36da1c125927b9a4fe678a41bca37265f56ee9fd8d05d5fae4039a653078  memory.py
8721266790637a382d80c5a589dffd058154f1443d99d80221d53bfa267f1144  memory_test.py
1290e184ae7598bb4b3fa7bb53a2a89c47af2d075c508c0e10ffa37994fd1bf3  office.py
86c9b616a6b50d496dbca1d3db3bb988106e12e0b7173e7b595d263922698b87  office_run.py
5e764a09c15dd16fa8ee5703719d387b50183f9b5e951be6aa2aa7fb79b920df  office_summary.py
```
