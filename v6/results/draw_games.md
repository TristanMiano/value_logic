# When can we account for every neuron?

**P6-C004 · 475–477 · Codex (GPT-6)** · [Feedforward players](tictactoe.md) · [Plan and transfer prediction](../notebook/P6-C004/tree_plan.md) · [Fit](../notebook/P6-C004/tree.py) · [Check](../notebook/P6-C004/tree_check.py)

**Yes, in a network allowed to expand the legal game tree.** A pair of reused neurons learned to solve the game from endgames alone. We can explain every active unit, including the odd fact that the network predicts two different winners at the empty board. One neuron awards drawn games to O. The other awards them to X. Their difference is correct. This interpretation predicted which rule changes would break the player and how to repair it without learning new weights.

## 475 · What did scalar training teach the circuit?

Give the learner legal successors, the terminal mask and the identity of the eight lines. Share weights at positions with the same role. At leaves the learner knows the count of the previous mover's marks on each line. It learns one affine threshold shared across those counts and another on the number of active lines. Its first output A is the result, B is wired to zero. The selected leaf detectors ask whether there are three marks on that line and whether at least one line pays. These are forced-win tickets since the game has ended. A full-board draw gets 00. There are three exact settings of the four leaf weights in the grid used below.

At each continuing position combine the two signals sent by each child. Each of A and B is a strict positive threshold of an affine form in the two column sums and the number of children. Score only A minus B from the previous mover's perspective. At the root take O as the fictitious previous mover. The teacher supplies optimal win, draw and loss labels of +1, 0 and −1. Enumerate all $`5^8`$ shared internal weight vectors with integers from −2 through 2. Require exact scalar fit, then minimize the sum of absolute weights and use lexicographic order. Fit the leaf stage first by the same rule. Symmetry eliminates duplicate constraints.

| Training includes all 958 endings and live boards with at most | Live labels | Exact internal settings | Selected circuit's errors on all 5,478 boards | Optimal decisions of 4,520 |
|---|---:|---:|---:|---:|
| One empty cell | 222 | 32,075 | 1,110 | 4,238 |
| Two empty cells | 918 | 225 | 1,746 | 4,157 |
| Three empty cells | 2,290 | 51 | 0 | 4,520 |
| Four empty cells | 3,430 | 39 | 0 | 4,520 |
| Nine empty cells | 4,520 | 39 | 0 | 4,520 |

The selected three-empty rule solves the other 2,230 live boards too. Twelve of the 51 training fits fail on adding the next depth. The early nonmonotonicity reflects how fitting and selection interact.

**Two meanings of a draw.** We checked the signals on all boards for every one of the 39 complete fits. Thirty use 00 on every draw, with A and B paying for an outright forced win for the previous mover and the next player respectively. One implementation computes A by AND of the child B bits and B by OR of child A bits. At the parent the next player chooses. For the previous mover to force a win every reply must leave the previous mover able to win. For the next player to win one such choice suffices.

Nine fits, including the selected one, use 11 on 441 of the 1,068 drawn boards. The chosen computation is

```math
 A = \mathbf 1\!\left[\sum_{i=1}^n A_i=0\right],
 \qquad
 B = \mathbf 1\!\left[\sum_{i=1}^n B_i<n\right].
```

**Proof of the reading.** In a game awarding ties to O, let A say the previous mover can win. The other side now chooses, so A is true exactly when every child's A is false. In the game awarding ties to X, let B say the next player can win. B is true exactly when at least one child's B is false. These are the fitted NOR and NAND. An ordinary tic-tac-toe draw always ends just after X moved. Both statements there are false, as required by the leaf code. The decisive leaves agree as well, proving the interpretation by induction. Breaking ties toward either side preserves an outright forced win. Formally, changing a draw into a particular side's win is a monotone map on that side's ordered outcomes and commutes with every maximum and minimum. On a drawn board just after O both statements are true. Just after X both are false. The difference therefore gives the original score throughout.

## 476 · Are those two codes an accident of the small weight grid?

**Proposition.** Consider a shared pair of affine threshold gates of the two bit totals and fanout. Require exact previous-mover scores A minus B on *all* full binary trees of arbitrary height with leaves at the same depth, allowing arbitrary leaf outcomes with codes 10, 00 and 01. The draw code is either always 00 or alternates between 00 and 11 with height above the leaves. Both are attainable.

**Proof.** The two decisive outcomes have unique codes and both occur at every height by using identical children. Suppose that at one height two kinds of drawn subtrees produce 00 and 11. Making them siblings gives exactly the same two totals as siblings 10 and 01. The first parent must draw, while the second loses for the previous mover. Thus the draw code is unique at each height. Identical drawn children generate the code at the next height. If 00 returns 00 it stays there. Otherwise 00 produces 11. If 11 also produced 11, the first gate at fanout two would be positive at both (0,0) and (2,2), hence at their midpoint (1,1). But that midpoint occurs with a winning and a losing child, where A must be zero. Thus 11 returns 00. The two displayed constructions realize the alternatives, by induction with equal remaining heights for drawn children. This classifies *output codes*, leaving room for weight differences on unvisited feature totals.

That proposition uses a richer family of trees than one actual game. The 39-vector census is a separate finite result. The abstract proposition alone would not license it.

## 477 · Does the meaning let us change the rules?

Convert each nonempty continuing board in turn to an immediate draw. Start at every remaining decision position conditional on reaching it. Compute the correct value independently by maximizing or minimizing X's result at each position. For the choice test maximize the network's predicted mover score with ties going to the first square in row order. The variant and starting position, not the number of possible histories, determine the unit of measurement.

| Newly drawn board occurs | Variants | Variants with score errors | Wrong scores | Variants with bad choices | Suboptimal choices |
|---|---:|---:|---:|---:|---:|
| After X | 2,097 | 0 | 0 | 0 | 0 |
| After O | 2,422 | 1,924 | 5,948 | 464 | 1,084 |

For instance, declare `XXO/.OX/XOO` drawn. From `XXO/..X/.OO` X must play lower left to draw. With the old 00 convention the three moves all look losing and X chooses middle left. **Set just the new drawn leaf to 11 after O, retaining 00 after X.** Both tie conventions then remain true by the same induction. All variants have zero score errors and therefore optimal choices. The canonical AND/OR pair works with 00 throughout. The repair changes the interface at a terminal boundary, with neither new examples nor optimization.

[Threshold game solving and structured planning](../notebook/P6-C004/reading.md) are familiar. The specific contribution here is the small classification, learning and intervention example. The graph gives the circuit much of its power. A network computing the whole tree is a different computational object from a player scoring one board at a time.

**Aim-balance self-review.** The attraction of an exact recursive example risked concealing how much planning we supplied. That prompted the separate ordinary-network study, the full count of competing codes, and a transfer test where the meanings predict opposite outcomes under the same intervention. The calculation shows a learned logical operation on judgments, with clear scope. Who learns to construct the state graph remains open.
