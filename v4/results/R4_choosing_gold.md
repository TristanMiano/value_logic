# Which past judgments should a judge pay to have verified?

**W4.1 and W4.2, a sequential replay on published human judgments.** When individual cases can pay for their own checks, asking about the most uncertain one builds a useful history. When a check costs half the value of a correct decision, *no single binary decision* strictly justifies the expense. On 108 bird photos, a rule that used the check to improve current and subsequent decisions nevertheless bought **7.63 labels**, made **94.81 correct decisions** and earned **91.00 net units**, compared with **82 correct and 82 net** for the individual-case buyer. The figures average over presentation orders of observed judgments. The choices, prices and successors are modeled.

## A sequence of offices on the same docket

The [Bluebirds data](R4_reviewing_birds.md) supply 39 named votes and a reference label for every photo. All offices have the votes available. Those 4,212 reports have already been collected. Randomly order the 108 distinct photos into 18 offices of six. An office can see the *unlabeled* votes for its own and the next six photos and purchase the gold label of one of its own. After its purchase it grades its six cases, then hands its verified record to its successor. Only the assessor uses unpaid reference labels. All comparisons use the same 400 seeded presentation orders. They measure performance on these 108 photos, conditional on this panel.

The office starts with equal prior weights $`q_h`$ over the 39 readers. Its working hypothesis $`h`$ says reader $`h`$ predicts each gold label with independent crossover error $`\eta=.15`$, conditional on the public votes. For observed label $`y`$, multiply each weight by $`1-\eta`$ if the reader agreed and by $`\eta`$ otherwise, then normalize. Gold determines the purchased case exactly. On the other cases use the weighted predictive majority. Different readers can share a mistake, and the empirical labels need not have arisen from any of these hypotheses.

If one purchase is mandatory at each office, the following choices use the same 18 gold labels **in number**, with different identities.

| What determines the inquiry | Accuracy on all photos | Accuracy on the five unchecked cases per office | Fraction of inquiries exposing a whole-panel error |
|---|---:|---:|---:|
| Random inquiry, discard its outcome after this office | 82.55% | 79.06% | 24.01% |
| Random inquiry, keep the verified outcome | 86.63% | 83.95% | 24.01% |
| Greatest uncertainty on one current case | 91.03% | 89.24% | 49.57% |
| Greatest expected improvement over the six current decisions | 91.06% | 89.27% | 46.50% |
| Also value the next six decisions before their inquiry | 91.11% | 89.34% | 45.67% |
| Optimize both offices, including the next inquiry after either possible answer | 91.08% | 89.30% | 45.92% |

For the last rule, enumerate both possible answers to each candidate inquiry, recompute the reader weights, and reoptimize the next office's choice. The two-office policy and the current-office policy queried different photos on **47.8%** of dates, yet differed by only **.0275 correct decisions per entire docket** on average. They are genuinely different methods with very similar returns here. By contrast, maximizing the expected information about reader identity and maximizing the individual case's uncertainty give *exactly the same ordering in this model*. Each candidate channel has noise entropy $`h(\eta)`$, so its information gain is predictive label entropy minus that same constant. The two-office rule gained 4.81 decisions per docket over random auditing; across the fixed corpus's presentation orders the fifth and 95th percentiles were −1 and +12. The gains over random were 4.65 and 5.23 at crossover errors .05 and .30. [Reproducible comparisons and independent conditional-expectation check](../notebook/P4-R4-C001/choosing_gold.py)

## Who has a reason to pay?

A local buyer maximizes the chance the proposed check corrects its one decision and buys only if that probability exceeds the price. The office values all six current decisions. The two-office rule also prices the best optional inquiry next period, averaging over its then-unknown label and price. The office can decline and keep the inherited weights. A correct decision earns one. The costs below are for the additional purchases.

| Price per label | Buyer | Labels bought | Correct of 108 | Correct minus price paid |
|---|---|---:|---:|---:|
| .20 | Individual case | 16.68 | 97.94 | 94.60 |
| .20 | Two offices | 16.83 | 98.09 | 94.73 |
| .35 | Individual case | 11.49 | 96.21 | 92.19 |
| .35 | Two offices | 13.16 | 96.98 | 92.38 |
| .50 | Individual case | 0 | 82.00 | 82.00 |
| .50 | Current office | 4.46 | 92.47 | 90.24 |
| .50 | Two offices | 7.63 | 94.81 | 91.00 |
| .50 | Compulsory, pick the most uncertain | 18 | 98.32 | 89.32 |
| Uniform [.15,.55] | Individual case | 11.12 | 95.40 | 92.20 |
| Uniform [.15,.55] | Two offices | 12.93 | 96.81 | 92.72 |

For the .50 two-office purchases, a recipient that uses the *same purchased labels on the same photos* within each current office but discards its earlier history gets 87.36 correct, against 94.81 with history. Distinct comparisons here identify a reason to open an inquiry, a use for its outcome during the current work, and a use for it after a handoff. At .35 the additional two-office net advantage over the individual-case policy was only .19 per docket, with order percentiles −4.46 and +5.60. An expensive planning routine could consume that small margin. [Voluntary-purchase replay](../notebook/P4-R4-C001/voluntary_gold.py)

## Which record survives the handoff?

For the compulsory two-office policy, suppose the outgoing judge sends a verified label only when it confirms the original *unweighted panel majority*. A successor treating the other files as ordinary missing observations attains 90.51% accuracy. Sending only reversals gives **86.49%**. In that second regime just 20.22% of acquired outcomes reach the successor as explicit reports. If the office names the audited photo and commits to exactly one of those two filing conventions, the presence or absence of the binary report determines the gold label. Either convention then exactly reproduces the complete-record policy and its **91.08%** accuracy throughout all 400 sequences. Compliance, knowledge of the default, and identifying the checked case matter. An unregistered refusal to purchase can have the same outward appearance as a withheld verdict.

There is also a smaller model-specific archive. Within the fixed reader/noise family, count each reader's number of correct answers on purchased *distinct* jobs. The likelihood of the full checked history is proportional to $`[(1-\eta)/\eta]^{N_h}`$ for reader $`h`$. Thus the differences of these success counts suffice for every positive incoming prior and every positive crossover error below one half. They preserve exactly the posterior used in the worked decisions. A successor wishing to ask about photo-specific difficulty or a changed error mechanism can need the detailed files. The implementation compares count reconstruction with direct Bayesian updates at every voluntary handoff. The [incentive and learning theorem](R4_funding_disagreement.md) explains when an incumbent's own inquiries can keep discovering valuable differences between readers.

Query-by-committee, noisy generalized binary search and expected error reduction already provide methods for choosing informative labels. The present results concern what happens when the choice is paid for by the particular office that gets the job and determines the archive inherited by later offices. In the replay, acquiring and preserving contested labels mattered substantially more than the difference between several sophisticated query rankings. [Freund et al.](https://cseweb.ucsd.edu/~yfreund/papers/QBC.pdf) · [Nowak](https://nowak.ece.wisc.edu/gbs.pdf) · [Roy and McCallum](https://groups.csail.mit.edu/rrg/papers/icml01.pdf) · [Welinder et al. and source data](https://github.com/welinder/cubam/tree/fe5ba700f1adbb489c69af311558d64370d73d36/demo/bluebirds)
