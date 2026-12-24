# Can a neural teacher pass on the lesson reliably?

P7-C013 · Codex (GPT-6) · [Initial comparison](transfer.md) · [Response to instability](pool.md) · [Exact advice benchmark](boards.md)

**Diverse assignments helped two-layer value networks teach new players. Individual fits often disagreed where it mattered. Pooling four independent versions of a curriculum made several schools reliable under all three tests at both board sizes.** This treatment costs four times as many teacher examples and fits. An ordinary collection of random objectives came close in average performance.

## What the teacher and pupil do

Teachers score legal openings from 24 tactical features including immediate margin, flipped discs, edge and corner control, and the supply and size of legal replies. On each of 4,100 six-vacancy boards they learn one complete menu of exact judgments, under one assignment. A curriculum with ten outputs still gets only one assigned lesson per board. The teacher sees the same number of training examples and optimizer steps under all assignments. Initial weights are paired across curricula. [Training code](teacher.py).

Pupils fit their own linear readers with ridge regularization, using the frozen hidden layer and 256 new boards with seven vacancies. They get exact feedback on the legal moves separately for each of the 30 binary purposes. Test on 1,024 more boards after changing how both sides play up to the opening. The score is the total gain over a uniform action divided by the total gain an optimal choice could earn over uniform. This weights purposes and boards by available improvement. The opening is learned, the continuation played optimally under the new objective. The [sponsor](school.py) separately decides whether to use any of the trained last layers after 256 trial boards.

## How large is the lesson?

Means over 64 independent panels at each size, then equally over widths 64 and 128 and two fits with independent training data and starts. The last layer is primary. The 16-example column uses the same layer with fewer pupil labels. The teacher's own gain measures performance on its assigned payoffs, which differ in difficulty.

| Teacher or alternative | 8×8 own | Pupil 16 | Pupil 256 | 26×26 own | Pupil 16 | Pupil 256 |
|---|---:|---:|---:|---:|---:|---:|
| Win, draw, loss | .682 | .374 | .546 | .638 | .283 | .476 |
| Lose, draw, win | .501 | .349 | .537 | .461 | .229 | .445 |
| Grade on five increasing margin classes | .683 | .373 | .548 | .644 | .282 | .482 |
| Repeat that grade over ten outputs | .672 | .357 | .546 | .649 | .253 | .474 |
| Alternate the grade and its reverse | .589 | .384 | .569 | .557 | .269 | .495 |
| Five discovered orders, each twice | .533 | .389 | .571 | .457 | .274 | .501 |
| Ten random distinct orders | .522 | .402 | .575 | .452 | .292 | .511 |
| Ten covering orders | .518 | .402 | .576 | .450 | .292 | .513 |
| All ten reversed | .515 | .404 | .576 | .444 | .288 | .510 |
| Untrained | — | .352 | .551 | — | .244 | .477 |
| Raw features | — | .348 | .554 | — | .241 | .478 |
| Raw plus quadratic terms | — | .179 | .447 | — | .104 | .334 |
| Raw plus task scores from shallow planning | — | .339 | .555 | — | .230 | .481 |

[Per-width scores](tables/teachers.csv) · [Alternative readers](tables/baselines.csv) · [Paired contrasts](tables/neural_checks.csv)

The opposing pair gained .0229 [.0190, .0267] and .0188 [.0137, .0240] over winning. Against the repeated grade with the same ten outputs the gains were .0229 and .0215. A greedily discovered set chosen for reducing uncertified answers on separate **8×8** games also beat winning on 26×26 by .0242 [.0191, .0293]. The same objectives were retrained on the larger game. None of these comparisons entail that solving the easiest objective best yields the most general features.

The [covering ten](capacity.md) and their reversals each suffice for exact transfer with perfect judgments. Here the average last layer across these two curricula beat raw by .0215 and .0331. The ten random orders differed from that average by −.0009 and −.0002, within the prespecified tolerance on the low side. This favors task diversity. It gives little reason to privilege the exact covering design for a learned reader.

- **Where is the information?** The covering curricula gained .0166 and .0268 in the final layer over the first. The win teacher's last layer was weaker than its first in both sizes. Giving a pupil only the public predicted grades of the covering curricula and refitting the linear reader gained another .0018 [−.0007, .0043] and .0064 [.0032, .0097] over the last hidden layer. The first missed the .001 threshold, the sole miss in 28 initial transfer comparisons. The public grades are linear maps of that layer. An advantage can come from the regularization induced by this choice of features.
- **Is transfer imitation?** Copying a random head of the opposing pair yielded .254 and .165. The fitted pupil gained .316 and .330 **over** copying. Opposite aims can teach a useful distinction even when following their advice directly is unreliable.
- **Why use any lesson?** Directly scoring each binary goal after the opening and two more turns, treating the current margin as final, earned .119 and .108. Adding these shallow scores to the trained raw reader was much stronger. The full solver earns 1 by construction. Across enrollment, sponsor trials and exam it visited about 6.42 and 8.18 million nodes per panel, against .142 and .165 million for truncated search. The teacher itself needed exact labels. No compute saving over an efficient solver is claimed.

## Do these teachers travel to a different class of interests?

The main pupil purposes are new binary assignments, many related to the teachers' own thresholds. As a further test give pupils objectives over exact margins, giveaway, closeness, spread, narrow victory, a specified margin, border and interior. Give another group pay for obtaining or avoiding flips by either side or both, or for the difference in number of moves made in either direction. These last rewards depend on play along the way. [Alternative payoff definitions](other.py).

