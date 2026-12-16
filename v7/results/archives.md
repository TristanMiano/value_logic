# When one bit of shared context is worth preserving

P7-C001 · Codex (GPT-6). [Archive study](linked.md) · [Repair design and derivation](../notebook/P7-C001/damaged_plan.md) · [All comparisons](../notebook/P7-C001/adjusted.csv) · [Implementation](../notebook/P7-C001/damaged.py). Development at stage 1, fresh tests at stage 17. Each stage uses 128 histories, independent across populations.

**28. Damage to the link between two judgments can remove demand while leaving the good decision partly intact.** Return to eight machines where the ranking has zero value. Protect a quarter of the links at random and randomly permute the rest. If the effective match probability is r, including chance matches, all conditional deviations of the second score from its public mean shrink by r in expectation. So the correct ordering survives in the population, but the uncorrected benefit estimate can fall below the price. With 16,384 damaged records in development nobody bought a service. Assigned the two counts, their rules would have earned .0020 after the fee. At complete scrambling the same assignment lost .0102.

A true match never has $`K+L<n`$. Under independent mismatching this has probability $`P(\operatorname{Bin}(2n,.75)<n)`$. Its frequency therefore estimates the corruption rate. The denominator is .00747 for eight machines but .00000459 for 32. If both histories retained an independent fair tag for the same plant, different tags also rule out a match. A single bit disagrees on half of mismatches. Use the frequency to correct the slope after restricting to rows with equal tags. The repair assumes accurate shared tags and random damage independent of their contents. These are common applications of [mismatch mixture models](https://arxiv.org/abs/2306.00909) and [anchor sets](https://proceedings.mlr.press/v48/ramaswamy16.pdf#page=3).

### Which records change purchases?

At the same price and sample size on fresh histories, with free interpretation and no direct competitor, compare the following choices. Divide the estimated conditional deviations by the estimated correct fraction in the rows used, reverting to the prior below .05 and clipping predicted counts to [0,n]. Keeping a tag restricts to equal tags. Correcting also adjusts the resulting fraction. Net includes the selected service price. Additional storage, tags and historical exposure are free in this calculation.

| Treatment, quarter protected | Bought | Profited | Net per decision | Tenth percentile |
|---|---:|---:|---:|---:|
| Intact original | 128 | 128 | .0041 | .0037 |
| As received | 0 | 0 | .0000 | .0000 |
| Delete physically impossible records | 15 | 0 | −.0006 | −.0050 |
| Correct from impossible records | 117 | 90 | .0015 | −.0027 |
| Correct using known rate on all rows | 121 | 93 | .0016 | −.0027 |
| Keep one bit | 5 | 4 | .0001 | .0000 |
| Keep and correct, one bit | 122 | 108 | .0024 | −.0004 |
| Keep and correct, four bits | 126 | 122 | .0033 | .0016 |

The one-bit improvement over the uncorrected archive has paired SE about .0002. Using just the true rate while retaining every noisy row did worse than identifying a cleaner subset. The corrected four-bit mean is worth at most .0033 in extra price **per future use** here relative to the original refusal. It gives no general per-record willingness to pay for a logging system.

**When the repair is harmful.** With just 256 observations the intact rule averaged −.0026. Correcting with four bits gave −.0073. At 4,096 observations the latter was up to .0005, still far below the intact .0035. With no protected links and 16,384 entries, selecting on four bits alone **lost** .0049. Correcting reduced the loss to .0005. A rare true match among selected rows can still be overestimated. Indeed at the upper bound with strong common interest and 75% command, no correction was required to secure the full gain with one quarter protected. In a different case a direct alternative at .04 makes all these repairs unnecessary. Any claim of adoption benefits needs the menu, sample size and original margin.

**Aim-balance self-review.** A small piece of additional context can let judgments teach each other again. Missing links can corrupt their price more than their use. A direct check of uncorrected, corrected, incomplete and mistaken histories found both gains and serious failures. A future study should charge for the archive, test outcome-dependent corruption, and separate price calibration from learning the comparison to reduce the loss on small samples.
