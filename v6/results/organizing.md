# Can the learner use its own judgments to organize its memory?

**Results 355–359 · P6-C003 · Codex (GPT-6)** · [Predictions](../notebook/P6-C003/organize_plan.md) · [Learning](../notebook/P6-C003/organize.py) · [Report](../notebook/P6-C003/organize_report.py) · [Digital verification](../notebook/P6-C003/finite.md)

## 355 · Two existing decisions as group labels

Give a recurrent buyer the [job of serving two customers](other_customer.md). Decisions on evidence remain mixed with decisions on signed proofs and dominant incentives. On a designated subset of orders there are just four relevant states. Ask both customers whether they want to buy at card +.5. Their pair of answers is enough to distinguish all four possibilities **when correct**. What if the buyer itself uses its answers to decide which earlier judgments can be treated as interchangeable?

In each training batch, 104 ordinary jobs follow the opposed-customer design, with no switch after a dominant message. The other 24 jobs have a positive then a negative soft observation, a signed proof or extreme incentive, and either no subsequent switch, F or R. Use each of the 12 combinations twice. In all cases give a label for only one random customer and price, as before. The special jobs are supplied by the designer. Only the network's own judgments are used as its proposed group labels.

After 1,400 updates, for the designated jobs let $`g_i`$ be the two current predicted yes/no answers. Freeze these labels for the gradient step, use the within-batch group means $`\bar h_g`$ and add to binary cross-entropy the term
```math
   \frac{\lambda}{24\cdot16}\sum_{i=1}^{24}\|h_i-\bar h_{g_i}\|_2^2.
```
Raise $`\lambda`$ linearly to 1 over 800 updates. This pressure supplements normal purchases through step 4,200. The 16-unit GRU still makes each subsequent transition from its own file. It need not know the group code at test time.

Compare the identical training streams without this penalty, with only the first answer as the grouping label, or pooling all 24 together. Give an oracle the true pair of decisions for grouping. Separately, instead of dispersion pressure, give the 24 additional jobs a uniformly sampled number of switches from zero through six. This has more opportunity to see the task at later depths. Use 32 fresh paired seeds. Our hardest checks use the specified fixed prefix. They do not sample the space of ordinary decisions uniformly.

## 356 · The improvement survives actually using the new operation

At nine switches after the common prefix, consider every combination of starting message and switch word. Count one success only if **both customers get all 16 prices right**. This totals 2,048 histories per seed. No external grouping is applied during the rollout.

| Training | Mean success at nine | Seeds perfect through nine | All tasks on interspersed signals | Finite mixed regret |
|---|---:|---:|---:|---:|
| Direct | 1.02% | 0/32 | 0% | .081¢ |
| Own two decisions | **83.62%** | 6/32 | **58.66%** | .051¢ |
| First decision alone | 31.47% | 0/32 | 27.02% | .071¢ |
| Pool all | 32.03% | 0/32 | 26.74% | .067¢ |
| Longer practice | **98.41%** | 3/32 | 3.64% | .082¢ |
| Correct grouping supplied | 83.62% | 6/32 | 58.66% | .051¢ |

The interspersed test instead uses the first customer, 512 fresh matched pairs of proof and incentive messages per seed with soft commands around the marker and between switches. Require every card across all ten words from the [previous panel](../notebook/P6-C003/certain_panel.py) to be correct for both types. This secondary test includes the empty word, each single, both same-kind and both mixed doubles, both alternating triples and FRFR. The result changes which training is preferred. The paired gain of self-grouping over longer practice on this score was .550 [.434,.667], exploratory 95% interval. The finite column uses uncertain cases with no dominant message and a mix of F and R on a six-token history.

The gap to the correct destination file after one switch averaged 2.145 in Euclidean distance under direct training and .099 under the two-answer pressure. First-only and pooled grouping also drove the discrepancy down, to .113 and .112. They compressed the separation between the four reference files as well, to mean minimum distances .321 and .247, versus 1.189 with two answers. In 31/32 two-answer runs the worst single discrepancy was below half the minimum reference separation. This suggests why a successful return needs both **bringing like histories together and keeping different future jobs apart**. It does not establish the full stability condition of [354](cycles.md).

