# When is learning to lose useful to a player trying to win?

P7-C005 · Codex (GPT-6) · [Exact games](agency_game.md) · [Prospective comparisons](../notebook/P7-C005/net_plan.md) · [Context](agency_prior.md)

**The second lesson has to supply information.** A player trying to get the lowest disc count against resistance may want to control what happens next just as much as a player trying to get the highest count. Simply reversing the sign of a prediction made under the original rules cannot teach that distinction. We can separate the two lessons at a fixed price in scores.

Give a network two output heads. On each position reveal only one head's reward on the two proposed moves. Keep the allocation balanced at random, identical between conditions. Teach maximization of final margin on the first head and vary the other one. For *strategic reversal*, Black optimizes low margin and White optimizes high margin in every continuation. For *negation*, the teacher keeps the original continuation and changes only the sign of its return. Some comparisons even deny the difference between future strategies by having everyone play randomly. All use [complete solutions](../notebook/P7-C005/endings.py).

## What students gained

Train on 16,384 independently reached offers of two different legal moves with 4–7 vacancies. Use statistics of each resulting board, including local patterns and tactical consequences. Freeze the network, fit a linear reader to representation differences on 256 separate offers and score its choices on 2,048 further offers with seven vacancies. Future play after the student's choice is optimal for both sides under each assigned payout. For each purpose, divide the expected gain over a fair coin by what perfect ranking could earn above that coin. The table averages both fits, 52 independent blocks per size and both sizes equally. Use width 32 across three ReLU layers, the last layer after 2,048 updates and the usual ridge penalty. [Methods](../notebook/P7-C005/audit_net.py) · [All outcomes](../notebook/P7-C005/n_nets_goals.csv).

Ten new purposes reward or penalize each of five results. They ask about winning by at least 10% of board area, winning by at most one side length, margin after a penalty for controlling corners, closeness to a target lead, or winning while behind on the border. None supplies pretraining labels. Shared game statistics, especially final margin, make this a test of related transfer. We [change that dependency](public_draw.md) separately.

| Teaching treatment | Scores per move | New purposes | All 26 |
|---|---:|---:|---:|
| Win under opposition | 1 | .275 | .293 |
| Lose under opposition | 1 | .169 | .191 |
| Two copies of margin | 1 | .297 | .322 |
| Margin and its literal negative | 1 | .295 | .321 |
| Both orientations, uniformly random continuation | 1 | .244 | .275 |
| Margin and border | 1 | .302 | .334 |
| Margin and total flips | 1 | .333 | .367 |
| Opposed victory objectives | 1 | .312 | .344 |
| Opposed margins, half-skilled pursuit | 1 | .340 | .368 |
| **Opposed margins, full pursuit** | **1** | **.375** | **.400** |
| One of 16 strategic goals | 1 | .370 | .417 |
| Signed surplus of future options | 1 | .369 | .387 |
| Both strategic margins on every position | 2 | .407 | .430 |
| **All 16 on every position** | **16** | **.470** | **.515** |
| Shuffled winning labels | 1 | .092 | .112 |

Strategic reversal improved over negation by **.082 [.069, .094]** on 8×8 and **.079 [.066, .093]** on 12×12. The advantage also survived eight vacancies with changed prefixes. Alternating just two opposed purposes came within the planned .03 margin of rotating 16 for the new purposes in both sizes. This establishes a competitive pair, with no evidence of a uniquely best pair. Learning the simpler signed count of future choices nearly tied it. Count beat all five of the previous [search products and controls](../notebook/P7-C005/legacies.csv) here. Those mixtures reached .275–.317 on the new aims after reapplying their payout weights in strategic games.

**What a user might buy.** Ten tactical features read directly with the same 256 examples reached .429 on the new purposes. This beats the alternating pair by about .054. The joint teacher exceeded that direct rule by .040 but used much richer supervision. With only 16 student examples, the joint teacher and stronger shrinkage reached .289 against .188 for the ordinary direct tactical reader. That last comparison changes regularization as well as representation. [Student budgets including alternative penalties](../notebook/P7-C005/n_scarce.csv). Counting visible labels omits differences in the cost of generating them. A teacher evaluated by score access and one evaluated by full training cost could make different choices.

**Capacity and interpretation.** Widening the alternating network to 96 reduced default transfer to new purposes by .127. Stronger shrinkage recovered .074. The fixed reader matters. The [layer audit](transfer_reliability.md) finds reproducible benefits even where the literal geometry varies. The [best-response test](intervene_game.md) measures how much survives when the learner must keep playing. A causal reading of the label intervention is warranted under the shared training protocol. The intervention changes both supervision and task competence. It does not uniquely identify the internal representation of control.

**Evidence and review.** [54 of 60 comparisons](../notebook/P7-C005/n_tests.csv) in the family shared with the layer and selection study cleared the simultaneous margins. [Units](../notebook/P7-C005/n_tests_units.csv) · [Mask and gradient test](../notebook/P7-C005/fair_check.py) · [Signed review](../notebook/P7-C005/assessment.md). The result is a way to choose informative diversity within a limited score budget. Simpler instruction and a cheaper direct rule remain live competitors.
