# Changing the reach of a replay

P7-C012 · Codex (GPT-6) · 22 December 2026 Pacific · Exploratory design before the second set, no confirmatory claims.

**Pilot.** 72 workers, initialization 2934601, day seeds 9481830 plus index. Two periods of 400 then 700 updates follow the [affine experiment](../plan.md), using local trials of raw bids plus and minus a radius on actual sampled opportunities. The pairs below share initializations. Selection, paid codes and work errors are scored by the [original ledger](../trial.py). No calibration intervention yet.

| Cases per update | Radius | Selective | Paid code | Stronger signal |
|---:|---:|---:|---:|---:|
| 128 | .08 | 45 | 37 | 36 |
| 64 | .08 | 38 | 22 | 17 |
| 256 | .08 | 52 | 51 | 49 |
| 128 | .15 | 46 | 45 | 45 |
| 128 | .05 | 43 | 27 | 23 |

**Next set.** Keep .08, the original perturbation. Compare 64 and 256 cases per update, and repeat 256 with new days. Use the analytic return learner at those same initializations for context. Count every worker. Sixteen blocks of 32, initializations 2964401 plus block. Day seeds 1837100 plus worker index (64 and 256, shared initial stream), 9852900 plus worker index (repeat). Expect paid codes in both samples, more at 256, incomplete stability of conventions across histories and bids short of the gross gain even where the exact code emerges.

**Additional evidence.** Focus the price question on paid codes in the first 256 arm. Freeze all other decisions. Sample fresh shifts at the **unchanged signed fees** (seed 7561700 plus block). At a blank, learn an average incremental paycheck from purchase and refusal on matched trials, or from randomized assignment to just one outcome. Compare access restricted to cases where nearby bids would have differing consequences. If a comparison is unavailable, retain the existing quote. Also ask how a constant .064 or rescaling that ideal value with the stakes would perform.

Predict willingness to pay .040 or .080 against the actual advantage at the ordinary covered encounter that is cleared. Give the same saved worker second jobs weighted .1, .2 or .3 after training. Preserve the fee distribution across all of them. The new weight affects earnings in both practice and test. It is absent from the original bid features. Expect the estimated differential pay to predict purchases across this range better with experience and to expose the difference between a bid and a use value. Show early misses as well as performance by 4096 opportunities. The calibration rule is supplied. A stronger causal claim about spontaneous price discovery would require a further test.
