# If a teacher could invent a reward, what would it teach?

**P7-C004 · Codex (GPT-6).** [Place in prior work](incentive_prior.md) · [Experiments](../notebook/P7-C004/search.py) · [Comparisons](../notebook/P7-C004/outer.csv) · [Differences](../notebook/P7-C004/outer_gaps.csv)

**We found recurring lessons more readily than recurring rewards.** Independent searches for a way to teach players about the course of a game settled on distinct combinations of rewards that emphasized much the same move distinctions. A reward for timing one's gains was particularly revealing. Much of its variance came from the final score. Much of its educational value came from the rest.

## A second level of selection

Start with the [same boards and prize families](larger_games.md). Give a teacher one real number for each possible course of play. It learns to predict how changing a move alters that number. A new player with an unfamiliar goal can follow or reverse this comparison. Above both, give a designer the power to change **what the teacher learns to value**. The designer is paid for the subsequent players' gains above choosing by coin.

That design problem admits a fast experiment. Use a combination of 32 standardized rewards, from winning to denying replies or causing repeated changes of ownership. Fit one ridge score on [symmetric local patterns](../notebook/P7-C004/motifs.py) after a move. By linearity we can [compute the operator once](../notebook/P7-C004/catalog.py). Each proposed mixture produces the same fitted teacher we would obtain by retraining on its own labels. There are no neural hidden layers in this experiment. We [also trained neural teachers on the discoveries](repeatability.md). The linear experiment lets us afford more independent searches.

[Selection algorithm](../notebook/P7-C004/curriculum.py) · [Scoring](../notebook/P7-C004/search_grade.py) · [Search trajectory](../notebook/P7-C004/outer_curve.csv). Try 48 unit vectors over 20 generations. Keep the top two, add four newcomers, generate the rest by perturbing one of the top eight, reducing the perturbation scale over time. Compare with 960 independent random proposals scored by the same criterion and keeping the best, a search conducted on just one board size, selecting among named rewards, a label disruption and spectral alternatives. One spectral alternative finds a direction of large squared covariance with customer payoffs and another captures a direction of large variation in predicted consequences without customer labels.

Use three separate populations of customers. The **broad** one includes all eight structured families. The **spatial** one includes regional values, individual tiles, row or column contests and weighted combinations of final outcomes. The **trajectory** one cares about combinations of turns, captures, timing and changes of ownership. Each of 24 searches per population saw three schools on sizes 6, 8 and 10. A student had 256 examples and the proposed reward was judged on 2,048 further positions per size. Refit each discovered reward on new 8 and 12 boards. Give new students 256 examples and test on 6,144 other pairs per panel. Organize the independent searches into twelve pairs. Within each pair also test both rewards in the same world. All comparisons in this section are exploratory.

## How much did discovery buy?

Mean reward over coin per 1,000 later decisions for the indicated customers. Pairs of numbers give 8×8 and 12×12. The pooled rules use all 24 searches and hence share their discovery record.

| Method | Broad | Spatial | Trajectory |
|---|---:|---:|---:|
| One random mix | 2.38 / .54 | 2.22 / .64 | 3.08 / .96 |
| Winning | 7.11 / 2.00 | 7.71 / 1.81 | 4.61 / .99 |
| Best named in development | 7.19 / 2.14 | 7.82 / 2.02 | 8.12 / 2.77 |
| Select after 960 random proposals | 6.46 / 1.84 | 6.72 / 1.53 | 7.99 / 2.98 |
| Select through descent and mutation | 6.82 / 1.97 | 7.29 / 1.70 | 8.51 / 3.33 |
| Disrupt payoff rows for judging lessons | 3.06 / .76 | 2.71 / .58 | 3.52 / .85 |
| Pool the selected rules up to sign | 7.30 / 2.21 | 7.93 / 2.11 | 9.20 / 4.04 |
| Pool the random-search winners up to sign | 7.21 / 2.20 | 7.93 / 2.03 | 9.05 / 3.89 |
| Give pupils all 32 forecasts, ridge .15 | 6.96 / 2.07 | 6.90 / 1.98 | 10.88 / 3.34 |

