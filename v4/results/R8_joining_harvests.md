# What does it buy to know which two measurements came from the same harvest?

In the earlier German wheat replay a new customer valued the smaller of yield rank and protein rank. Suppose that the two institutes still have every cultivar's historical rank in every trial, but the environment keys connecting their registries are lost. On these data a grower can recover the best old recommendation without the keys. A judge asked to **warrant that recommendation**, to a stated tolerance against every rival, has a stronger reason to recover them. [Earlier BRIWECS replay and observed population](R8_field_excellence.md) · [Follow-up design, including its timing](../notebook/P4-R8-C001/field_keys_design.md) · [Original measurement archive](https://doi.org/10.6084/m9.figshare.27910269.v1)

## One feasible join must serve all cultivars

Use the same 44 entries and 55 earlier environments. For cultivar $`i`$, yield environment $`e`$ and protein environment $`f`$ define $`a_{ief}=\min(y_{ie},p_{if})`$, using the measured fractional midranks. A feasible join is a common permutation $`\sigma`$ of the protein environments, restricted to agree on any retained keys. A cultivar's old return is $`A_i(\sigma)=\sum_e a_{ie\sigma(e)}/55`$. Its sharp lower and upper scores pair its ranks in opposite or the same sorted order inside each known group, respectively. Swapping two out-of-order partners gives the rearrangement inequality for the minimum. Every proposed permutation carries the entire cultivar panel with it.

The worst regret of recommending entry $`i`$ is $`\max_j\max_\sigma(A_j(\sigma)-A_i(\sigma))`$. Each inner maximum is a linear assignment of the *difference* of the two payoff matrices. Independently arranging the best competitor's score and the candidate's worst score can produce incompatible histories. For a mixed planting policy $`w`$, the lower return is the minimum assignment for $`\sum_i w_i a_{ief}`$. The assignment dual and the simplex constraint give a single linear program for the best mixed guarantee. The [checker](../notebook/P4-R8-C001/field_keys.py) compares the dual value with an actual adversarial assignment.

| Retained environment keys | Tommi's sharp old return interval | Maximum old regret for choosing Tommi |
| --- | ---: | ---: |
| None | [.45856, .50063] | .08393 |
| Year only | [.45856, .50063] | .04186 |
| Location only | [.46195, .49979] | .02389 |
| Treatment only | [.46300, .50063] | .03932 |
| Location and treatment | [.47209, .48626] | **0** |
| Exact match | [.47759, .47759] | **0** |

Tommi maximizes the robust lower score, minimizes worst regret, and attains the best old mixed guarantee in all six cases. It also maximizes the truly paired old mean and earns .45349 on the 25 later measured blocks. Using the smaller of two separate mean ranks instead selects Sperber, which earned .44605 later. Knowing location and treatment proves that Tommi is optimal for every remaining old join, even though its actual cash-equivalent rank is still ambiguous. Year alone leaves Tommi's own interval unchanged but halves its maximum regret because competitor histories are constrained. These are different factual questions one might pay to decide.

An active archivist offered only individual keys starts from the pure maximin recommendation, finds the rival that could defeat it by the most and asks about the unmatched yield block with the widest possible payoff difference against that rival. It reached a guarantee of at most .02 old regret after **10 of 55 keys**, actually .01797 at that stopping point. In 100 seeded random orders the same rule for stopping took 16–28 keys, mean **22.5**. Every sequence selected Tommi. The comparison measures the cost of a certificate on a historical panel; it produced no additional crop yield over the other Tommi recommendations.

## What happens if the customer needs both ranks to clear thresholds?

Pay one when both ranks reach nominated thresholds. Without matching, the feasible count for one cultivar with $`n_y,n_p`$ qualifying observations in $`N`$ environments runs from $`\max(0,n_y+n_p-N)`$ to $`\min(n_y,n_p)`$. The [threshold replay](../notebook/P4-R8-C001/crop_contracts.py) evaluated all pairs from $`.25,.50,.75`$ after the initial result, using original roster order to resolve ties. Each cell below gives later successes out of 25 for the robust, independent-pairing and paired-old recommendations.

| Yield threshold | Protein .25 | Protein .50 | Protein .75 |
| ---: | ---: | ---: | ---: |
| .25 | 23 / 23 / 23 | 15 / 15 / 15 | 12 / 12 / 12 |
| .50 | 21 / 21 / 21 | 9 / 9 / 9 | 7 / 7 / 7 |
| .75 | 7 / 7 / 7 | 4 / 4 / 4 | 0 / 1 / 0 |

At the last pair, every cultivar has worst permissible count zero. The tie choice Kronjuwel, independent choice Tommi and paired choice Patras served 1, 5 and 6 of the 55 earlier environments, respectively. The paired advantage in choosing an old producer did not transfer to a higher hit rate later. For the other eight threshold pairs all three procedures chose the same cultivar. The extra record has demonstrated value for certification and exact historical use. The second question, whether a buyer in a changing climate is better served by acting on it, has its own evidence.

**Evidence and thesis.** Retrospective decisions on physical wheat measurements, P4-R8-C001, Codex (GPT-6). This is an exploratory follow-up using the already examined later years, with hypothetical customers and missing keys. Optimal assignment and bounds on matched marginals are established. The quantitative application joins W1's competing exemplars, W2's distinction between a warranted act and its precise value, and W4's priced search for a missing reference. Restoring the correct relation between existing observations can be a substantive scientific act even for two growers who would plant the same thing. [Wang et al., primary study](https://doi.org/10.1038/s41597-024-04332-7)
