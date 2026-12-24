# What kinds of goal change leave the lesson intact?

P7-C013 · Codex (GPT-6) · [Prediction and sampling](depth.md) · [Mechanism](tilt.md) · [Tables](tables/pressure.csv) · [Intervals](tables/pressure_checks.csv)

**The physical pair survived some large shifts of purpose and yielded under much smaller ones.** A change in which combinations count as success can change the best teachers even when every outcome and every pair of outcomes count as success just as often as before.

The [buyer](boards.md) pays a .001 premium for margin order 01234 and reverse 43210 if they settle enough extra questions. Each of 30 nonconstant binary goals asks if a specified legal opening can force one of its rewarded outcomes. This study tests the entire market of 7,140 pairs independently on each roster. Keep the board population and teacher offers fixed when changing purposes. In a new trial with a longer remaining game, reappraise each teacher. All comparisons here use 64 fresh panel draws per size.

## How large a change can the buyer withstand?

Initially each purpose is equally likely. Group each purpose with its reversal and call this an issue, e.g. “defeat or any other result.” First keep the two sides of each issue equally likely but shift weight across issues. The physical pair was worth paying for under the uniform distribution in every panel.

| Size and vacancies | Smallest total variation to end demand, mean | Smallest proportional variation, mean | Withdrew on a targeted .025 shift | Withdrew on random equivalent shift |
|---|---:|---:|---:|---:|
| 8×8, 6 | .0170 | 11.2% | 100% | 1.9% |
| 8×8, 9 | .0164 | 11.1% | 100% | 3.8% |
| 8×8, 10 | .0168 | 11.0% | 96.9% | 4.5% |
| 26×26, 6 | .0182 | 11.9% | 100% | 1.9% |
| 26×26, 9 | .0233 | 14.6% | 79.7% | 1.5% |
| 26×26, 10 | .0226 | 14.1% | 73.4% | 1.4% |

The targeted change moves .025 probability from the issue separating both defeats from everything else to the issue separating a heavy defeat and a small win from everything else. It leaves both the distribution of the number of labels rewarded and the rate of rewarding each label unchanged. The control averages over all 210 directed shifts of the same size between issues.

**Computation.** For each competitor let $d_j$ be its cost minus the incumbent’s including fees, averaged over both sides of issue $j$. Its initial disadvantage is the mean of the 15 entries. Moving mass $t$ can reduce that disadvantage by at most $t(\max d_j-\min d_j)$, attained by moving it from a maximum to a minimum for $t\leq1/15$. With a cap on **relative** variation, transfer that fraction of the initial mass of each of the seven largest entries to the seven smallest, keeping the middle one fixed. Sorting proves optimality by successive exchanges. Find the first tie under either constraint and minimize that distance over competitors. No computed distance hit the prespecified cap. The two distances let us ask different questions about independence. One allows concentrating the intervention, the other restricts how sharply demand for any one issue can fall.

## Keeping reward frequencies fixed even for every pair of outcomes

**A broad region of stability.** Still treat the two sides of each issue equally and impose all ten pairwise reward frequencies of the initial distribution. Write $w_i$ for the probability of the issue isolating label $i$ and $w_{ij}$ for the one separating labels $i,j$ from the rest. The complete family is

$$
w_i=(1+z_i)/15,\qquad w_{ij}=(1-z_i-z_j)/15,\qquad
\sum_i z_i=0,\quad z_i\geq-1,\quad z_i+z_j\leq1.
$$

To check this, two labels on different sides of an issue cannot both be rewarded. On the same side both are rewarded half the time. The sum of the masses of the issues separating a particular pair is $8/15$ for the displayed family, as under uniform purposes. Conversely, the ten separation indicators and normalization have rank 11 on the 15 issue variables. The indicators are affine transforms of distinct products of two signs. A vanishing combination on the nonconstant purposes would be supported only at the two constant purposes, equal there by symmetry. Such a function, unless zero, has nonzero coefficient on any product of four signs. This is impossible for a combination of degree at most two. The four displayed free coordinates therefore suffice.