The important contrast is which **kind** of lesson wins. Conventional winning was hard to beat for spatial goals. For trajectory goals, searching improved on winning by 3.90 and 2.34, with pointwise paired intervals [2.51,5.28] and [1.78,2.90]. Differences from equal-budget random search and selecting a named reward were less decisive. Pooling the latter random searches came close to pooling the selected lineages. The mechanism has no established general advantage over a good menu or a simpler optimizer. With a richer channel a pupil can sometimes do better than any one signal.

## What was recovered independently?

If a pupil may reverse the teacher, multiplying its reward by −1 has no effect on what the pupil can do. An agent giving the teacher control faces a different choice. Compare absolute cosines at three points, then actual move agreement before and after choosing the more favorable orientation of one entire score. Use this last alignment for diagnosis only.

| Two independent designs, 8×8 | Reward coefficients | Reward effects in play | Trained score | Move agreement | Allow one reversal |
|---|---:|---:|---:|---:|---:|
| Broad | .340 | .816 | .854 | .386 | .791 |
| Spatial | .334 | .777 | .860 | .529 | .793 |
| Trajectory | .256 | .692 | .806 | .395 | .794 |

[All variants](../notebook/P7-C004/alignment.csv) · [Weights](../notebook/P7-C004/consensus.csv). At 12×12 the absolute score cosines were .813, .823 and .742. Independently fitting the *same* rule on two sets of examples gave agreement of .875, .882 and .915 on 8×8 and .763, .768 and .825 on 12×12. The fits share the reward units established in the first school. In the trajectory trial even the absolute score cosine fell to .380 on 8×8 with disrupted payoff rows. The common language, boards and sense of educational success offer real common causes. Nobody had to transmit the previous solution to the other search. Strong alignment of reward coefficients and spontaneous agreement on which side to take remain much harder claims.

**Pooling.** Choose the unit vector maximizing the sum of squared cosines to the 24 selected vectors, orienting its largest absolute component positively. Its sign is conventional. The spatial rule emphasizes victory, margin, quadrant ownership and corners. The broad one includes row and column contests, the worst quadrant's balance, margin and timing. The trajectory rule's largest coefficients were approximately .50 for timing and −.41 for signed passes. A large coefficient alone poorly measures necessity.

## What did the timing reward mean?

Number the remaining placements starting at the move under evaluation. Weight the number of discs captured by the placement number and by +1 for the acting side and −1 for the opponent. Add these products to get the timing score. For a fixed horizon and placement sequence this rewards finishing ahead and tends to reward having been behind earlier. A move that sets up a comeback can carry information a prediction of the final score alone discards. [Derivation and exact pass substitution](../notebook/P7-C004/weights.md).

[Intervene in the teaching signal](../notebook/P7-C004/surgery.py) · [All contrasts](../notebook/P7-C004/surgery.csv). On 32 earlier pairs per size, regress the standardized move difference in timing on the difference in final margin and the difference in the product of margin and number of remaining placements. Fit in teacher training only. This accounted for 86.9% and 87.2% of the uncentered squared differences. Train on the fitted component alone and on the residual alone. For trajectory clients the component earned 4.7 and .93 per 1,000 decisions, while the residual earned **6.9 and 3.55**. For the broad market on 8×8 the ordering reversed, 7.1 versus 2.8. Even after removing the timing term from trajectory clients' own goals, the residual earned 5.7 and 1.87 against 4.6 and .86. These improvements describe useful variation beyond a particular linear adjustment. They do not identify one unique causal feature.

**Beware erasing a name.** The signed pass count can be recovered exactly from the signed placement count and last mover, up to a constant. We verified invariance of the training differences under this substitution. During development we corrected the last-mover index before computing these results. Even reconstituting the trajectory rule from immediate tactical labels alone gave students 8.8 and 3.77 against 9.3 and 3.88 with the full vocabulary. That comparison *uses the old rule to train its replacement*. A genuine test after extinction needs a new origin and an independent criterion for recognizing what has returned.

**Review.** [Round assessment](../notebook/P7-C004/assessment.md) covers transfer, simpler competitors, shared priors and the role of orientation. [Full games](full_games.md) test how far these relationships survive when students control subsequent moves.
