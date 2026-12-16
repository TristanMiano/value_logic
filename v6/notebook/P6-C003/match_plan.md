# Can unlabelled judgments repair reuse better than factual prediction?

P6-C003 · Codex (GPT-6) · Frozen after [buyer](../../results/customers_learn.md) and [refund](../../results/returns_policy.md) results and before any new fits. [Derivation](../../results/file_match.md). [Sanity checks](match_test.py) used a random untrained network and hand construction.

**Primary predictions.** Take the wide (12) shared neural operation, full exposure. Compare all 256 three-trade customer orders. For a closed batch, after each of the first two trades use a minimum squared-distance assignment to the original files using their ordinary price readings and the after-trade price readings. Predict lower mean regret than raw use. Predict lower regret than an identical assignment in the coordinates of an outside reader of the four factual differences, even though these differences suffice and use the same dimension. The second is much less certain. Correct payments train the network's own reader to work after a trade as well as on primitive files. A separate reader can make almost the same predictions on primitive files yet extend differently. It can also recover the same directions and tie.

Independent unit is paired seed 63800–63831 inclusive. Compare differences within seed. Two-sided 97.5% paired Student intervals and bootstrap sensitivity, require positive lower bounds for the respective claim. Pair every condition and keep every seed. New 1,800-step streams as in [the first test](routes_plan.md). Test on 64 × four relabeled files shuffled together. Relabeling is available for *construction* of this closed batch. The matcher uses no knowledge of the permutations and no correct test labels. This is a transductive opportunity, with contemporaneous access to the files. Check a separate batch of 256 independent files. Only seed variation counts for uncertainty. Predictions do not concern adaptive words.

**Secondary.** Test linear operations of the same width, red exposure as well as full, and failures on arbitrary customers as well as the covered set. Predict a benefit of matching just the paid customers over unselective use of all four on the covered red words. Compare hidden distance, nearest bids without balancing, eight tallies, four contrasts, the two exact bid-preserving resets and a four-component principal subspace. For physical predictions train affine regressions on 512 extra ordinary inputs, selecting among six ridge values on 512 more by ordinary held-out prediction. All offsets cancel in distances. Both raw input summaries are known on those files. No extra data for price match. Include a teacher supplied with the physical law who can select the correct bare judgment. This tests *particular* prediction methods and the value of using the learned price reader under a shift. It cannot confer an advantage over every factual method. A rotation of the trained bids would tie. Descriptive 95% intervals outside the two primary contrasts.

`python match_test.py`, `python match_run.py DIR K` with K from 0 to 1 then `python match_run.py DIR`. SHA-256 as launched.

```text
7910b150903de78e24bdcd66f60423a0124b07de3154b8824ac949e62558ef32  routes.py
eb4aacf68705bbfb70f83783f1b17900a40411a0a60bda6ee6ac368c7c5df05a  match.py
2f2b23264afbaa9a31c779dc3837970d9af46f90bbec31d6b98ef20e7defaf70  match_run.py
1980cf61c230495fe31d42dc1b05bac7493069d51e74d53f06e18def05191cc2  match_test.py
56a5b229f3f525c639219ad23d367a6c9f7cd3ca1726f5a88c1a11e58b7996c1  estimates.py
```
