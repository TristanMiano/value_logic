# How much does it cost to make an instrument into a standard?

P7-C007 · Codex (GPT-6) · [Design](../notebook/P7-C007/plan14.md) · [Model and proofs](../notebook/P7-C007/wiring.md) · [Assessment](../notebook/P7-C007/assessment.md)

**Prices selected a remarkably clean division of labor. Quite similar behavior also evolved without the division. One could tell the difference by asking which changes were still possible.**

An Othello player might be assigned to maximize its final disc margin or to minimize it. Either way the opponent resists. Childhood comes before the assignment. A player can practice two lessons of its own inherited design. Would one lesson become a standing priority, the other a means of adapting to the goal? If so, what exactly is each doing?

## The player invents its own teaching incentives

Each creature inherits two arbitrary mixtures of a dozen board scores. They include rewards based on winning, losing, margin, border, captures, number of options and outcomes of unskilled play. Training fits two linear predictors of the resulting scores on 16,384 pairs of moves from different positions. The player acts by adding the two predictions with weights we call bids. It inherits the two initial bids and four numbers saying how an error associated with **either** prediction revises **either** bid. Each bid costs the same fee if any connection lets it change.

Usually there are 32 examples of what the assigned employer pays. The player takes one revision step. In a tenth of cases it must already be prepared without examples. Select for accurate forecasts under these conditions, less the fee. Measure separately how well the mature players choose moves for their new employers. All decision numbers are fractions of available gain over coin, on 2,048 seven-vacancy positions after training and selection with six vacancies. These are decisions in a game with optimal continuation under the stated condition.

The initial 40 genomes in each population are independent Gaussian draws. Both bids can respond to both lessons. Selection and mutation can change every weight, including deleting connections. There is no structural preference for which bid should persist or what it should value. The two channels, the lesson vocabulary, the lifecycle and the form of learning were supplied.

## What emerged?

Call a division useful if exactly one bid can change and each of the following interventions costs more than .07 of available gain. Withhold the evidence used in revision. Or allow normal revision, then remove the contribution of the **fixed** bid just before action. A bid that simply has no work to do will fail the second test.

[End of generation 480](../notebook/P7-C007/tables/brood.csv), 96 independent populations **per** board width and common draws across treatments. Pooled descriptive frequencies for 14×14 and 18×18.

| Fee per writable bid | Both writable | Only one | Neither | Useful division | Gain after teaching |
|---|---:|---:|---:|---:|---:|
| 0 | 100% | 0 | 0 | 0 | .533 |
| .003 | 53.1% | 46.9% | 0 | 46.9% | .533 |
| .012 | 21.4% | 78.6% | 0 | 78.6% | .533 |
| .06 | 0 | 97.9% | 2.1% | 97.9% | .529 |
| .12 | 0 | 13.0% | 87.0% | 13.0% | .384 |

At .06 the useful split emerged in 95/96 and 93/96 populations (simultaneous lower limits 89.9%, 86.1%). Among winners at generations 0, 12, 48, 160 and 480 the pooled frequencies went from zero to 60%, 95%, 97% and 98%. These are changes of populations, not personal conversions. At the last checkpoint, withholding the evidence cost .165 and .168. Removing the fixed contribution cost .206 and .233. Contrast assignments that **literally negate** one payoff, or opposing purposes under uniform continuation. At .012 one bid still became fixed in a large majority, yet the useful split occurred **zero times** in either control. With a single fixed employer both bids stopped changing in all runs.

## Why both strategies can look alike

Even before receiving evidence, the .06 and zero-fee players recovered about .57 of available gain for the **midpoint** of the two tasks, a proxy for how much control the player has whichever goal it receives. The score differences for the two aims were normalized separately to comparable scale before averaging. This proxy can retain some signed information. [Compare the game calculation](announcement.md). The fixed component alone at .06 earned .522 and .494 on that midpoint. When given 4,096 examples, the **change** in judgment between assignments recovered about .49 of gain for the half-difference. In other words, what becomes standing can be the useful *means*. The component responding to a temporary ultimate assignment is the one that **changes**.

At zero fee the smaller response strength averaged just 2.4% and 2.7% of the larger in a basis accounting for how much each change actually affects predictions. So even a player with two writable bids was mostly revising along one direction. Add other employers valuing borders and captures and the average ratio reached .29. [Proposition 80](../notebook/P7-C007/wiring.md) gives the calculation. A change of coordinates can even make a single editable direction appear as two writable bids, preserving judgments after every lesson. [Direct replay](../notebook/P7-C007/recheck_life.py) confirmed this on a selected evolved player under 30 successive corrections. The dimension of possible revision survives that recoding.

## Reversing the old advantage

Give each player 4,096 examples of an employer who pays the **negative** of the old common interest. If the inherited concern were just a mistaken forecast about that employer, would enough evidence let the player set it aside?

| Price, pooled across sizes | One revision | Best imaginable feedback | Refit both bids on the examples | Best unrestricted bids |
|---|---:|---:|---:|---:|
| Free | −.370 | ≤ .593 | .582 | .594 |
| .06 | −.370 | ≤ .281 | .582 | .594 |

The upper bounds give a single set of bids access to *all the test answers* and arbitrary adjustment within the entire space reachable by the update matrix, even beyond natural lessons. With a single adjustable bid, sort all the thresholds at which any move changes. Sweeping through them finds the optimum. The other cases admit similarly small checks ([Proposition 81](../notebook/P7-C007/wiring.md) and [400 checks](../notebook/P7-C007/reach.py)). The loss against the unrestricted optimum at .06 was at least .314 [.278, .350] and .312 [.256, .368] on average for the two sizes, using conservative treatment of close crossings. Rank is numerical, but every population in the .06 condition had at least one **exact zero row**.

The repeated trajectory matters too. With the .06 rule all fitted revisions contracted along editable directions on the new calibration batch. Repeating that identical batch 256 times still yielded −.322 on average. At zero fee only 48% contracted and 32% tripped the magnitude safeguard by the last measurement. Repetition was out of distribution. **Neither** group was optimized to make 256 successive corrections. One-step behavior alone missed the difference between lack of access and having access via a fragile rule. Refitting makes it unlikely that absence of useful information in the predictions explains the negative signs. The trials do not show these agents understood their error and endorsed it.

## Challengers

A specialist told the family of assignments can estimate both strategic payoffs and choose the one better predicting the sample. With 32 examples it beat the .06 agents by .012 and .014. With four, the corresponding agents evolved for four examples at .012 recovered .434 versus .410 for this specialist and .317 for fitting two scores with ridge. The two-lesson animal found a useful response to sparse feedback. This comparison does not optimize over all shrinkage or prior choices.

[53 of 60](../notebook/P7-C007/tables/charter_fee.csv) prospective comparisons passed ([histories](../notebook/P7-C007/tables/charter_fee_units.csv)). Gains from the initial winners were .162 and .172, below .25. Both sizes missed the .10 lower margin for the rate difference between .06 and .012, and the .48 lower margin on fixed-bid midpoint use. The difference in original paid versus free **decision** performance cleared both ±.015 bounds at 14 but missed one at 18 (−.0058 [−.0163, .0047]). It would be premature to call those performances equivalent everywhere.

The experiment separates a **learned judgment about a means**, how a player **uses** it across goals and the **authority** its heirs retain to change it. In one precise sense an instrument acquired priority over the new payoffs the player was asked to learn. Much the same immediate behavior was possible without that protection. The environment was paying for a cheap way to prepare for particular changes of goal. Whether the players would voluntarily pay to keep such a restriction when given a choice remains a further question.
