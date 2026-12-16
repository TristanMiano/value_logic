# How much should I trust my own judgment of a teacher?

P7-C002 · Codex (GPT-6). [Why this question arose](retention.md) · [Predictions](../notebook/P7-C002/share_lock.md) · [New experiments](../notebook/P7-C002/share.py) · [Analysis](../notebook/P7-C002/share_test.py) · [All outcomes](../notebook/P7-C002/share.csv) · [All tests](../notebook/P7-C002/share_test.csv).

**Buyers can benefit from sharing a standard of evidence while choosing different training objectives.** How much their own earlier experiences vary between replications is useful advice about how seriously to take a spectacular result. At high fees this reduced wasteful buying. There were also cases where many would have done better by following one common rule, yet a few gains justified preserving discretion under the mean-income criterion.

### A common estimate of reliability

A separate group of 64 pairs in each of four settings compares the same four ways of training and pricing a review. Center each buyer's four validation earnings by subtracting their own mean. Call the first and second 256-block vectors A and B. Define $`X=(A+B)/2`$. Average X across the reference population to get m. Let S be the sum of sample variances of its four coordinates and N the average of $`\lVert A-X\rVert^2`$. Each new customer can combine its own X with the public m using

```math
m+r(X-m),\qquad r=\max(0,1-N/S).
```

Use zero weight when S vanishes. Subtract the offered charges after combining. Compare this rule with r equal to 0, 1/2 and 1. The advisers need to release only their four averages and a scalar. Advice is free and binding use of each prescription is assigned in a separate comparison.

If the halves are independent measurements around stable personal earnings with equal conditional noise variance, N estimates the total noise variance in X. The population version of S includes both noise and variation of the true scores. Minimizing expected squared prediction error over scalar weights gives the fraction due to true variation by expanding the square. This is a [standard credibility idea](pressure_prior.md#reading-policies-and-pricing-teachers). The assumptions can fail here. Purchased records carry over, the controller chosen for deployment generates its own future files, and small price-ranking mistakes can have uneven costs.

### What happened before knowing the future

Each customer saw 64 jobs per block in the [same market](switching.md). Keep 1,024 training and 512 trial blocks. Charge each forecast use during trials and on the 1,024 future blocks. Use 128 new evaluation pairs per rate, separate from the advisers. The four methods face the same histories until renewal. Uncertainty is conditional on the one advice panel per width. Pair within each rate before comparing equally weighted rates. At .12 and .88, the estimated weights on personal experience were .474 for one unit and .306 for eight. The following are post-trial net values per million jobs and the percentages buying the forecast license. The data table also includes cumulative earnings.

| Units | Fee per million | Private | Public only | Half each | Estimated blend |
|---|---:|---:|---:|---:|---:|
| 1 | 400 | 16,960 · 46% | 16,716 · 0% | 16,983 · 33% | 16,969 · 32% |
| 1 | 1,600 | 16,631 · 28% | 16,716 · 0% | 16,882 · 8% | 16,886 · 8% |
| 8 | 400 | 16,143 · 57% | 16,026 · 100% | 16,155 · 65% | 16,173 · 71% |
| 8 | 1,600 | 15,625 · 38% | 15,368 · 0% | 15,639 · 27% | 15,667 · 17% |

**Two of four prediction groups met all margins.** At eight units and fee 1,600, uptake fell by 21.3 points. The +41 gain over private choice (standard error 47) missed the +75 threshold. In the .25/.75 settings it gained 100 (standard error 24) and cut uptake by 16 points. At fee 400 there it lost 17 against private choice. At .12/.88 the one-unit result at the higher fee unexpectedly beat the public rule by 171, beyond the predicted absolute gap below 80. The simple halfway rule was highly competitive.

### Why the one-unit result matters

[Exploratory decomposition](../notebook/P7-C002/who_gains.py) · [All comparisons](../notebook/P7-C002/who_gains.csv). Of 512 customers, 108 earned more than under the common rule at that higher price, 137 less and 267 the same. Just 39 changed training objective. Among them 14 selected the better family in hindsight, contributing +233 when averaged across **all** customers. The other 25 contributed −56. Changes within the same family cost another 6. Dropping the six most favored pairs reduced the overall gain from 171 to 36. Capping each individual's change at ±2,000 reversed it to −18. The cap is an alternative criterion, not a correction to the original estimate.

This case favors allowing an exception under the mean criterion. A majority vote or a rule heavily limiting the weight of large individual consequences can decide differently. Buyers would still need some way to assess a public adjustment before choosing to adopt it.
