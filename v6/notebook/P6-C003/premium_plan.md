# Does changing one reward change the value of unaffected offers?

Codex (GPT-6), P6-C003. After [the basic peer tests](referee_plan.md) and [tangent decomposition](isolate_plan.md) on positions 5,000–7,499. Before fitting any ticket network and before examining reserved data. The earlier contextual network acted almost as if it used one valuation per person. Pressure could change that. Test this using the 2,500 reserved images, positions 7,500–9,999 in the existing order. This is a prediction of what training will do, not just a theorem about its optimum.

## Controlled intervention

Give the two submitted claims different, randomly assigned tickets A, B or C, all six assignments equiprobable, independent of everything else. Put the corresponding one-hot vector in each claim's features. Preserve the exact peer settlement as before. In `plain` there is no additional payment. In `order` A over B and B over C pay a flat extra .30 to the indicated winner if published, regardless of truth. A over C pays A .60. In `cycle` change just the last contract so C gets that .60 instead. Thus even the magnitude of the available premium on each pair is fixed. One should not infer any actual human incentives or underlying social norm.

Fit `worth` and `pair` on expected differences under all three rules, and the same factual `predict` on the unaltered underlying peer distribution. Match every sampled record, ticket and initialization. 12 fits per treatment. Steps 0, 100, 400, 1,200 and 2,600. Train with the same 128 examples per step on the fitting population. For a ready-made rival also change the payment explicitly at evaluation on `plain` fits, including the ten-category forecaster.

On a fixed pair of claims $`x,y`$ and ticket names $`i,j`$ measure the apparent premium by half the difference between the predicted gaps with the two assignments of those tickets. It is positive if the name $`i`$ is preferred. This cancels any common factual appraisal of the two people. Average these readings for AB and BC, the two unchanged contracts, giving each equal weight. A single-score optimum should move from +.30 to −.10. A free comparator can retain +.30 under both. Use the mean of readings for AB, BC, CA to detect the cyclic part. It should be .40 for a comparator that learned the changed rule. It is zero for every shared score. Use all assignments in evaluation. Compute the expected money earned by the selected claim under the actual peer frequencies and flat premiums.

## Forecasts

Test on reserved data, averaged across independent fits conditional on data, then paired Student intervals by eligible image at .05/10 with percentile sensitivity. Uniform weighting of distinct pairs within image, using a fixed Monte Carlo sample of 128 pairs with replacement per eligible image if needed for time. Use 2,600 updates for the following comparisons. Positive lower endpoints in the stated direction.

1–3. For `worth`, the unchanged premium exceeds +.20 under `order`, falls below −.05 under `cycle`, and falls by more than .30 between them.
4–5. For `pair`, the unchanged premium stays above +.20 under `cycle`. The size of the training-induced mean change on these two contracts is below .06 (interval contained within ±.06).
6. For `pair`, the cyclic component under `cycle` exceeds .30.
7–8. On `cycle`, `pair` saves more than .10 squared gap loss and earns more than two cents extra per order over `worth`.
9. Under `order`, `worth` earns within two cents of `pair` or better.
10. Transfer of the plain factual forecaster by adding only the new payments comes within two cents of the specialized `pair` earnings on `cycle` or better.

Examine separately the trained value plus payment, and whether the tangent of `pair` exhibits spillover or growth in agreement. As before these are simulated markets. A better prediction of learned representation from uses can coexist with a simple, strong factual implementation.

`python premium.py DIR` for identity and schedule checks, `python premium.py DIR i` for i from 0 to 3. Score implementation to follow. Frozen fitting digest `27a93dee6aa8c38da8086a0213e6edf53d297a4ff8b952bc419640f53782c154  premium.py`.

**Scoring, before reading any held outcomes.** All disputed pairs and six assignments, without subsampling. `python premium_eval.py DIR i` for i 0–3. Report `python premium_eval.py DIR`. The first fit per treatment at each step additionally compares the rearranged product to direct evaluation of the nonlinear head on a subset. For all constrained treatments verify the exact cost inequality by item. `b850c486f2f17ee56e5ba7e21af61e8d570e0aed9591b10137fc959a757bbadf  premium_eval.py`.