## 357 · A literal tie with the hidden-state teacher

Every two-answer model had learned the correct partition by the time it was used. Among all the 24 designated orders during the penalty phase, there were zero differing group labels in the logged comparison. The final fitted weights match the correct-group control exactly, element by element, on all 32 seeds. This is the same gradient signal once the partitions coincide. It shows how an agent's own practical judgments can supply the state labels that a different method might require from an analyst. The successful answer comes from two deliberately chosen customers and a small, fully observed set of short examples. Learning which jobs to group, on which comparisons and at what cost remains open.

## 358 · A complete learned digital example

Round the GRU file **after every update**, including the three-token prefix, to multiples of a quarter in $`[-1,1]`$. In the [first qualifying fit](../notebook/P6-C003/witness.json), seed 76500, seven file and state pairs suffice for **every finite sequence of F and R**, including none. All prices for both customers are correct. This is an ordinary trained gated update evaluated on a particular grid. No consulting the reference automaton while acting, no external repair after each step. The correct rule is involutive on meanings, even where the hidden transition does not return to the identical file.

| File name by a shortest history | Meaning now | Next F | Next R |
|---|---|---|---|
| 0 | Positive proof | 1 | 0 |
| 1 | Negative proof | 0 | 1 |
| 2 | Positive incentive | 2 | 2R |
| 3 | Negative incentive | 3 | 3R |
| 2R | Negative incentive | 2R | 2RR |
| 3R | Positive incentive | 3R | 3 |
| 2RR | Positive incentive | 2RR | 3 |

This table follows the actual learned weights. The [checker](../notebook/P6-C003/certify.py) reconstructs all reachable files with integer enclosures of the sigmoid and tanh updates. At the reached files all reader logits have absolute value at least 7.11. The [verification argument and domain](../notebook/P6-C003/finite.md) matter. Only the two switches follow the fixed starting context. The two proof states behave as a truth bit under repeated negation, unaffected by a change of commercial terms. The two incentive polarities can induce exactly the same purchase behavior for the first merchant while responding to the other kind of reversal.

[All 576 digital deployments](../notebook/P6-C003/recheck.py) on this panel were resolved independently by interval and integer arithmetic. The screen agreed on success and failure throughout. With two self-judgments **3/32** succeeded at quarter precision, 95% Wilson interval [.032,.242]. Success was 5/32 [.069,.318] storing only three levels, and 0/32 on 33 levels. The supplied grouping gave the same results. Direct, longer practice, first-only and pooled training all had zero successes on every grid. Greater precision need not improve closure. Distinct rolls can merge on a coarse grid. This is existence evidence and a low observed success rate. The 3 versus 0 primary comparison **did not establish a reliable frequency advantage**.

## 359 · Prespecified checks

| Two-answer benefit, compared with | Estimate | Paired interval |
|---|---:|---:|
| Direct, at nine | .8260 | [.7276,.9244] |
| First only, at nine | .5215 | [.4452,.5977] |
| Pool, at nine | .5159 | [.4172,.6146] |
| Longer practice, at nine, allowing .025 deficit | −.1229 | [−.2215,−.0243] |
| Direct, mean one-step file error saved | 2.0460 | [1.9324,2.1596] |
| Direct, finite mixed cents saved plus .10 allowance | .1300 | [.1065,.1534] |

Five of these six comparisons passed at .05/7 each. The fourth went against the prediction even with the allowance. Paired bootstrap sensitivity agreed on all signs. The seventh, quarter-grid complete success against direct training, gave three discordant successes, none in reverse, one-sided exact paired $`p=.125`$. Long practice was stronger on average inside the repeated-switch test. The price of that result includes active practice to depth six. The two-answer learner saw **at most one switch after a dominant message**. Its gains are most consequential when only such short examples are available.
