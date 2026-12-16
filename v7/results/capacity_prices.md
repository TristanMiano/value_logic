# Did better teachers create more disagreement, or move it to a different price?

P7-C001 · Codex (GPT-6). **Both are possible, even in the same experiment.** With the later market fixed, improving the first lesson increases disagreement at one consequential price from 2 of 64 pairs to 36. Across prices the measured distance between the same students' willingness to pay for deletion actually decreases on average.

## What changes

Repeat the [count game](erasure.md) with the sponsor assigning B, the teacher favoring fewer threats. Students want more or fewer. Use [joint review](thresholds.md) to decide whether to erase the first fitted estimate before buying two further lessons. For each practice, select the subsequent plan with the best market estimate. The willingness to pay for deletion t is the estimated difference in their net returns **before** the price of deletion. Test all selected policies on disjoint positions. The office, student learning rule and label budgets stay fixed.

[Freeze](../notebook/P7-C001/capacity_plan.md) in 79ad9ab5f. The 64 new populations are paired across interventions. Each neural teacher has three hidden layers. The standard run uses 400 updates. Vary width, training time, and the later alternatives available for revising an early choice. The students themselves are ridge readers. The capacity treatment is on their **teachers**.

## What the two sides would buy

| Teachers | First gain | Mean t for more | Mean t for fewer | Erase at .04, more | Erase at .04, fewer | Pairs differing at .04 | Mean over prices |
|---|---:|---:|---:|---:|---:|---:|---:|
| 32, standard | .0373 | .0895 | .0710 | 62/64 | 56/64 | 8/64 | 14.4% |
| 96, standard | .0781 | .0571 | .0291 | 54/64 | 18/64 | 36/64 | 18.7% |
| 32, 1,600 updates | .0765 | .0619 | .0282 | 59/64 | 14/64 | 45/64 | 22.4% |
| 96, 52 updates | .0229 | .0199 | .0316 | 6/64 | 17/64 | 17/64 | 11.9% |
| B32 first, both sizes later | .0373 | .1207 | .0842 | 64/64 | 62/64 | 2/64 | 24.1% |
| B96 first, both sizes later | .0781 | .0576 | .0291 | 54/64 | 18/64 | 36/64 | 19.0% |

First gain is the mean improvement over random on the first deployment. In the last two rows use all the standard width 32 options and add both opposed width 96 threat tutors, keeping the original C and blend. Both first teachers remain available for later correction. This is an intervention on the **initial estimate alone**. The payoff to erasing the old estimate depends on how well the new options could replace it. Improving the initial lesson makes it less worth discarding to both sides on average. The student sharing B's goal now often values its retention enough to stay below .04. Most opponents still pay to erase it.

The mean change in willingness to pay is not the disagreement rate. For two cutoffs $`t_1,t_2`$, the practices differ just for prices between them. Under a common price uniform on $`[0,.15]`$ the chance is

```math
\frac{|\operatorname{clip}(t_1,0,.15)-\operatorname{clip}(t_2,0,.15)|}{.15}.
```

Compute this **inside** each matched pair. In the last two rows this share falls by .051 (exploratory paired 95% interval −.079 to −.023), even as the interval of disagreement moves across .04 more often. Replacing estimated cutoffs by ones computed with perfect test information reduces that decline to .025 (interval −.052 to .002). Robustness of the average decrease is open. The shift at the specific price is large either way.

**Does this matter for choices?** In the standard wide group 13/64 pairs choose differently at .04 with both choices favored by **more than .01** on test, using the selected conditional plans. At standard width 32 this happens in one pair. Conversely, most observed differences fail this stricter test. At width 96, starting in retention and changing only one decision at a time leaves two pairs differing. Joint review reveals 36. Starting points and decision rights can hide the difference between two students.

**Which resource?** Longer training of narrow teachers produces a similar pattern to widening them. The short wide run uses about the same cumulative forward weight multiplications as the standard narrow one (20,256 per example times 52 updates vs 2,656 times 400, common batch size). It yields a much poorer first lesson. The sign of the average gap in t is reversed. This control does change experience, and neither wall time nor training cost is identical. The evidence favors an effect of what the particular networks actually learned over a general rule about size.

## Prospective tests

All six clear their minima. Use approximate paired t intervals with Bonferroni adjustment over six contrasts in the new populations. The first three change all teachers unless specified. Rates use .04.

| Difference | Mean | Simultaneous 95% interval | Minimum |
|---|---:|---:|---:|
| Disagreement, 96 less 32 | .438 | .247 to .628 | .20 |
| Erasing at width 96, wants more less wants fewer | .563 | .392 to .733 | .25 |
| Disagreement with perfect knowledge, 96 less 32 | .578 | .370 to .787 | .20 |
| Disagreement at width 32, 1,600 less 400 updates | .578 | .398 to .758 | .05 |
| Disagreement, change first lesson only | .531 | .350 to .713 | .08 |
| Change from widening at .04 less change averaged across prices | .395 | .213 to .577 | .12 |

[Training](../notebook/P7-C001/cap7.py) · [Analysis](../notebook/P7-C001/cap_test.py) · [Tests](../notebook/P7-C001/capacity_checks.csv) · [By student](../notebook/P7-C001/capacity_students.csv) · [By independent start](../notebook/P7-C001/capacity_units.csv) · [Full price sweep](../notebook/P7-C001/capacity_prices.csv).

**Aim-balance self-review.** More capable instruction can reveal a genuine divergence of practical interests, including when everyone faces the same future possibilities. Observed convergence at one price and proximity of underlying tradeoffs are different claims. Both can be measured. The strongest reversal in the price-averaged measure remains exploratory and depends on the price law and how accurately students estimate the alternatives.