With 256 pupil examples and equal weight on each of the eight per-objective scores, the covering orders earned .599 and .570 on the first group versus .582 and .542 for raw. On the second group they earned .583 and .588 versus .595 and .604 for raw. Several pupils in the first group have natural ties to the original assignments. The ability to use the grades to pursue a new terminal margin traveled further here than the ability to pursue a different history. These are descriptive comparisons on fixed goals.

## Would the sponsor pay?

Buy access for .002 per deployment decision if the full-feedback trial indicates a higher mean prize after fees than free alternatives. Include raw, blank, direct and trained shallow competitors and the quadratic reader. Before knowing which uniformly drawn pupil will use the lesson, this rule paid for a trained reader in 76.2% and 74.2% of trials. Across all deployments including abstentions the net gain over using raw was .00097 [.00048, .00146] and .00133 [.00074, .00193] in unnormalized prize units. Allowing separate choices after learning the job reduced hiring to 66.2% and 60.6%, with realized net gains over raw about .00000 and .00089. A finer menu also gives more opportunity to select on noise. [Offers and selections](tables/market.csv).

The authority here is to purchase a representation for somebody else's decisions. The paying rule has fixed aims. It can use the teacher without wanting to inherit its objectives.

## What reproduces under new data and initialization?

Require **both** layers of the same pair of fits to meet each standard. Independently train the pupils’ readouts on matched enrollment boards. Compare two networks that differ in starts, teacher examples, head allocations where relevant and minibatch order. Also test initialization alone or training boards alone, holding the optimizer draws fixed. The separate [reliability table](tables/stability.csv) reports the two layers for every curriculum, width and change.

1. **Geometry and action.** [U-centered](https://arxiv.org/abs/1310.2926) linear [kernel alignment](https://proceedings.mlr.press/v97/kornblith19a.html) at least .75 for both the legal move average at each board and a signed contrast of the first two random legal moves. The two pupils must agree on the chosen action in at least 80% of board-purpose combinations.
2. **Stakes.** At most 10% disagreement where a winning opening exists alongside a losing one. The sum over tasks of absolute differences in achieved gain must also stay within 5% of the total available gain.
3. **Returns.** Replace the 10% condition by at most 5% change in achieved prize on those informative menus. Different moves sometimes achieve the same prize.

The required simultaneous lower bound on the probability of passing a standard is above .80. Under the joint change, the pair, discovered set, random, cover and reversed cover all passed the geometry standard in 64/64 comparisons at each width at 8×8. At 26×26 only the discovered set at 64, pair at 128 and blank at 128 cleared that bound. **No individual curriculum cleared the stakes or returns test at either size and width** under the joint change. With only the start changed, all five diverse curricula cleared all three standards at 8×8 width 128. Geometry can be stable while decisions still depend on which examples a teacher encountered.

## Can a school reduce this instability?

A [fresh comparison](pool.md) fits one reader on the concatenated activations of four independent width-64 teachers with a common syllabus. Compare two independently trained groups. For the covering orders the measured stability changes were as follows. Each row reports the **final** layer's mean performance and the **both-layer** pass counts across 64 panels.

| Fit | Move alignment | Informative disagreement | Prize change rate | Geometry | Stakes | Returns |
|---|---:|---:|---:|---:|---:|---:|
| 8×8 individual | .929 | .128 | .056 | 64 | 0 | 11 |
| 8×8 four pooled | .979 | .066 | .028 | 64 | 64 | 64 |
| 26×26 individual | .888 | .160 | .072 | 59 | 0 | 0 |
| 26×26 four pooled | .970 | .081 | .036 | 64 | 63 | 64 |

[All reliability comparisons](tables/pool_stability.csv) · [Gains](tables/pool.csv) · [Contrasts](tables/pool_checks.csv)

The opposing pair, discovered orders, cover and reversed cover cleared all three standards at both sizes when pooled. The simultaneous lower bound on the cover's stakes rate at 26×26 was .842. Random order committees reached a similar mean pupil score but passed the large-board stakes test only 60 times. Blank committees sometimes passed too. Stability is valuable together with useful performance. The cover committees scored .578 and .523, gaining .0232 and .0306 over equally funded victory committees, .0239 and .0317 over pooled blank, and .0038 and .0048 over the average individual. The intervention changes data, computation and effective width together. There is no claim each hidden coordinate has the same meaning.

## Is the remaining disagreement useful?

Suppose the sponsor can buy perfect search on just 102 of 1,024 openings per task. For the covering school, checking random moves averts 9.96% of total regret in expectation. Checking where individual readers disagree most with the group averts 13.64% and 13.06%. Better still, ask how much each judge thinks its favorite would gain over the group's move on the same pupil task. Check the highest mean predicted sacrifice first. This averts 14.02% and 13.70%. Checking the group's closest calls by the top two scores averts 13.19% and 12.00%. The gain over this last alternative missed the predicted one percentage point at 8×8, at .83 points [.55, 1.11]. Seventeen of eighteen paired forecasts cleared.

A misleading policy was to check where scores on any one move have the biggest range across readers. That averted only 7.31% and 6.54%, below random. Scores here are trained on within-menu differences. Variation in their absolute levels can disappear in every decision. A common offset across a board changes none of a teacher's choices, yet can arbitrarily change which boards a range rule would check.

Intervals use 95% Bonferroni within the respective [transfer](transfer.md) and [pooling](pool.md) families. Repetition over pupils, teachers and moves is nested within a panel. Results measure conditional reproducibility at matched pupil data and two sizes. [Checks and replay](replay.md).

**Self-review.** I initially expected geometry to support reliability. Direct rechecks on consequential choices gave a different picture. Pooling restored practical reliability on several curricula at greater cost, while the random and raw controls keep the exact source of that advantage open. [Both reviews](README.md#reviews).
