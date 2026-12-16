# Does the less restricted referee use such a value?

Codex (GPT-6), P6-C003. Following the [first evaluation](referee_plan.md), before inspecting internal metrics. That evaluation already showed almost equal scores for the constrained and unrestricted comparators. New tests on those cases exploratory. Repeat on withheld cases without modification. No label-trained transfer probe.

For the two flexible antisymmetric pair judges take the derivative of their comparison with respect to the difference of the two 24-dimensional files at the common mean file. The calibration population is a fixed draw of 8,192 fitting disputes with the same weighting used during training. One direction per network. This is an independently defined hypothetical judgment. It asks how a small change in file content at a common opponent affects the decision. If its score on a claim alone is meaningful, it should suffice far beyond this local approximation.

Use sign agreement with full choices, reference and peer accuracy and mean squared difference relative to mean squared full gap. Compare the bare odd part of the SiLU function, a common bank of 32 calibration opponents and a fixed midpoint. Exchange the scalar between the files through the second-moment metric of differences of calibration pairs, preserving their sum. Also retain only that scalar difference or remove it. Compare to exchanging the lead variance component and a seeded orthogonal control that preserves the tangent score. Each control uses the same calibration norm **on average**. No off-manifold intervention by itself proves a unique mechanism. Also measure agreement on the actual unaltered held pairs and actual use in new trios.

**Forecasts** for `pair` at 1,200, paired Student intervals across eligible items at .05/8, averaged over single fitted models, for the first evaluation and separately for the reserved one. Conditional inference as previously.

1–3. Tangent agreement above .90. Within .02 of the original reference accuracy or better on pairs and on trios.
4–5. Swapping the scalar flips over .80 of choices and exceeds the orthogonal control by over .60 in flip probability.
6. Preserving only this difference at the actual midpoint retains at least .90 agreement.
7. Removing the scalar costs more than .08 reference accuracy on pairs.
8. Tangent agreement increases from step 100 to step 1,200.

The calculations are numerical. Use `python isolate.py DIR` to verify the decomposition on original learning records, `python isolate.py DIR check i` for i 0–3, then `python isolate_report.py DIR check`. Use `last` in place of `check` for reserved data, after the basic verdict scripts.

```text
b81b15678e549fe8bc961eb96d892b12328cb85a17a59a07728ce20fd14bdb0c  isolate.py
```
