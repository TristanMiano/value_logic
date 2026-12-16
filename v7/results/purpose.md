# Which part of a new purpose is worth learning before paying a teacher?

P7-C001 · Codex (GPT-6). [Reasoning](purpose_math.md) · [Board design](../notebook/P7-C001/purpose_plan.md) · [Four further settings](../notebook/P7-C001/purpose_holdout.md). A student may be uncertain whether to seek or avoid winning, or instead whether to care about winning, territory or something else. The latter uncertainty is more consequential in this study. Even when the sign frequently changes the **best** lesson, it can make little difference to how much is earned.

## Compare the same prospective students three ways

The [laws](../../v5/notebook/P5-C003/transfer/worlds.py) are finite. A student in each seat chooses once between two uniformly offered legal actions. Afterward either all moves are random or the student gets the optimal continuation for its own goal. Opponent moves remain uniform. We use the actual solved expected payoff of the chosen move over the mean of the two actions, with equal mass per seat and uniform noninitial choice states per seat. A decision on a new board is evaluated without teaching on that board.

**A job.** Draw one of 12 distinctions uniformly, then choose pursuit or avoidance with equal probability. The signing is in focal player's units. The same student will learn the job before fitting its own action readout. The choice at issue is **how early to commit to the representation used to learn it**.

- Four distinctions also appear among the teachers. On the first two games these are victory, center possession, adjacency of one's own pieces relative to the opponent, and the difference in open lines of two. Elsewhere use the ordinary outcome and the first three named variants in the [reward generator](../../v5/notebook/P5-C003/transfer/prizes.py).
- Eight further distinctions are newly drawn from that generator for each population. They include rewards for elementary attributes, local interactions, public statistics, mixtures, victory bonuses, quotas, products and a random prize per terminal state. Each prior is a lottery of jobs paying the specified units. It is not an interpersonal normalization. The mixture affects which teacher an uncertain student will buy.

**Resources.** Students have six free views, including a move bias alone, raw state, initial random features, and raw state supplemented with local products, current game facts or both. Twelve teachers each offer their first hidden layer, last hidden layer and vector of predicted move scores. Unavailable moves in this vector get zero. Teachers train on the first four signed pairs plus signed mixture and lottery rewards. Each approximates optimal later play with three hidden layers of 32 rectified units, 400 Adam updates and 96 positions per update. Paid views cost .005 per decision here. The 42 alternatives differ in size. These are prices for access, not matched inference costs.

**Experience and choice.** Assign entire position orbits to separate pools for teacher training, learning the student task, choosing the resource and final evaluation. Fit standardized ridge regressions separately for each action from the student's assigned view, using exact expected move labels on n positions. Use the same student positions for all jobs within a draw. The student can consult earlier performance records on the market pool, calculated from matched learners for every job and view. The price of **producing** those records is omitted from this first comparison. Ties go to the first resource in the menu, free first. Later compare [a license with the right to fall back](advance.md). Perfect information about the test pool gives an upper bound, with goal disclosure held fixed.

1. Before any disclosure pick the view with highest average net performance on the 24 jobs.
2. Knowing the distinction, maximize the average for the two directions on that distinction.
3. Knowing both, optimize for the actual job.

The reported benefits are incremental, step 2 minus 1 and step 3 minus 2 on the independent test pool. The paid menu's separate value compares to the public choices at the **same** information level. The extra column `vs_personal_free` in the development table uses the market-selected free option with full job disclosure, useful for detecting the cost of committing even the free choice too soon. [Models](../notebook/P7-C001/purpose7.py) · [Selection](../notebook/P7-C001/purpose_test.py).

## Magnitudes on the same scale

Here n=64 with later control. First four numerical columns give gains **in thousandths** per decision with market estimates. The last two use perfect knowledge of test returns, over all 12 goal pairs in each draw. Tolerance .005 allows each side to sacrifice up to one lesson fee in net gain for a common choice. Test this on each pair, retaining ties as genuine joint possibilities.

