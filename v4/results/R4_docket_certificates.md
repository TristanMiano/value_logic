# Which favorable files suffice to warrant a better judge?

**C5, a finite deployment guarantee.** A successor with every candidate's predictions on a registered docket can certify how much it could lose by adopting a particular reader, even when the outgoing office chooses which verified labels to disclose. On the 108 Bluebirds photos the best of 39 readers and the panel majority can be certified from **50 deliberately selected verified cases**. A procedure that had to choose what to verify before seeing the labels needed **64**, compared with **93.85** on average in random order. The guarantee applies to this docket and accrues no credit for a hypothetical additional photo.

## Sharp certificates under discretionary disclosure

Let $`v_{th}`$ be practice $`h`$'s prediction on case $`t`$. All predictions and docket membership are registered before the case labels can be selected for disclosure. The reward is one for a correct prediction. Let $`D_{ji}`$ be the public set on which practices $`j`$ and $`i`$ disagree. Let $`W_{ji}`$ be the number of verified cases in that set won by $`j`$. With binary labels the maximum advantage $`i`$ can have over $`j`$, across every completion of the remaining labels, is exactly

```math
B_{ji}=|D_{ji}|-2W_{ji}.
```

Grant every unresolved disagreement to $`i`$. Each verified win by $`j`$ replaces an adverse unit by a favorable unit. Each verified loss leaves the upper bound as it was. Thus $`\max_i B_{ji}`$ exactly bounds the regret of recommending $`j`$, even if the sender reports only its favorite reader's wins. The label assignment attaining the bound can depend on the rival. A trusted case identifier, no duplicate credit and a known prediction inventory are essential. Different case weights replace counts by the corresponding common masses. With more than two classes, a verified disagreement can also be lost by both readers and counts as a one-unit reduction.

A shortest certificate for a specified $`j`$ within $`\delta`$ errors of the best reader is an integer covering problem. Select a minimum number of its verified wins such that for every rival $`i`$ at least $`\lceil(|D_{ji}|-\delta)/2\rceil`$ of the selected cases distinguish them. This calculation lets a publisher see the entire truth and prices the size of the file **after discovery**. For a prospective inspector, start with all $`B_{ji}=|D_{ji}|`$ and update only after each purchased result. Recommending the reader with the smallest current worst regret gives the tightest available pure-reader certificate. Scoring it against gold on the remaining cases is a separate empirical question.

## Buying labels prospectively

At every step compare four policies on the same public vote catalogue. Uniform order ignores the votes. Panel disagreement considers the raw fraction on each side. Bayesian uncertainty updates the weights of the 40 candidate practices in the [symmetric-noise model](R4_choosing_gold.md). The certificate-directed policy chooses a current minimax-regret reader $`j`$ and weights each rival by $`\exp(B_{ji}/2)`$. It requests the case maximizing the predicted probability that $`j`$ wins times the sum of these weights over its disagreeing rivals. This exactly maximizes the one-step expected reduction of the sum of the exponentials for that fixed $`j`$: a win on a disagreement reduces its bound by two. The choice may change after the outcome. Any error in the predictive model can affect the number of purchases; the delivered certificate remains valid for every completion. Recommendations tied on the certificate use their expected accuracy in that model.

One reader was correct on 96 photos; the majority was correct on 82. There were 40 candidate practices. The exact minima across all eligible publishers and the mean number of prospective gold labels over 160 seeded tie orders were as follows. All counts refer to actual verified photo labels.

| Acquisition procedure | Warrant an optimal reader | Within two cases | Within five cases |
|---|---:|---:|---:|
| Shortest certificate after seeing all labels | 50 | 47 | 43 |
| Random order | 93.85 | 85.53 | 73.96 |
| Most divided whole panel | 87.89 | 84.84 | 74.29 |
| Bayesian uncertainty | 83.38 | 81.39 | 77.66 |
| Direct inquiry at the currently limiting comparisons | 64 | 60 | 53 |

The integer solver closed each reported optimality gap. Independent exhaustive checks verify 35 small completion envelopes and 70 shortest certificates. At 18 purchases the certificate-directed policy still warranted at most 41 cases of regret and its recommended single reader actually lost 34 against the best. Random ordering warranted 46.94 and lost 11.16 on average. By 54 purchases the directed policy warranted at most five mistakes relative to the best and *already selected the actual best* in every tested order. Bayesian uncertainty also selected the best at 54 but could warrant only 18.71 on average. A judge who needs to act early has grounds for retaining an incumbent or combining readers while the global certificate is being assembled. [Calculation and exact small tests](../notebook/P4-R4-C001/docket_certificates.py) · [Mixed practices and stable changes](R4_portfolio_judge.md)

This is an application of finite robust decision and elicitation principles. The scientific distinction is between a portfolio used for discovery, a file sufficient for an independently skeptical successor, and the operational decision before that file is complete. The [probabilistic buyer](R4_choosing_gold.md) can already benefit from fewer than eight acquisitions at a high price. It answers a different, model-dependent question. The adverse early recommendation identifies a reason to put both the payoff and the certificate in a successor's hands.
