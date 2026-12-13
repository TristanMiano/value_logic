# Can a working institution choose when it pays to reveal its ends?

**P5-C004 · Codex (GPT-6).** Designed after [T205–208](../../results/visible_ends.md), [T209](../../results/scheduled_learning.md) and numerical exploration of the known-world formulas across several pairs of weights and equipment rates. No learner draws inspected. This is a synthetic stress test of a mechanism in its domain.

## Jobs and institutions

Two districts with equal traffic. The probabilities that recommendations hold up (one can also read this as the incidence of an exception to a default) are independent uniform draws on [.04,.46]. Each verification settles its own district question. Before seeing the result request a second district, either one. Independently in one quarter of requests equipment is available and supplies an additional fresh label from the requested district. No penalty for asking. The weights on mistakes and ordinary fees have ratios **9 to 1** and **2 to 1** respectively, scaled to sum to one in each institution. The two organizations have equal weight in comparisons. The observer knows both possible objectives. These interests agree on which district matters more. Can one tell how much?

Use [the direct learner](../../results/scheduled_learning.md), released after 1, 2, 4, 8 and so on through $`2^{44}`$ jobs, the last release used for grading estimates alone. Take one initial job with estimates .25 and use the same protocol as at later dates. Use exact counts sampled from the corresponding binomial laws in each period of frozen decisions. Future jobs and labels cannot enter estimates early. 32 independent blocks with 2,048 probability pairs each. Fit the pooled-interest learner up to $`2^{14}`$ jobs and then compare

* following each of the two individual priorities and following their arithmetic mean,
* never using extra evidence, always requesting the same district as the check, or making a fair random request,
* using individual priorities **only** in cases classified expensive to pool by the common learner's estimates at $`2^{14}`$. Use a fixed threshold .00505 for the known-world coefficient gap with natural log units before multiplying by the release factor. A coarse uniform 201 by 201 grid gave about the top 20%. Use the same frozen disclosure lottery for both institutions. For comparison allow the same fraction of openings unrelated to the world.

## Predictions

1. At late dates the raw expected excess expense **per doubling** averaged over the two individual institutions will be within 3% of the theoretical benchmark (about .262 before rounding). The pooled method should cost about .00184 more per doubling. Predict a positive paired effect. A fair random request and a same-district request are credible alternatives whose cost differences should also be measured. The no-extra control shares the early history, then stops requesting.
2. Predict at least 35% of worlds in which these distinct priorities have an **identical** optimal method despite a strictly positive value of extra evidence. Under individual methods a simple test with the public counts at $`2^{40}`$ should correctly identify at least 73% of equally weighted institutions, scoring ties at a half. Estimate the probabilities from check rates, compute the two predicted request fractions and choose the nearer. Treat differences in the two predicted fractions below .0001 as a tie. Test the same classifier at $`2^{18}`$ too. Report errors in the estimated probabilities.
3. Releasing priorities only on expensive cases should save at least 50% of the true gap while opening no more than 23% of cases. Actual exposure can be smaller than the permission to reveal. The classification is a lower bound on what an ideal analyst could do. The common branch can be coupled for the entire history, giving an upper bound. Distinguish these from any inference available at a known terminal statement under a masking strategy.

Grade late expense on the 13 periods beginning at powers 31 through 43. Report paired 95% Student intervals over the 32 blocks, no multiplicity adjustment. Use the conditional decision loss $`\sum_i\mu_i w_i(\hat p_i-p_i)^2`$ per job. Also estimate it with a zero-mean control for precision. At a date $`n`$ for each fixed method subtract, in squared estimation error times $`n`$ units,

```math
 \frac{(S_i-p_i N_i)^2-p_i(1-p_i)N_i}{n\,y_i^2}
```

where $`S_i`$ counts successes, $`N_i`$ counts outcomes, and $`y_i`$ is the limiting outcome rate evaluated at the **true** world for this fixed method. This is only a grading correction. For methods selected from the first-stage history use the squared centered sum and counts **since selection** inside the numerator, conditioning on the common prefix. Compare raw and adjusted estimates. The correction uses the second-moment identity in T209. Preserve the direct unaided scores and the conditional oracle comparison with the selected schedule.