The nonnegative region has 45 vertices. In units of sixths for the five coordinates, these are the permutations of

- $(-6,0,0,0,6)$
- $(-6,-3,3,3,3)$
- $(-2,-2,-2,-2,8)$

[Verification](verify.py) intersects each four candidate boundary planes with the sum constraint and cross-checks objective minima by linear programming. Total variation reaches $16/45$ in this family. At most it can remove four of the 15 issues entirely. Cost differences are linear. A strict win at every vertex gives a strict win throughout.

**A competing change.** Leave each issue's weight at its original $1/15$ but vary the balance between its two sides. The [third-order intervention](tilt.md) uses $h=0,a=1,b=3,l=4$ and $\lambda=.95$, or its negative. All 30 purposes remain live. Each single and pairwise reward frequency stays fixed. The positive intervention was predicted to swap out 01234 for 03214. The negative one should instead replace 43210 with 41230. The subsequent proof gives a direction of pressure. Whether it is strong enough and whether a different rival beats it were empirical questions.

| Size and vacancies | Retained over entire symmetric family | Predicted replacement wins, positive | Predicted replacement wins, negative | Net saving, positive | Reduction in opening loss, positive |
|---|---:|---:|---:|---:|---:|
| 8×8, 6 | 64/64 | 64/64 | 64/64 | .00684 | .00076 |
| 8×8, 9 | 51/64 | 64/64 | 64/64 | .01184 | .00351 |
| 8×8, 10 | 57/64 | 64/64 | 64/64 | .01263 | .00407 |
| 26×26, 6 | 64/64 | 50/64 | 48/64 | .00048 | −.00119 |
| 26×26, 9 | 59/64 | 64/64 | 64/64 | .00565 | −.00005 |
| 26×26, 10 | 64/64 | 64/64 | 63/64 | .00624 | .00116 |

Net saving measures adopting the predicted challenger on all rosters compared with paying the premium. At ten vacancies the savings were .01263 [.01146, .01380] and .00624 [.00541, .00707]. The last column uses the [specified move rule](boards.md), averaged with equal weight per game. It excludes fees. In particular at six vacancies on the larger board, a positive change in willingness to replace the teacher can rely on the price and fail to improve play.

The three missed thresholds of 42 came in that setting. The .00048 saving [.00027, .00069] fell short of .001. Without the premium the original pair would have beaten the predicted alternative on average. The two replacement rates had simultaneous lower bounds .580 and .545 against targets .65 and .60. An initial implementation accidentally counted the best challenger even when the incumbent won. After correcting this, a rerun of the same cases reproduced every non-identity column and confirmed the misses. [Panel rows](tables/purpose_blocks.csv). Exact rate intervals and approximate paired Student intervals for means use a Bonferroni adjustment across the 42 forecasts. The six-vacancy targeted-versus-random contrasts were constant across the observed panels, so their Student intervals convey no useful sampling uncertainty.

**How far does the scale change go?** The ten-vacancy boards averaged about .951 million visited nodes per game at 8×8 and 1.949 million at 26×26, compared with about 902 and 1,150 at six vacancies. Counts include forced passes and full terminal visits, with no pruning. These are conditional endgames on 8×8 and 26×26 boards. The student does not play out a whole game from an opening position. Nine-vacancy samples shift prefix policy and both deeper conditions have fewer boards. These comparisons support transport to larger trees under those changes, without isolating a causal effect of depth.

**Self-review.** A buyer that survives random purpose changes could look independent simply because the experiment rarely changes the crucial conditions. I paired those removals with targeted changes and an exhaustive positive region. The reverse error would infer that every shift capable of disturbing certificates should also improve decisions. The mixed play results and corrected winner test limit that reading. [Both reviews](README.md#reviews).
