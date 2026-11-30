# Is a private price cutoff useful across all four fees?

In both Bennett cohorts, a four-entry price rule fitted to a particular person predicted paid news choices better than a common cutoff. Fit the personal cutoff in blocks 1–3, then predict choices in all later blocks at the four real fees. Buy news below some posted fee and decline above it, with always and never allowed. Every test price and every tested person has equal weight. A common cutoff uses the training data of the other 39 people. An unrestricted personal rule makes a separate decision at each fee. [Analysis plan](cutoff_design.md) · [Checker with trial-source fingerprints](price_cutoffs.py) · [Bennett et al.](https://doi.org/10.1371/journal.pcbi.1005020)

| Held-out decision or probability forecast | Cohort 1, 40 people | Cohort 2, 40 people |
| --- | ---: | ---: |
| Correct choices, common cutoff | .751 | .788 |
| Correct choices, personal cutoff | **.856** | **.864** |
| Correct choices, unrestricted personal rule | .843 | .865 |
| Correct choices, best personal cutoff chosen in hindsight | .886 | .933 |
| Common price-only probability forecast, log loss in bits | .779 | .731 |
| Separate personal probability per price | .518 | .465 |
| Monotonically decreasing personal choice probability | **.510** | **.457** |

The improvement of personal over common cutoffs remains at least .089 and .059 after removing any one person from the respective sample. Imposing a single cutoff on personal *actions* improved the first cohort's accuracy and essentially tied in the second. Even in hindsight, a single deterministic cutoff matched every later response for only seven and 13 people. A declining probability of accepting each successive price can represent an independent draw of a private reservation price on each trial. The observed fit also admits valuation noise, changing circumstances or imperfect choices. Imposing monotonicity on the probability forecast improved average log loss in both samples. The fit pooled adjacent increasing price cells using their numbers of smoothed observations.

An exploratory common control knows what other subjects actually did in the **target** block at the same speed and fee, including occasions after training. Its accuracy is .751 and .785, with probability log losses .780 and .715. Add the person's own earlier decisions, giving these later common rates the weight of four additional observations per price. The combined rule scores .837 and .879 accuracy, .526 and .469 bits of loss. Personal history still helps against this stronger rival. Which individual forecast is best depends on the cohort and whether the job is to make one decision or price its uncertainty. The result concerns the timing of information in these experiments. It establishes neither lifelong stability nor a counterfactual reversal of a person's underlying end. [Uptake after price changes](price_removal.md) · [Held-out seekers across delays](screen_results.md)
