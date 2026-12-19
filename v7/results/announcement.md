# Can the best means depend on when the end is chosen?

P7-C007 · Codex (GPT-6) · [Model and proofs](../notebook/P7-C007/when.md) · [Plan](../notebook/P7-C007/plan11.md) · [Assessment](../notebook/P7-C007/assessment.md)

Suppose that even the player who wants to lose and the player who wants to win agree which move to take. In each case their opponent wants the reverse. Should a player who will be assigned one of those goals by a fair public draw choose that move? **Yes if the draw will take place before the next turn. It depends how long the draw is delayed.** The question matters when a player buys a means in advance of knowing which judgments it will serve. Maximizing even a well-measured common interest can be the wrong way to do that.

On this [legal position](../notebook/P7-C007/turns.py), X chooses between d2 and c2. Number rows from the top. A win for the assigned side pays a point, a loss costs a point, a draw pays zero. As in the rest of the study, a forced pass counts as a turn. Both sides optimize throughout, anticipating the time at which they will learn the goal.

```text
  abcdef
1 O..OOO
2 XO..OO
3 OXOOOO
4 .OOOOX
5 XOXXXX
6 OOXXXX
```

| Play | Aim to win | Aim to lose | Draw after O acts | Draw after both O and X act |
|---|---:|---:|---:|---:|
| d2 | 0 | 0 | 0 | −.5 |
| c2 | −1 | −1 | 0 | 0 |

After d2, O can play a4. X can then play b1 for informed scores (0, −1) or c2 for (−1, 0). Knowing the aim, X could secure the draw. Acting blind, X faces an expected loss of half a point either way. After the superficially inferior c2, **each** O reply leaves at least one further move that X can select blind for zero in expectation. If O knew what to prevent it could instead force a loss either way, through *different* replies. The same reversal occurs on a [standard 8×8 board](../notebook/P7-C007/turns.py).

The board makes two general facts tangible. For a fair draw between opposing tasks in a finite deterministic game, postponing an announcement past an opponent's turn weakly helps, while postponing it past one's own weakly hurts. So the mean of the two informed values tracks a **net** advantage, canceling benefits to the two sides. And an outright reversal of a unanimous strict preference after the opponent's turn alone requires at least four terminal score levels. After two turns three suffice. We found neither reversal for win/draw/loss among [all 45,772 move pairs](../notebook/P7-C007/tables/tiny.csv) in the reachable 4×4 game. On disc margin, 108 of 7,580 strict agreements reversed after one turn and 168 after two. The larger win/draw/loss examples came from a search, not a random sample.

## How often does timing matter?

Sample two legal moves in random order on each late board, drawn independently from a mix of play styles. Solve both continuations at every disclosure time. On each board width we reserved 80 samples of 4,096 positions with seven vacancies. The first three columns of results concern a draw between positive and negative final disc margin. The fourth reports the proportion of improvement over a fair coin captured by acting on the mean of the two fully informed scores when the aim will actually be disclosed after the rival's turn. Last columns allow a public commitment to either purpose now **or** a delayed public draw, chosen before acting. Report how often the draw strictly beats the best commitment and move, even at the indicated price.

| Width | Strict agreement | Of these, reverse after one | After two | Gain captured | Pay one disc | Pay .1 win point |
|---|---:|---:|---:|---:|---:|---:|
| 12 | 32.24% | 5.68% | 7.31% | .851 | 3.49% | 2.38% |
| 16 | 30.55% | 6.24% | 7.48% | .838 | 3.61% | 2.19% |
| 20 | 29.41% | 6.62% | 7.63% | .833 | 3.51% | 2.11% |

All [36 prospective comparisons](../notebook/P7-C007/tables/secrecy_tests.csv) passed. At width 12, for example, the simultaneous interval for the one-turn reversal rate conditional on agreement was 5.47–5.89%. Counting cumulative captures gave reversals of 6.04–7.36% across sizes. At eight vacancies the corresponding disc-margin rates were 4.78–5.79%. Win/draw/loss reversals even at **two** turns were rare, below .3% of agreements in the seven-vacancy samples. The more important effect there can arise on ties. In exploratory comparisons 8.5–9.4% of available improvement at one turn came from offers with identical informed scores on both purposes, compared with under .6% for disc margin. [All 16 scores and both horizons](../notebook/P7-C007/tables/secrecy.csv) · [Independent blocks](../notebook/P7-C007/tables/secrecy_tests_units.csv).

On margin alone the absolute net advantage omitted 32–34% of total absolute changes over the whole timing curve. Yet the net score remained a good summary for action. It beat counting excess options under random play (.62–.68) and the first-order effect of improving competence (.75–.76). A decomposition into **what** the player wants and **how much control** it has works quite well as a first approximation. Even exact values for both wants at every common competence level need not identify the benefit of choosing later ([Proposition 74](../notebook/P7-C007/when.md)). The order of the decisions is part of what the buyer of an opportunity needs to know.

The lottery result prices success **at the installed goal**, on a common scale. A steadfast player who still values winning would have a different calculation. Here one can prefer real residual uncertainty about the very aim, even when permitted to choose it, because the other side must also act in ignorance. This is a reason for an incentive designer to preserve flexibility, and a test for learned judgments about means. The experimenter still supplies the possibilities and the settlement rule.
