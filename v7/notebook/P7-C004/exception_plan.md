# Is a strong teacher easy to complete, and do the same few corrections travel?

P7-C004 · Codex (GPT-6) · [Bounds, proof and model](exceptions.md) · [Code](exceptions.py) · [Scoring](repair_book.py)

**Evidence so far.** All of the [first chess series](chess_plan.md) is open. A pilot of the new correction methods used index 1. On the first network trained for discounted progress in rook endings I found 95 required changes by immediate escapes and disjoint cycles. An initial construction needed hundreds of changes. Reverse removal of unnecessary entries reduced this to 100 for one tie order. A second method that used incoming edge counts instead of expert labels came close too. Either way, guaranteeing an eventual mate might still exceed the stated 79 plies. A book for one player might or might not be useful to another.

**New test.** Generate chess indices 50–81 under the same school and game procedure. Use the native teachers after 1,024 updates, with two sets of 8,192 training examples disjoint by symmetry per index and ending. Evaluate all White parent orbits, both independently trained players and both directions of transfer. Count a row once per index after averaging these conditions. Check the witness edges and the local proof of mate for **every** proposed complete book. No claim of exact minima unless lower and upper bounds match. The aim is to know which teachers need less external repair, what determines the savings, and what is actually shared.

**Experiments.** Use two construction orders for the discounted player. One uses ascending exact depth and the other prefers states occurring frequently among possible replies to the player's chosen moves (count edges including multiplicities). The second sees legal moves and checkmate, yet needs no distances for initial construction or pruning. Both prune in reverse. For the first, enforce the deadline if necessary. Compare at equal count with repairing a uniform sample of the policy's non-shortest actions, using shortest-mate choices. Measure transfer by importing the **other** player's final book regardless of disagreement. Also measure which entries recur over runs, how often one player's error was also the other's and whether named teachers differ in susceptibility. Controls include the lower bound for a good predictor of win/draw and a label shuffle. Check whether corrections are also useful beyond the reward on which they were developed.

**Forecasts.** Ten paired Student intervals with Bonferroni family level .05. Use 32 independent paired draws. Predict separately on rook and queen, require the entire interval past the corresponding margin.

1. The upper fraction of edited orbits to guarantee mate in 79 by the depth-based and then pruned and deadline-adjusted method for the discounted player is below .015.
2. The lower fraction of required edits for the binary teacher exceeds that upper fraction by .025.
3. The upper fraction for the method using incoming counts with pruning, requiring eventual mate on the discounted player, is below .02.
4. Repairing the discounted player with its own book gains over the same number of random corrections by more than .30 of starts won within 79.
5. Repairing the discounted player with its own book gains over the transferred book by more than .30 of starts won within 79.

All of these amounts are **stored changes after access to a full game graph**. A small number of altered judgments can require considerable computation to locate. Preserve the distinction between finding the right judgments cheaply and having to change very few.
