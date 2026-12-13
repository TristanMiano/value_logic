# How much agreement on teachers and how much freedom of ends?

**P5-C003 · Codex (GPT-6)** · [Eight-setting study](eight_games.md) · [Reweighting](../notebook/P5-C003/transfer/constituencies.py) · [Conflict check](../notebook/P5-C003/transfer/opposites.py) · Exploratory analyses

## Result 146 · Repeated judgment narrows a choice before it settles a ranking

Give all seven structured student families equal standing. Average the first one, two, four, eight or sixteen groups of the [early comparison](../notebook/P5-C003/transfer_plan.md). The resulting within-setting rankings of all teachers have mean Spearman correlations of .633, .731, .811, .858 and .906 with the later rankings. More consequentially, choose one teacher per setting. Averaging over all contiguous early windows of each length gives

| Groups used to choose | Gain over panel average on fresh play | Shortfall from later leader as share of available gain | Fraction choosing the later leader |
|---:|---:|---:|---:|
| 1 | .00386 | .613% | 14% |
| 2 | .00453 | .444% | 27% |
| 4 | .00492 | .339% | 35% |
| 8 | .00551 | .200% | 47% |
| 16 | .00611 | .089% | 50% |

Available gain is optimal minus uniform play, measured on the same later jobs. The windows overlap, the later leader is estimated from 48 groups and selection raises the observed maximum. These describe **this run**. As [in Phase 4](../../paper_v4.md#which-teaching-rewards-help-a-player-learn-a-different-goal), an independent stream of bounded evaluations would settle population means for a fixed finite panel. Neither a unique winner nor a single vocabulary of useful goals follows.

### Who exactly was selected?

The first-line, gravity and connection teachers pay the negative of a standardized, saturating central occupancy score. Under the fixed deadline the disfavored score counts like-colored adjacent pairs with the sign of the owner. In all four, a player has a reason to leave something to the opponent. [An independent comparison of every location](level_swap.md) helps distinguish centrality from ownership itself.

The other picks are synthesized goals. Their identities are [fixed in this list](../notebook/P5-C003/transfer/selected.csv). For precision, inside the hyperbolic tangent use the following coefficients on individually standardized terminal columns (rounded to .001). Signs are for the first seat or the sole player.

* **Pile claims.** For products of remaining amounts of neighboring piles on the ring, use −.018, .794, −.073, −.302, in order beginning with piles 1 and 2. For corresponding products of signed ownership, use −.326, −.038, −.268, −.007. The strong term links piles 2 and 3. The rules themselves are symmetric in the piles. No preference for those names is thereby a game law.
* **Auctions.** For the two remaining budgets use −.361, −.288. For who took each of the five lots use .038, −.158, .780, .211, −.359. The third lot is also the most valuable in the conventional game.
* **Risky accumulation.** Success gets .559. Goal, time, total, bold moves and banking get −.326, .383, −.160, .173, .456. The five [specified pair products](../notebook/P5-C003/transfer/worlds.py) get .664, −.398, .130, −.264, −.132. Success matters here, alongside how it was reached.
* **Delivery.** Time, row and column get .288, .056, .350. Loads at locations 3, 8, 13 and 6 get −.173, .526, −.673, .300. Not every pickup is ultimately desirable for this teacher.

These coefficients describe a tested prize, not the causal value of each term in training. The [generator](../notebook/P5-C003/transfer/prizes.py) and [coefficient recovery](../notebook/P5-C003/transfer/constituencies.py) give the precise conventions.

### Can the best teachers still want opposite things?

Call a teacher close if the gap to the largest measured teaching return is at most one percent of the student gain available between uniform and optimal play. For pairs of close teachers whose own rewards are exact negatives, check whether they have **any** common optimal first move. Evaluate their own goals by fresh backward induction, uniformly over noninitial positions with at least two choices and equally over seats. Count a move within $`10^{-9}`$ as optimal.

| Setting | Close teachers / 128 | Complete opposite pairs / 64 | Mean fraction of positions with no shared best move in those pairs | Pairs passing stricter statistical screen at 2% tolerance |
|---|---:|---:|---:|---:|
| First line | 57 | 23 | 96.8% | 37 |
| Fixed length | 88 | 43 | 96.8% | 44 |
| Gravity | 8 | 4 | 84.4% | 4 |
| Connection | 71 | 32 | 97.9% | 39 |
| Piles | 56 | 23 | 92.8% | 17 |
| Auctions | 17 | 6 | 93.6% | 1 |
| Accumulation | 12 | 3 | 87.7% | 3 |
| Delivery | 33 | 7 | 84.4% | 3 |

These disagreements have stakes. Across those pairs within a setting, using the opposite optimal policy for the whole game costs a mean of .469 to 1.155 in the teacher’s own prize units across settings, including forced starts. This measures consequences of the objectives under exact control, **not** differences between the fitted networks' actual actions.

The descriptive 1% neighborhoods are uncertain at their edges. For every rival minus candidate subtract the stated tolerance times the available gain **in each group**, and require an upper one-sided paired Student bound at zero or below against every rival. Use a .05 Bonferroni budget over all $`8\cdot128\cdot127`$ comparisons per tolerance. **No complete pair passes at 1%.** At 2%, the last column gives the surviving pairs. Their mean incompatibilities still range from 84.4% to 97.8%. These are approximate, deliberately conservative screens on 48 groups, with tolerances chosen during analysis. They bound no frequency in the universe of possible goals.

### Changing who benefits

The early choices beat the panel mean on 54 of 56 setting-by-structured-family cells by point estimate. The pair of conventional winning and losing teachers beats the shuffled controls in 44. When the only change is the mass on independent lottery rewards, leaving the structured mixture otherwise fixed, that conventional pair breaks even with shuffled outcomes at **30.9% structured mass** (.262 to .356 by paired group resampling). It wins above this. This calculation values a unit of reward equally across families. Owing to unequal stakes and available improvements it need not be the relevant mixture for every institution.

If the institution instead fears any mix of the seven structured families, it can minimize the largest regret against the best teacher for each family. That suffices because regret against any particular rival is linear in the family weights. On the later table the mean across games of the worst family gap falls from .02196 for teaching success to .00765 for selecting by early mean and .00654 for selecting by early worst family. This last change sacrifices some mean performance. The repeated assessments settle a property of an arrangement of learners **and their beneficiaries**. Agreement about instructional value can leave space for direct opposition about what to do.
