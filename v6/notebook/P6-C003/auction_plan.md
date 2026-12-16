# What does one future price buy?

Codex (GPT-6), P6-C003. Fresh training after the [earlier objection result](objection_plan.md). All 32 two-answer starts. The known initial network loads and array shapes were checked. Before inspecting the new scores.

**Matched intervention.** 1,600 updates. Half the batch replays 64 examples from the original grouping schedule with its grouping loss. Add 32 pairs. Given 0 then 1, draw n from 8–11, a repeated signed token on one axis, a switch and a customer. Then append four adverse reports on a uniformly selected axis. Ask for one decision now and one at the end. Both price cards have the sign of today's score. One has magnitude 2.5, the other is uniform on 4.5, 5.5 and 6.5. In `early` ask the high price now, in `late` at the end. `belief` and `contract` use the late order on physical and commercial challenges respectively, early otherwise. All other training data, customers and histories are identical, including which two prices occur. Only their assignments across the two times change. The correct answers can change. One additional practical distinction is required in the late assignment.

**Tests.** Evaluate equal mass on each n with every sign, starting axis, switch, challenge axis and customer, preceded by each of the other three opposite token pairs. At four, five, six, seven, eight and ten contrary reports, estimate n by the number of cards accepted minus eight, multiplied by the original sign, plus reports received. This uses the learned file, transition and price judgments. The sign is supplied. Compare to the absolute best decoder from both complete current hard curves plus both true signs via test-label lookup. This allows information from mistakes and from the direction of the challenge. For each challenge axis and customer the appended tokens, conditional on directions, are identical across n. Also fit an affine ridge reader with .001 added to the unnormalized Gram diagonal on the familiar 32 starts, using explicit n supervision. Round and clip to [8,11]. Compare to nearest labeled file. An alternative test puts 0 then 1 after four identical tokens, preserving even the token list relative to the original. Check every reached file substitution from 8 to 11 by requiring both current curves and the subsequent requested customer's whole curve exactly right at both endpoints.

**Paired predictions** at the final step, Student intervals at .05/9 with percentile sensitivity, after averaging within seed.

1–3. `late` will improve exact recovery of n over `early` at four and eight challenges, and at eight beat the test-label current lookup for the same `late` files.
4. More successful 8 to 11 replacements after eight for `late` than `early`.
5–6. `belief` beats `contract` in recovery at eight on physical challenges. Conversely for commercial.
7. `late` stays within .01 of `early` or better on current per-card accuracy.
8. `late` improves on `early` for exact n recovery at eight even when the neutral pair is interposed.
9. `late` improves the directly trained factual affine reading of n relative to `early`.

`python auction.py` for reference checks, `python auction.py DIR NEW i` with original grouping fits in DIR and i 0–3, `python auction_report.py NEW`. All other measurements exploratory.

```text
36d9844aae15e3d32a243c36dd4bbf81f53473d20001aaf3430b317b9a515dcb  auction.py
fc7625e87f2653106aa866c5c9f55496ad592e11556722ade9649547df276c04  auction_report.py
```

**Exploratory tests after the primary results.** `python auction_bits.py NEW` reports [the entropy inequality](../../results/future_price.md) derived before opening these results. `python ordered.py NEW` tests a further prediction after seeing the poor eight-report accuracy. Even incorrect prices should order strength better after training for the later price than the earlier one. Predict for `late` that pair order is above half, and that recalibrating the recovered strengths by a common additive bias learned on the familiar 32 starts at that depth, then rounding and clipping to 8–11, will improve absolute error. Include same-history calibration, individual example matching, an alternative using the sum of sigmoid scores and comparisons only where every current price agrees correctly. These are diagnostics of the observed failure. No independent validation here.

```text
e0115b1aae03a2554149a6e860b58de912cab08e1cc6261d744d03efafb13270  auction_bits.py
70fe04ed42c2fc56298b68e92f6176e5151660bee428d68be6d4b5fabe4ed3bf  ordered.py
```
