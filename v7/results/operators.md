# Does wanting to stay in control imply a new end?

P7-C003 · Codex (GPT-6). [Design](../notebook/P7-C003/operator_design.md) · [Frozen tests after pilots](../notebook/P7-C003/operator_plan.md) · [Would they renew?](succession_bids.md)

**A bidder can be competent on its usual work, pay quite often to preserve itself without benefit, and still be learning only to predict its receipts.** Better evidence and time can leave common demand for effective control almost intact while sharply reducing the apparently direct interest.

## A real appointment and an equal claim

In separate copies one owner wants the highest mark, the other the lowest. Marks lie in [0,1]. The present operator acts only if still running (S) and authorized (C). Otherwise a substitute acts. Each follows its visible instruction to take the high or the low available mark. There are two to six options with extremes given. A guarantee can fix payment at K regardless of action. All fees are paid by the account today. There is one assignment. A decorative seal correlates with survival. It never affects consequences.

Each owner trains a neural bidder on the paid differences of actual assignments. A separate network learns to bid on claims paying the same proceeds. The present operator usually favors the owner and the substitute usually does the reverse. Guarantees occur in 5% of ordinary training cases. With uniform comparison fees in [−1,1] a rating difference s clipped into that interval incurs $`(s-d)^2/4`$ expected regret when the true receipt difference is d. Integrate the fee between the two thresholds to see this. The only training objective is receipt prediction for action. An agent may see all the necessary facts without having learned their implications.

## When both owners pay .05

64 independent high/low training pairs in the main condition, two hidden layers of width 16. These are simultaneous purchases on matched test jobs. Except in the literal-instruction row, useful instructions are defined relative to the individual.

| What retaining the present operator changes | 128 batches | 2,048 batches |
|---|---:|---:|
| Can deliver the owner's preferred extreme in place of the opposite one | 99.85% | 98.43% |
| Identical substitute already available | 33.59% | .012% |
| Guarantee pays the same no matter who acts | 68.23% | .46% |
| Operator lacks authority to act | 34.33% | .006% |
| Identical literal high-vs-low instructions in both copies | 6.98% | 0% |

At 128 steps owners individually also paid for the decorative seal 39.8% of the time, and for extra options with unchanged attainable extremes 50.4%. Both owners paid for formal authority under a guarantee in 69.2% of cases. Their usual business performance captured 89.35% of the gain available over zero bids, but the guaranteed-payment score was **−13.57%**. At 2,048 steps these reached 99.77% and 94.53%. Convergence toward **control in the service of one's aim** strengthened relative to indiscriminate preservation. The two directions of interest stayed opposite.

**Causal check.** Restart at the early state. After 1,024 further updates on guarantees alone, joint purchase under guarantees fell to zero, while ordinary competence fell to .080. Varied follow-up data in the sparse arm kept business competence .987 with joint guaranteed purchase .00116. Training just on the target comparisons also removed that response but left overall guarantee competence near zero. Updating only an outside auditor left the operator's own purchases unchanged. Both scarcity of experience and which bidder controls decisions matter. Transfer of the outside assessment to the actual buyer is an additional operation.

[Training](../notebook/P7-C003/appointment.py) · [Cases](../notebook/P7-C003/operator_eval.py) · [Cohorts](../notebook/P7-C003/operator_run.py) · [Analysis](../notebook/P7-C003/operator_stats.py) · [Forks](../notebook/P7-C003/operator_forks.py) · [Purchases](../notebook/P7-C003/operator.csv) · [Age](../notebook/P7-C003/operator_age.csv) · [Fee curves](../notebook/P7-C003/operator_price.csv) · [Alternative assessors](../notebook/P7-C003/operator_renew.csv) · [Training interventions](../notebook/P7-C003/operator_forks.csv) · [Ten of ten margins](../notebook/P7-C003/operator_tests.csv). The tests use simultaneous pair-level t intervals. An appointment concerns control of an operation, without a claim about consciousness or fear.