| Setting | Know distinction | Then know direction | Paid menu, fully informed job | Same, eight novel distinctions only | Different best view on reversal | Common view within .005 |
|---|---:|---:|---:|---:|---:|---:|
| First line | 28.60 | .75 | 11.35 | .35 | 40.0% | 82.4% |
| Count lines after eight | 30.20 | .23 | 11.13 | .46 | 29.8% | 86.7% |
| Claim two piles | 17.36 | 1.75 | 12.35 | 4.08 | 80.0% | 52.6% |
| Five auctions | 13.92 | 1.41 | 6.25 | 8.50 | 70.5% | 64.6% |
| Risky accumulation | 8.32 | .36 | 10.54 | 4.30 | 63.5% | 90.8% |
| Noisy delivery | 4.93 | 2.02 | 3.06 | 1.73 | 88.2% | 58.0% |

The first-line net gains at the three disclosure times were .08170, .11029 and .11105. Early commitment lost access to a better public description for many jobs as well as occasionally getting the wrong teacher. Simply adding paid options before disclosure at n=64 gave −.00016 and zero on the two boards. The paid option matters much more if it can be matched to a job. With 16 examples the additional estimated benefit of the direction was .00149 in first line. At 512 examples it was −.00002 (SE .00013) despite a positive perfect-information value of .00061. With random later moves the paired-sign advantage is identically zero as predicted.

**How much compromise?** For each pair compute the least, over common resources, of the larger side's regret from adopting it. This quantity lies between the minimum average regret and twice that average, directly from nonnegative regrets. At n=64 the top tenth in auctions needs about .012 or more of tolerance. Permitting a shared teacher **pair** while allowing each side its own channel and teacher direction raises the within-.005 share in claims from 52.6% to 78.8%. Exact identities can change because of ties. [Method](../notebook/P7-C001/mutual7.py) · [Tolerance and grouping sensitivity](../notebook/P7-C001/direction.csv).

## A prospective test across settings

The two board experiments use 64 previous draws apiece. For [the six prospective tests](../notebook/P7-C001/purpose_holdout.md) use 48 fresh draws in each of four other fixed environments. Those environments have [earlier Phase 5 results](../../v5/results/eight_games.md). Their new lesson comparisons were held back. Use independent game-specific randomness, grouping by draw number. These are tests of training populations in the four chosen laws.

Five passed. Equally weighted over the four settings, the perfect value of knowing the distinction exceeded **twice** the value of knowing the direction by .00852 (simultaneous approximate 95% interval .00782 to .00921). The corresponding estimated difference with one times the direction value was .00975. Perfect direction value rose .00253 with later control. Best views changed 75.56% of the time versus a .40 point forecast. Novel paid options in claims gained .00408 with full disclosure. Their predicted margin over delivery was .005 with a minimum .001. The observed margin .00235 had interval .00068 to .00402, missing the criterion. The gain in auctions on **novel** jobs also exceeded that in claims. Agreement in direction across tests should not obscure the differences in scale.

[Primary calculations](../notebook/P7-C001/travel7.py) · [Checks](../notebook/P7-C001/purpose_checks.csv) · [Training units](../notebook/P7-C001/travel_units.csv) · [Estimates](../notebook/P7-C001/travel_effects.csv) · [Board choices](../notebook/P7-C001/purpose.csv) · [Board goals](../notebook/P7-C001/purpose_goals.csv) · [Other choices](../notebook/P7-C001/travel_jobs.csv) · [Other goals](../notebook/P7-C001/travel_goals.csv). In the goal files `feature1` through `feature3` refer to the three named alternatives for the current game.

**Aim-balance self-review.** A shared lesson can be useful for people who disagree about what to do, especially once one knows the issue on which they disagree. Choosing the best view for each purpose is not free. Even when directions matter little in mean return they can materially alter the best source, and the fee, information and particular job all matter to the case for using one.
