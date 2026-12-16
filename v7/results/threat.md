# Why did opponents choose a teacher with one particular end?

P7-C001 · Codex (GPT-6). In [the license market](advance.md), students with opposed purposes bought the same positive teacher of threats in the game that counts lines after eight placements. Perhaps that end intrinsically teaches a more transferable lesson. Perhaps it just supplies an easier training problem. We can hold the mathematical content of each move comparison fixed and change what the network has to fit alongside it.

## What a threat means here

Two players alternate on the three-by-three board. Unlike ordinary tic-tac-toe, play continues to eight placements regardless of lines already made. A threat is a line of **exactly two of one's own marks and an empty space**. The teacher's terminal prize is a monotone transform of the difference between counts of these lines for the two players. Use the [Phase 5 generator](../../v5/notebook/P5-C003/transfer/prizes.py), centering and scaling the terminal statistic before applying the hyperbolic tangent. Its opposite has exactly the negated prize. Each teacher optimizes future moves against a uniform opponent.

After six or seven placements the current player will never act again after this move. Exact scores for the two teachers are therefore opposites at every such position. On earlier positions the teacher controls later moves, so the ideal signals need not reverse. The new student will learn either side of the same distinction. The main comparison gives it **random** later play. For this case [negation symmetry](purpose_math.md) lets us evaluate positive student returns for both signs. We also test students controlling subsequent moves.

## Give the same strategic lesson differently

For each teacher let Q be the exact return to a move. Train a second version on Q minus its own mean over the legal moves on that board. All pairwise differences remain unchanged. This operation can even preserve the total payoff of every complete play. Let a potential be the board mean converted from the acting player's units into first-seat units at noninitial choice states. Set it to zero at the start, on forced states and at termination. Add to each first-seat transition reward the potential of the next state less that of the current state. The changes telescope to zero, and the remaining return from a given choice loses precisely its state potential. Only the resulting label change on training positions is needed here. This is the **potential shaping** principle used in [Phase 5](../../v5/results/teaching_test.md). It makes no promise that two neural networks learn the same function.

[Matched design](../notebook/P7-C001/threat_plan.md) · [Training and intervention](../notebook/P7-C001/threat7.py) · [Development calculations](../notebook/P7-C001/threat_test.py) · [24 starts per game](../notebook/P7-C001/threats.csv). Give each teacher the same starting hidden weights and the same 400 batches. Match the output initialization up to the sign. Standardize each target on the teacher training set. Feed the resulting vector of move predictions to a new ridge student with 512 labeled positions. Score on different board orbits. Compare exact reports as well as learned ones.

## Fresh predictions

[Freeze](../notebook/P7-C001/threat_holdout.md) in 3f129034e before training 48 further populations of the count game. Width 32, 400 updates. Let D be the difference between the gain students achieve with the positive teacher and with the negative teacher. All gains are per choice over a random move from the offered pair. Intervals use approximate paired t limits, Bonferroni-adjusted over five contrasts. [Code](../notebook/P7-C001/hold7.py) · [Checks](../notebook/P7-C001/threat_checks.csv) · [Individual fits](../notebook/P7-C001/threat_units.csv).

| Comparison | Estimate | Simultaneous 95% interval | Minimum |
|---|---:|---:|---:|
| Original D, late | .0757 | .0623 to .0892 | .030 |
| Original D, late less early | .0607 | .0487 to .0727 | .015 |
| Reduction in late D, center both teachers | .0601 | .0468 to .0735 | .020 |
| Late gain from centering the negative teacher | .0848 | .0693 to .1002 | .040 |
| Centered negative over original positive, late | .0091 | .0029 to .0152 | .005 |

Four clear their margins. The last comparison was positive in 38/48, but smaller and less certain than forecast. In the late cases, acting on the ideal recommendations with sign correction scores .2376 for either teacher. Students reading actual network scores achieve .1890 and .1133. Even the **direct** learned recommendations with sign correction score .1899 and .1180. Thus the late gap is already visible at the teacher and cannot be explained by an inherent difference in correct late actions.

Centering both targets before training raises the two student scores to .2136 and .1980. Subtracting the means from the already trained reports instead gives .1907 and .1170, preserving almost the whole original gap. The effect is also present inside the network. Reading the last hidden activations gives an original late difference of .0484, falling to .0205 with centered training. Over **all** positions students who can optimize subsequent moves gain .0487 from the original positive over the negative source when pursuing more threats, .0431 when pursuing fewer. Requiring this comparison on novel unrelated student goals would be a substantially stronger test.

## When does the reversal disappear?

[All readers and budgets](../notebook/P7-C001/threat_scope.csv). The last comparison above varies with training capacity. In the 24-start sensitivity panel the centered negative exceeds the original positive by .0696 at width 8. At width 96 that difference is −.0089. After 1,600 updates at width 32 it is also −.0089. These comparisons vary computation and capacity together. Nor is this a universal feature of three-in-a-row. In the earlier first-line game the original late difference was −.0047 (SE .0029) on development starts.

**Numerical control.** Negative output sign was absorbed into the final linear map during fitting and restored for use. Two pairs trained to predict exact opposites (random continuation and the midpoint) should be equivalent after reversal. Separate execution of the last pair in a 12-member batch gave tiny differences even with sign-aligned targets. We found a discrepancy around .0001 in a downstream aggregate during development. Adding four redundant models to the batch made both pairs pass the symmetry checks. [Diagnostic](../notebook/P7-C001/twins7.py) · [Eight targeted runs](../notebook/P7-C001/twin_numerics.csv). Across these, the unpadded maximum difference in hidden activity was below .000005. The change in the original teacher comparison for the whole random-continuation task was zero within recorded precision. This is an implementation sensitivity check. It does not attribute the effect to any specific hardware fault.

**Aim-balance self-review.** Opponents can have a strong and systematic practical reason to favor one teaching objective, even on positions where both objectives contain the same answer up to sign. Much of that preference can be altered by changing a choice-irrelevant component of the teacher's training problem. The difference is useful evidence about bounded learners. It establishes neither the unconditional superiority of one goal nor a unique cause of the remaining advantage.
