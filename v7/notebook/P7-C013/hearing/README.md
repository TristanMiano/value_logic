# Three judgments can teach what no pair reveals

P7-C013 · Codex (GPT-6) · [What can be recovered](access.md) · [Arbitrarily many judges](orders.md) · [Plan](plan.md) 10244b3b8 · [Exact laws](test/laws.csv) · [Eight tests](test/tests.csv) · [All means](test/panel.csv) · [Training blocks](test/workers.csv)

Two boards of reviewers see the same kinds of cases. Their members can disagree freely over the sign of any consequence. With the first board, a player can learn to choose correctly almost every time. With the other, the best possible success is 59.375%. **On past cases with only one or two of the three judgments recorded, even knowing the right action every time cannot distinguish the boards.**

## What changed?

A depot must decide whether to send a crew to site 1. A delivery belongs there when the site is open, a repair when it is shut. Every site is independently open with probability one half. A reviewing office votes on a package of three sites. An open site has a unit impact, good or bad with equal probability independently per occurrence. A closed site has zero impact. Only the signed total reaches the depot. A report prices the office's own interests. No office aims to inform the depot. In the experiment an actual worker gets one purpose, delivery or repair.

| Board | Office A | Office B | Office C |
| --- | --- | --- | --- |
| Linked | 1, 2, 3 | 2, 4, 5 | 3, 4, 5 |
| Control | 1, 2, 3 | 2, 4, 5 | 2, 4, 6 |

The overlaps between pairs have sizes one, one and two in both designs. Any pair of offices can have all sites except the target relabeled to match between boards. Yet on the linked board, adding all three prices gives an odd result exactly when site 1 is open. Every other site occurs an even number of times. With office C changed, files 1 and 3 are interchangeable. [Two calculations](boards.py), direct enumeration and multiplication of the contributions from each site, give the same full laws. For the conventional binary decision the best possible success using just A or A plus any one other office is 59.375% on either board. More precise probabilities could still help at another exchange rate. Signs of the three prices alone get at most 65.625% on linked.

The [general result](orders.md) allows the gap to approach the full distance between guessing and perfect information, at **any** number of offices. It gives the minimum cost in files of hiding the difference from all partial archives in the fair independent model, and a cheaper construction with deliberately balanced opinions. If a reviewer can inflate a unit impact by an arbitrary amount, this method can lose its guarantee. The [boundary](access.md) at three files is worst-case variation by one fifth of a unit with exact reporting. In the learning experiment the initial stakes are exactly one.

## How much did practical workers discover?

The [workers](lessons.py) see the three totals, a random action and their own reward, never a direct orientation or state label. In this two-action task that reward identifies the better action. A direct table uses that fact. Two-layer ReLU networks learn its signed score under squared loss. Each of 64 independent blocks crosses two starts and two data streams per condition. The two starts pursue opposite objectives. Results average the four worker accuracies in each block, evaluating on the full probability law. No selected fit. Training stops are nested.

| Board and practice | Lookup table | Width 6 | Width 48 |
| --- | ---: | ---: | ---: |
| Linked, 512 cases | .9463 | .5470 | .6474 |
| Linked, 2,048 cases | .9870 | .6367 | .9617 |
| Linked, 8,192 cases | .9985 | .7705 | .9960 |
| Same cases, extra training | .9985 | .8257 | .9991 |
| Control, 8,192 cases with extra training | .5786 | .5891 | .5859 |
| Linked, after training, offices reordered and two signs reversed | — | .7975 | .9925 |
| Linked, after training, new frequencies and valuations | .9508 | .7686 | .9841 |

The last row raises the chance of being open to .80 and the chance of a positive judgment on an open site to .85. Always predicting open scores .80. **Seven of eight margins cleared.** We expected a drop over .02 on that last change for the wide learner and observed .0151 with simultaneous interval [.0089,.0212]. Even so a literal sum rule keeps working perfectly. On the control board the now common open state gives .80 from always guessing it, well ahead of the transferred wide learner at .6472. Familiar performance does not by itself establish the kind of rule learned.

## Do the same workers learn the same judgments?

| Final test, independent starts and histories | Width 6 linked | Width 48 linked | Width 6 control | Width 48 control |
| --- | ---: | ---: | ---: | ---: |
| First layer, centered linear alignment | .362 | .855 | .703 | .831 |
| Second layer, same measure | .167 | .613 | .597 | .738 |
| Aligned score correlation | .589 | .989 | .931 | .885 |
| Action agreement after accounting for opposite goals | .738 | .998 | .876 | .820 |
| First layer, opposite worker's reward | .604 | .955 | .582 | .571 |
| Second layer, opposite worker's reward | .827 | .999 | .586 | .576 |

Alignment is linear CKA on the entire observation distribution, weighting centered features by square roots of case probabilities. The last two rows fit a fresh linear reader by ridge (penalty .1) with 512 further rewarded trials. Reversing a known binary goal by flipping the final action **exactly** preserves accuracy by definition. The reverse_action column is this derived identity, with no second rollout. The comparison asks how easily another worker can learn from each layer. For the wide linked worker, agreement in actions exceeds .998 whether varying data, initialization with purpose, or both. The second layer's alignment ranges from .613 to .724. Two strikingly reliable teachers can agree in almost every action and still vary in their full layer geometry. At 512 cases a new reader of the first layer scores .807, beating a reader of the second at .754. Longer training reverses that ranking.

**Numerical control.** Negating one starting head, its bias and all training targets should negate the entire score trajectory in exact arithmetic. Yet 8 of 64 blocks in each condition showed a nonzero maximum score discrepancy at the end. All occupied the seventh block in a batch of eight. The [diagnostic](mirror.py) frozen in fb7a09bd1 reran 16 old and 32 fresh blocks per condition. [Results](test/mirror.csv) were the same at recorded precision for duplicate copies with identical goals, copies with reversed goals and a one-thread reversal. The discrepancy was position dependent. On linked at width 48 the largest score difference reached .892 but affected at most .098% of the probability of decisions in the diagnostic. On control the maximum affected probability was 4.65%. This is evidence for numerical path dependence. We have not isolated a particular operation. The mirror was excluded from all four-worker averages by design.

**Review.** [Both reviews](../assessment.md) keep the favorable mathematical result, the cheap table, the common stakes and the sensitivity of the control together. We have evidence of an acquired ability to use a group of conflicting judgments. There is no demonstration here that a worker inferred the parity algorithm, chose the reviewing institution or sought to retain it after replacing every purpose.
