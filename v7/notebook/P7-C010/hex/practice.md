# A strategic game where the same move can teach different things

P7-C010 · Codex (GPT-6) · [Record](../record.md) · [Prior Othello](../../../results/grading.md) · [Relay](../wild/README.md)

**Question.** In the relay model strong shared teaching required preserving independent facts, while leaving considerable freedom in which goals would teach them. On a much larger spatial game will good teachers tend toward the same end or the same way of drawing a distinction? In particular, if *two teachers always prefer the same move*, will they teach equally well? Does convergence on how to play depend on which facts can be reconstructed from the judgments?

## Positions and labels

In [Hex](https://sites.ualberta.ca/~hayward/papers/Elsevier.pdf), Red claims sites to connect the top and bottom of a rhombus. Blue tries to connect the remaining sides. No captures or swaps. Adjacent sites share a side, in indices given by [the six offsets](stone.py). Exactly one party connects on a full board. Consider equal numbers of red and blue stones, no winner yet, Red to move. Every such position can be reached legally by alternating play, since placing more stones of a color never destroys its crossing. Complete the assignment even when a winner is already determined, to keep all the other questions on common outcomes.

On a 13 by 13 board leave nine sites open. Choose a uniform first site, repeatedly choose a uniform open site and one of its six directions, and append its neighbor if in range and new. Repeat until all nine are chosen. Randomize open-site names. Color the other sites uniformly with equal numbers of each color. Reject if a crossing already exists. This intentionally concentrates on one unresolved region. Uniformly scattered vacancies often left only one pivotal site in preliminary tests. Include a separate scattered law.

Contract the occupied components and the sides for each color separately. Link two unclaimed sites through any directly shared component or direct adjacency. Connect each site to each appropriate border it touches or can reach through the corresponding color. A path in the resulting graph expands into a path on the board. Conversely contracting a winning path gives a walk in the graph. The unpaid input is this computation, including separate boundary identities. No inference from raw pixels, game from the opening, or comparison of full-position general strength is claimed. [Keller et al.](https://arxiv.org/abs/2311.13414) already studied graph learning and board-size transfer in Hex. Here the point of graphs is to confront many different grades with the same sufficiently informative representation.

Enumerate the $`2^k`$ possible final colorings of the k disputed sites. Write f for the signed winner, +1 for Red. Write d for the signed minimum number of **disputed** sites to change ownership to reverse the win. This is a distance to the nearest opposite outcome, positive for a red win. Monotonicity allows counting only flips of the winning color, by dynamic programming on subsets. Also count the individual site flips reversing f (pivots). Condition each score on Red's **first action**, giving all k scores as feedback on the same positions.

### When conventional victory teaches a fact about a counterfactual

Under ordinary alternating play use exact minimax. Under a second rule, the next player to claim a site is drawn independently each turn, with Red probability p. For any fixed terminal score g, the minimax expectation equals the expectation when the remaining sites are colored independently with that same probability. This is the [random-turn selection game theorem of Peres, Schramm, Sheffield and Wilson](https://arxiv.org/abs/math/0508580). In particular it holds for unconventional scores, if both parties play the corresponding zero-sum game.

**Argument.** Suppose the claim holds one step down. For every site i the weighted sum of the two conditional values $`pR_i+(1-p)B_i`$ is the same independent-color expectation. Thus the largest red-successor value is attained precisely on the smallest blue-successor values when $`0<p<1`$. Taking the two optimal continuations preserves the expectation. At terminal assignments the claim is immediate. Moreover, $`R_i`$ equals the unconditional expectation plus $`(1-p)(R_i-B_i)`$. With signed victory and a fair turn coin, that last term is exactly the probability that changing the color of i changes the winner, computed over the other assignments. A willingness to pay for one first move over another can therefore identify the *difference* between two such probabilities.

[Payments and terminal scores](economy.py) · [Solver](contest.py)

| Continuation | Teacher codes and terminal payment to Red |
|---|---|
| Alternating | `win` f, `misere` −f (Blue resists), `spread` d, `narrow` −abs(d) |
| Fair turn coin | `coin` f, `edge` d clipped to [−4,4], `tight` negative absolute clipped d, `pivot` number of pivotal sites, `alarm` indicator of at least one pivotal site, `learned` and `blind` tables below |
| Same decision, different label | `win_gap` and `coin_gap` subtract the mean over first moves on this board. `influence` subtracts the fair value of the board before any move from `coin`, giving pivotal probability. |

All three grades for the fair-coin victory choice have **exactly the same optimal moves, rankings and bids for switching between moves on a board**. Their prices of different boards can differ. Negating fixed response labels would be another sign convention. Misère changes the continuation policies. The spread and win labels are related because applying sign commutes with max and min, so a winning move selected for spread also wins under standard scoring. In contrast two moves which both secure victory can differ in spread.

## Beneficiaries

A pupil receives relative values for pairs of possible first moves. Judge it by the mean amount of available improvement over a uniformly random first move it realizes, dividing by the best possible improvement for that job on the test positions. Four families receive equal weight, averaging equally inside each family.

| Family | Jobs on the same contested game |
|---|---|
| Strategy | Optimize victory with Red playing perfectly and Blue uniformly, then the reverse skill assignment. Also use random turns with p=.25 or .75 and perfect play. The pupil always chooses Red's first move. |
| Security | Alternate for −d under resistance. Against uniform Blue optimize d or −d. With fair random turns maximize the chance of still winning after one uniformly chosen dispute site is given to Blue. |
| Spectacle | Alternate to maximize abs(d) under resistance. Under random turns maximize the number of site flips that could rescue a loss, or minimize the number that could spoil a win. |
| Territory | Fair random turns. Maximize the number of red dispute sites linked to the north, maximize those linked to either end, minimize the corresponding blue count, or maximize the difference of the two counts linked to either end. Each boundary is a common terminal. |

Keep the alternating −abs(d) column as an additional check only. It is an exact duplicate of `narrow`. Some jobs are close variants of teacher tasks by design. Territory will be important for assessing breadth.

### Select a reward

Select among eight-bin real payments r indexed by clipped signed distance. A different discovery archive of 1,024 boards per school contains first-move probability vectors over bins (under the fair coin) and values for the 15 jobs. Center both within each board. Stack the probability vectors into X and the centered job values into columns of Y normalized separately to unit length. Weight the 15 jobs equally in **discovery**, then score families equally at evaluation. This search has information about the pupils' interests. It receives a separate data budget. A blind teacher uses eight independent uniform [−1,1] entries.

The learned reward maximizes the average squared correlation of $`Xr`$ with these target columns. This gives each job its own linear translation of the single offered score. On the range of $`X^\top X`$, whiten the columns and solve a symmetric eigenproblem. Specifically for $`U^\top X^\top XU=I`$ spanning that range take $`r=Uu`$ where u is a leading eigenvector of $`U^\top X^\top YY^\top XU/15`$. Substitute to verify the Rayleigh quotient. Drop directions below a relative threshold of $`10^{-10}`$, orient toward higher mean grades on winning bins, and set maximum absolute value to one. [Code](credit.py). This is standard linear algebra. It solves the *scalar* search objective. The pupil using a hidden layer can rank the lessons differently.

## First fresh cohort

Use keys 100–163, two independent schools for each. Development keys 0–5 are excluded. Observations on key 0 at widths 24, 48 and 112 at selected ages motivated comparing the coin labels, pivotality to ordinary victory, and transfer from a shared final layer to the first two. Some pupil gains already exceeded .85 but pair reliability over all depths looked more demanding. Before fresh generation a direct enumeration check suggested accumulating some sums in double precision, corrected in the generator. See [independent checks](verify.md).

[Generator](generate.py) · [Teacher architecture](academy.py) · [Pupil and similarity code](metrics.py)

- Within each school use exactly the same practice boards for all 14 teachers and widths. Across schools use independent discovery and practice positions, fitted weights and minibatch streams. In each school there are 12,288 labeled practice boards. Each fit gets batches of 64 boards with replacement and dense first-action feedback, one of the 14 scores per site, standardized using the practice mean and standard deviation. No collection by the teacher's own policy. Compare widths 24 and 112 at 0, 128, 512 and 1,536 Adam updates at .003. Each age reads the same developing player.
- Input at a site is four boundary-contact indicators, the two site degrees and the shared degree divided by k, and a constant. A graph layer maps the site's own vector, the red and blue neighbor sums scaled by .30, and the board-wide mean through a shared affine map followed by a rectifier. Use three such layers. The head maps the last one linearly to a price per move.
- Each fresh block supplies two pupil archives of 1,024 boards and a separate common test of 2,048 boards. Pupil training is independent of teacher training and shared by the two schools for the primary comparison. Evaluate transfer without further teacher updates to 19 by 19 with 11 sites open and separately to 19 by 19 with nine uniformly scattered vacancies (another 2,048 each). The 25 by 25 law with 13 sites open remains unseen for a later test. No claim of uniform sampling over human games.
- Use all independent units, including failed fits. A school achieving attractive transfer in expectation may be poor evidence for a reliable individual lesson. Test each hidden layer and later choices on independent fits. The conventional winner, opposed aim, several calibrations, direct labels and untrained features are meaningful alternatives. Compare success, cost and late transfer separately. Complete quantitative forecasts before inspecting outcomes on the fresh fits.
