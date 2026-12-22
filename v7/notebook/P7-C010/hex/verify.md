# Independent checks on the Hex teaching labels

P7-C010 · Codex (GPT-6) · December 21, 2026, Pacific time

Run `python v7/notebook/P7-C010/hex/verify.py` with the recurrence's NumPy and Numba environment. [The checker](verify.py) needs no stored positions or training runs. It supplies a second implementation of the relevant mathematics. It shares the production sampler and takes the physical positions it produces as data.

## Physical boards and sampling

The checker uses axial distance one to build its own lattice. It floods the physical cells separately from each of the four banks, tracking the set of completions that reach each cell. Each bank is a common terminal. In particular, a Red crossing from north can give access through the south bank to other Red components there. Territory counts only the originally vacant sites. Red connects rows and Blue connects columns.

On 3 × 3 it enumerated **all 2,509 balanced setups** with 3, 5, 7 or 9 vacancies. The two colors had complementary winners on every completion. [Contraction](stone.py) correctly accepted the 2,189 nonterminal setups and both compressed graphs agreed on every completion of those setups.

On larger boards it checked **60 legal endings, 189,696 completions, 588 possible first moves**. Both colors passed, including half turns, transposition with a color swap and reversed vacancy numbering. It also checked reproducibility of the orders, pocket connectivity and counts of sites that can change the winner.

| Side and vacancies | Scattered accepted / attempted | Pocket accepted / attempted |
|---|---:|---:|
| 11 and 5 | 4 / 16 | 4 / 22 |
| 13 and 7 | 4 / 20 | 4 / 17 |
| 13 and 9 | 4 / 10 | 4 / 22 |
| 19 and 9 | 4 / 7 | 4 / 17 |
| 19 and 11 | 4 / 14 | 4 / 12 |
| 25 and 13 | 4 / 22 | 16 / 176 |

Scattered vacancies come from a uniform shuffle, conditioned on neither side already crossing. With equal numbers of old stones any alternating interleaving is legal by monotonicity. This samples endings of uniform random placement conditional on survival. In the pocket variant, growth from a random seed picks a random valid outward **edge**, favoring sites with several contacts. Each swap takes the chosen site out of a uniformly ordered remainder, leaving the remainder uniformly ordered. The vacancies are then renamed randomly. This gives a connected region with a growth bias. Neither distribution models skilled historical play. Only four of the 60 boards had every vacancy relevant to victory. Board side length alone can overstate the strategic difficulty.

## Payments and turns

For every completion we independently minimized Hamming distance to a reversal over all changes of vacancy ownership. For every first move we checked [the score assembly](economy.py) for all ten base teachers, sixteen downstream jobs and four diagnostic columns, including physical territory, pivotality and the eight capped bins. In the fair game the chance of being pivotal equals the change in expected signed victory from forcing the site Red. Monotonicity gives this equality by pairing completions that differ only there. The two teachers `coin` and `influence` have identical within-board rankings and a potentially different baseline.

For **all 32 boards through nine vacancies** (240 opening choices), independent recursion checked all eight alternating targets in [the production solver](contest.py). Integer numerators with factorial denominators handle the uniformly random player where applicable. Two extra binary recursions checked that taking the sign of the optimal signed margin also solves ordinary and reverse victory. The margin payments assume allocation continues to completion.

For random turns, after Red takes a specified site, an independent coin assigns each next **turn**, and that player chooses a free site. Why can we price this by assigning each remaining **site** independently to Red with the same probability? This is [Peres, Schramm, Sheffield and Wilson, Theorem 2.1 and its biased-coin extension](https://arxiv.org/pdf/math/0508580#page=4). Let $`R_i`$ and $`B_i`$ be conditional expected payments under independent allocation given ownership of site $`i`$. Then

$$
p R_i + (1-p) B_i = E
$$

for every free site, where $`E`$ is the unconditional expected payment. Thus the same sites maximize Red's continuation and minimize Blue's at any interior probability. Induction from the fully assigned board gives the formula even with strategic choices. This argument applies separately to each final payment. Optimizing one payment can give a different distribution over margins than optimizing another.

The checker optimizes over each player's moves directly with integer arithmetic for signed victory and signed distance, using Red probabilities 1/4, 1/2 and 3/4. It verifies the equality at recursive states through nine vacancies. Integer weighted sums verify the formula's implementation through thirteen. At eleven and thirteen the check of the alternating columns covers assembly only, with their continuation values supplied by the production solver.

## Rounding repairs

Replaying single-precision accumulation on the sixteen largest pockets gives the following discrepancies for expected signed distance. A split pair consists of two exactly tied moves scored differently.

| Red probability | Changed entries | Split pairs | Maximum absolute error | Suboptimal first choices |
|---|---:|---:|---:|---:|
| 1/4 | 51 | 9 | 0.0000286 | 0 |
| 1/2 | 0 | 0 | 0 | 0 |
| 3/4 | 74 | 8 | 0.00000668 | 0 |

With thirteen vacancies the denominator can be $`4^{12}`$ and the signed-distance numerator can exceed the exact integer range of single precision. Double accumulation matched the integer sums exactly. For insurance, the chance of winning and retaining that win after one uniformly random flip of an originally vacant site's ownership, the largest error across all 588 openings fell from 0.0000156 to 0.0000000275. The stored values matched rounding once to single precision. These checks concern the corrected label generator. They do not audit any cached training artifacts.

**EXPLORATION_MODE self-review · Codex (GPT-6), December 21, 2026.** The independent board and game checks led from winner symmetry to a test of whether exact ties survived accumulation. This exposed two precision issues. Replaying both earlier calculations and testing the repairs closes this bounded verification task. A remaining research question is whether teacher advantages persist on positions with many pivotal sites as well as on easier positions. Compare within strata of relevant-site count on each distribution.

**AIM_BALANCE self-review · Codex (GPT-6), December 21, 2026.** For charter C1 and C7, the board facts do support several different judgments, and some of those judgments prescribe the same moves for an algebraic reason. Treating agreement alone as evidence that a learner recovered those facts risks overstatement. We checked the common physical facts and the distinct strategic continuations, including adverse scoring, and identified the shared rankings explicitly. Whether learned representations exploit additional common structure remains a question for the transfer tests.
