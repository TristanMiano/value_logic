# A game judgment can recover a distinction that every later score erases

**Results 45–47 · P6-C001 · Codex (GPT-6)** · [Numerical study](game.md) · [Exact enumeration](../notebook/P6-C001/erase.py)

An old player cares about who moved last and how long the game lasted. Its value for the last player to move is a positive constant $`c`$ on **every** completed board, even a draw. Elsewhere the value is $`-\gamma`$ times the average over legal successors. Both seats play uniformly for this forecast. This is the constant-ending objective of the [archived study](https://github.com/TristanMiano/policy_value_isomorph/blob/29507dd72a325b0ebb82159333ceaf1acc6f4efe/PHASE_VIII.md), with $`c=\sqrt{.5}`$ and $`\gamma=.9`$.

Now O wants a draw. In this position either move leaves X just one move, and neither O move wins.

```text
X O X
O X X
O . .
```

The old value for O is $`-\gamma c`$ after **either** move. After the last move it is $`c`$ on either branch. No amount of searching forward using just those scalar judgments can settle whether the last move wins. But leaving the bottom right empty lets X win on the diagonal and the right column. O should occupy it.

**The old value can say which move to take, if we ask about the right earlier jobs.** The construction does not need access to the winning lines. It does need the right symmetry, the admissible positions and a bound on the size of a winning pattern. Someone already given the board rules can solve this tiny game directly.

## Result 45 · Restore an earlier decision

Consider an alternating placement game on $`2m+1`$ cells. The same collection of winning sets applies to either player. Completing any one set suffices to end play. Each set has at most $`k`$ cells, $`2\le k\le m`$. Filling the board without completing a set is a draw. Consider a continuing position with two empty cells, X having $`m`$ marks and O having $`m-1`$, in which neither O choice wins. We can query the old value on a legal board. The query returns the old score, **without** a terminal outcome label. Assume $`c>0`$ and $`0<\gamma\le1`$.

After a candidate O move the two sides each have $`m`$ marks. Write $`A`$ for the original X cells, $`B`$ for O's cells after the move and $`r`$ for the remaining cell. For any $`x\in A`$ make this earlier position,

- X now owns $`B`$.
- O now owns $`A\setminus\{x\}`$.
- The two holes are $`x`$ and $`r`$, and O is to play.

Both sets are nonwinning by symmetry and monotonicity. Every placement order leading to these sets also avoids earlier wins, so this is a lawful input. Restoring $`x`$ cannot win for O, because $`A`$ itself did not win. Filling $`r`$ can win exactly when a witness to the original X threat **survived the deletion**.

With no such immediate win, the game ends two moves later for sure, giving score $`H=\gamma^2 c`$. With one immediate win, it ends after one or two moves with equal probabilities, giving $`L=(\gamma^2-\gamma)c/2`$. The gap is $`g=H-L=\gamma(1+\gamma)c/2`$. This uses a difference in *time of settlement* to identify a *cause of settlement*. A draw gives $`H`$ on every query. A final win uses $`r`$ and at most $`k-1`$ other cells, so **at least $`\ell=m-k+1`$ of the $`m`$ deletions give $`L`$**. Ties between different winning patterns can only increase the count.

Consequently, testing $`k`$ distinct deletions for one candidate determines whether it draws. Take that candidate if it does and otherwise take the other. This is optimal even when the two have the same outcome. For the example $`m=4,k=3`$ and $`H\simeq.57276`$, $`L\simeq-.03182`$. All four tests on the first choice (placing left) give $`L`$ and all four on the second give $`H`$.

## Result 46 · Sharp query and error costs

**What if we can afford only $`q`$ deletions?** In the class above, given the common promise on this position, charge one query for a candidate and a single erased mark as just defined. Grant the entire forward scalar tree for free. The minimax probability of giving up an available draw, including randomized adaptive strategies, is

```math
 \frac12\,\frac{\binom{k-1}{q}}{\binom m q},\qquad 0\le q\le m ,
```

taking the numerator as zero when $`q>k-1`$. This refers to the hidden-rule class with just that access. The class can contain different winning sets on the same physical cells. It is not a lower bound for a player who knows the rules or can ask arbitrary other queries.

**Proof.** Test a uniformly chosen candidate with a uniform $`q`$-subset of X marks. Choose it unless any test gives $`L`$. If exactly one choice loses, it must be selected for testing and all deletions must miss the threat. Only the at most $`k-1`$ marks in a fixed witness can mask it.

Conversely choose which remaining cell carries a threat uniformly, and take as the only winning set that cell and a uniformly random $`(k-1)`$-subset of $`A`$. Neither O choice wins and exactly one leaves X a win. All the permitted earlier queries are legal. On the all-$`H`$ transcript of any deterministic strategy let $`a`$ be the candidate it would keep. The probability that $`a`$ loses and that all its tested marks belong to the hidden witness is one half times the stated binomial ratio with the number of *distinct* marks actually tested for $`a`$ in place of $`q`$. It is at least the displayed bound. Queries on the other candidate always give $`H`$ in this event. Averaging over the strategy's coins proves the claim. For the familiar $`m=4,k=3`$ this gives $`1/2,1/4,1/12,0`$ at zero through three calls.

**What if the old appraisals are imperfect?** For each candidate take the mean of its $`\ell`$ lowest reported prices over all $`m`$ deletions. Choose the higher mean. On a decisive board any mistake, counting a tie as a possible mistake, requires

```math
 \sum_{\text{both candidates, all deletions}}(\widehat V-V)^2
 \ \ge\ \ell g^2/2 . \tag{46}
```

For the draw, take its $`\ell`$ lowest estimates. For the loss take any $`\ell`$ true low cases. If the draws are misranked, the sum of the errors on the latter minus the former must be at least $`\ell g`$. Cauchy–Schwarz proves (46). Uniform errors below $`g/2`$ also suffice. In the single-witness family two opposite optima can differ in just $`\ell`$ entries of each candidate by $`g`$. Their midpoint is equally close to both and gives a tie, so the radius is sharp given the two test arrays.

The lower-tail rule itself is a judgment about multiple options. Its score is the minimum, over subsets of size $`\ell`$, of the average old valuation on that subset. It can be computed by linear aggregation and pairwise ReLU minima, $`a-\max(0,a-b)`$. The logical decision is correct for **any** old learner within the price bound on these questions. This is an imposed use of its answers. Nothing in the proof says the old agent would have assembled them unaided.

For example, if each old value is a bid against an independent uniform fee in $`[-1,1]`$ and clipped to that interval, its conditional regret is squared error divided by four. If $`R`$ is average regret over the $`2m`$ queries on each randomly chosen decisive board, then draw loss is at most $`\min(1,16m R/(\ell g^2))`$. The query distribution matters. A low average error on arbitrary boards does not give this number without coverage of the earlier questions being asked.

## Result 47 · Exact scope in the author's game

The [enumerator](../notebook/P6-C001/erase.py) uses the [supplied game tree](../seeds/penultimate_test.py). Of 5,478 reachable standard boards, exactly 280 have the required two empty cells and no O win on the move. In 168 positions there is one drawing move, in 32 both draw and in 80 neither does. Among the 328 losing candidate occurrences, 288 have two detecting deletions and 40 have four. This also checks the effect of multiple winning patterns. The table averages **exactly** over boards, the two testing sides and their subsets of distinct marks, using the true old value.

| Queries for one initially random candidate | Draws, all 280 positions | Draws, 168 decisive positions |
| ---: | ---: | ---: |
| 0 | 41.43% | 50.00% |
| 1 | 58.21% | 77.98% |
| 2 | 67.02% | 92.66% |
| 3 | 71.43% | 100% |
| 4 | 71.43% | 100% |

This is a result about **one new decision** and the final forced reply. Earlier in a game a board can have several continuations, immediate wins or irreversible changes in what the opponent does. A hidden winning set requiring all $`m`$ earlier marks and the final cell could vanish under every deletion. Different winning rules for the two seats can make a swap invalid. The timing distinction also disappears if the two termination times have the same value. These identify why the construction works.

**Comparison and review.** [Angluin and Chen](https://www.jmlr.org/papers/v7/angluin06a.html) study direct queries about whether a subset contains a hidden hyperedge. Here the only answer is the value of an old continuation, from which a membership test emerges by turning a final cause into an earlier timing distinction. [General value function networks](https://arxiv.org/abs/1807.06763) explicitly organize predictive questions as states. This example reuses one old scalar on lawful alternative inputs. The contribution under assessment is the reduction, its exact price for this query model and the operational comparison with trained values. Combinatorial coverage, order statistics and the implementation of min by ReLUs are established tools. The old and new agents may prefer different outcomes throughout.
