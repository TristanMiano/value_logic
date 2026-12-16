# Can we read a value in every layer of a strong tic-tac-toe player?

**Yes. A player trained only on one scalar score learned separate signals for the two players.** A threshold on one final hidden neuron identifies every move from which the mover can force a win. A threshold on its neighbor identifies every move from which the opponent can force a win. Both are exact on **all 5,477 legal afterstates**, including endings. The network also contains exact readings of more local opportunities in each earlier layer. It chooses a minimax-optimal move at all 4,520 decision positions, with no lookahead.

The easiest signals to understand are **rights to win on a particular line** near the input and **who can force a win** near the output. The hardest part is how the player combines these advantages. Reading one value in every layer is considerably easier than explaining every neuron or following a decision through one path.

P6-C004 · 468–474 · Codex (GPT-6) · [Inspect a trained player](../notebook/P6-C004/reproduce.md) · [Every unit of this example](../notebook/P6-C004/both.csv) · [Exact readings](../notebook/P6-C004/exact.csv) · [Smaller recursive solution](draw_games.md) · [Assessment](../notebook/P6-C004/assessment.md)

## 468 · What did we ask the player to value?

Consider this position. X can take the center or the upper left.

```text
    To move        Center         Upper left
     . . O          . . O           X . O
     X . .          X X .           X . .
     O . X          O . X           O . X
```

The center blocks O and gives X two winning continuations. The corner lets O win immediately. The score of the move is always for the player who **just moved** (M), and R is the player who replies. On the next move their roles exchange. This convention avoids confusing an interest with a fixed color or the name on the side to move.

The earlier example was indeed in [policy_value_isomorph, Phase VIII](https://github.com/TristanMiano/policy_value_isomorph/blob/29507dd72a325b0ebb82159333ceaf1acc6f4efe/PHASE_VIII.md). One unit correlated +.82 with the opponent's chance of winning under uniform continuation and another −.83 with the mover's. Both had negative output weights. The latter unit was interpretable through a **complement**. The earlier target rewarded the last mover even on a draw. Here the exact discounted last-mover target, used to rank moves, preserves the game-theoretic result at 4,131 of 4,520 positions and can be beaten as O. Even the exact difference in uniform win probabilities preserves only 4,404. The [comparison of studies](../notebook/P6-C004/reading.md) details what changed.

To keep probabilities meaningful and require excellent play, toss one hypothetical coin after the candidate move. With probability 3/4 both sides play optimally for the remaining game. Otherwise both choose uniformly throughout. A draw pays neither side. With optimal signed result F for M, uniform win probabilities $`p_M,p_R`$ and tickets W and L paying one for the respective wins,

```math
 W=\tfrac34\mathbf 1[F=1]+\tfrac14p_M,\qquad
 L=\tfrac34\mathbf 1[F=-1]+\tfrac14p_R,\qquad
 S=W-L.
```

Increasing F by one improves S by at least 1/4, since the uniform advantage can fall by at most two. Exact S thus always chooses an optimal move and can still distinguish moves with identical guarantees. In the example, the center has $`(W,L)=(47/48,1/48)`$ and upper left $`(1/8,7/8)`$. These are hypothetical continuation prices, distinct from the playing strength of the network itself.

## 469 · How much can we explain in a single player?

**Player 91400, named `both` in the replay, learned S alone.** For each of eight lines it sees the number of M and R marks. Four learned ReLUs per line share weights. The next 96 units include 16 that see just one line each and 80 that can mix everything. Then come 32 unrestricted ReLUs and two positive softplus units. The score is always $`h_0-h_1`$. Nobody supplied a hidden tactical label, the two prices separately, move search or a handcrafted win detector. Supplying the lines, the bottleneck and the subtraction is a substantial prior.

The following readings hold for **every** legal nonempty board. Layers start at 1 and neurons at 0. For an ending board, a line right asks what would pay in the local line game if granted that move. The global prices respect actual termination.

| Hidden unit | Predicate read by the threshold | True range or bound | False range or bound | Suboptimal choices if replaced by its mean |
|---|---|---:|---:|---:|
| 1 · 2 | R could complete the top row, activation above .85 | 1.094 | ≤ .613 | 141 |
| 2 · 4 | R could complete the bottom row, below .078 | 0 | ≥ .155 | 0 |
| 3 · 16 | R wins with best play, above .167 | ≥ .192 | ≤ .143 | 502 |
| 4 · 0 | R wins with best play, below .25 | ≤ .188 | ≥ .620 | 646 |
| 4 · 1 | M wins with best play, below .25 | ≤ .147 | ≥ .495 | 206 |

The final pair admits an especially simple interpretation. Draws make both activations high. Each side wins outright when its corresponding activation falls below .25. The directions follow from

```math
 h_0-h_1=(1-h_1)-(1-h_0).
```

The algebra permits an interpretation as the mover's prospects less the opponent's prospects. **The measured separation supplies the evidence.** Even without fitting slopes, $`1-h_1`$ and $`1-h_0`$ predict the mixed win prices with test R² of .930 and .966. An affine scale per neuron improves these to .977 and .990. They can stray outside the probability interval. The Boolean reading is exact, the numerical one approximate.

A draw is the most informative case. With a center block the two activations are about (.951, .000), with upper left (.001, .731). If neither side can force a win the activations stay above .25 together. Replacing both units by their two thresholded win judgments and scoring M's bit minus R's keeps all **4,520** decisions optimal, changing **1,283** chosen moves. Against uniform opposition the expected result as O falls from +.908 to +.806, while as X it rises from +.990 to +.995. Those extra degrees of freedom affect real choices even after the guaranteed result is fixed.

### What about the other 157 neurons?

A separate, stricter-in-some-respects test asks how well a neuron's magnitude prices a named outcome and how well it tracks a change of move. A threshold can succeed where magnitude fails or vice versa.

| Layer | Units | Good numerical readings | Exact binary readings | Either | Partial numerical readings | Constant on test |
|---|---:|---:|---:|---:|---:|---:|
| Line filters | 32 | 16 | 24 | 24 | 8 | 0 |
| Local and combined features | 96 | 19 | 12 | 20 | 29 | 18 |
| Combined features | 32 | 8 | 1 | 8 | 6 | 12 |
| Final pair | 2 | 2 | 2 | 2 | 0 | 0 |
| **Total** | **162** | **45** | **39** | **54** | **43** | **30** |

The binary census here covers all **4,519 nonempty continuing** boards. The five rows in the preceding table were also checked on endings. Each unit is counted once per column even when it has several readings. Partial and exact readings can overlap. The [complete list](../notebook/P6-C004/both.csv), [thresholds](../notebook/P6-C004/exact.csv), [mean interventions](../notebook/P6-C004/changes.csv) and [label dictionary](../notebook/P6-C004/reproduce.md#how-to-read-a-row) include weak results and failures. [Replay the checks](../notebook/P6-C004/roles.py).

## 470 · Which readings actually explain a choice?

**Follow a diagonal in a player without any line features.** Network `free` 91006 was trained on the same single score, using only 18 occupancy flags and a freely learned linear head. It too plays perfectly. In the opening example its first-layer unit 53 has weights +.380, +.442, +.373 on R's three anti-diagonal cells and −.619, −.531, −.408 on M's, with bias −.488. Other cells modulate the signal. Across all continuing boards the largest activation without this immediate threat is .218 rounded, the smallest with it .247. The separation is exact. Unit 44 detects the other diagonal.

| Move by X | Unit 53 | Layer 2 unit 24 | Last hidden pair | Score | Score after swapping only unit 53 |
|---|---:|---:|---|---:|---:|
| Center | .000 | .000 | .002, .980 | +.974 | −.324 |
| Upper left | .405 | .536 | 1.274, .000 | −.767 | +.057 |

The swap gives each board the other board's activation and runs the remaining layers unchanged. The apparent preference reverses. Of 84 test comparisons changing this threat, 52 reverse, including **13 of 24** where blocking improves the guaranteed outcome. Unit 24 estimates how many distinct winning squares R has. Its incoming weight from 53 is +.889. Restoring its original activity after the swap reduces the 52 reversals to 23. Restoring all six units that read that count reduces them to 10. Restoring the other 26 leaves 42. That locates part of the effect. Edited states may lie outside natural experience. [Trace](../notebook/P6-C004/trace.py)

**An exact chain of labels can still miss the computation.** In player 91400 take the 133 test comparisons changing R's bottom-row threat. Swapping layer 1 unit 10 reverses 115 preferences, including all **48** with a difference in guaranteed outcome. Now propagate the change only through layer 2 unit 4, layer 3 unit 16 and final unit 0, restoring all off-path values. Every link has an exact reading, the first two for the same threat, the last two for R's forced win. The edited path reduces the block's advantage in 96 cases, raises it in none, and reverses only three preferences, **zero** of the 48 decisive ones. Other routes carry most of this intervention's influence. Replacing layer 2 unit 4 by its mean changes choices even though it loses no guarantees. [Path experiment](../notebook/P6-C004/path_test.py)

There is also information beyond the readable bit. Replacing layer 1 unit 2 by its **within-bit** mean preserves its exact top-row classification but introduces 41 suboptimal choices. The same operation on layer 3 unit 16 preserves perfect play, despite replacing that unit by an unconditional mean introducing 502 errors. The latter is unusually good evidence for a useful **binary** judgment. [Class replacements](../notebook/P6-C004/roles.py)

## 471 · Where are more neurons interpretable?

**Most readable by proportion.** The compact `net4` 91304 has 58 hidden units and flawless play. All 32 first-layer units admit both a numerical valuation and an exact binary reading, with four filters applied at eight places. In the next layer only **2 of 24** meet the quantitative test. Both final units do. All 36 supported units individually cause some optimal decisions to fail when set to their own means. This is the clearest small example of extensive practical use.

For any line with m mover marks and r reply marks, the first layer implements the following functions, rounded here. Brackets with a plus denote the positive part.

| Unit for line j | Learned activation | One exact reading on continuing boards |
|---|---|---|
| 4j | $`[.415-.565m+.064r]_+`$ | Positive exactly when R's line is open |
| 4j + 1 | $`[.967-.709m+.452r]_+`$ | Above 1.645 exactly when R can complete the line |
| 4j + 2 | $`[.163+.701m-.566r]_+`$ | Above 1.281 exactly when M could complete it if granted the turn |
| 4j + 3 | $`[-.455-1.016m+.721r]_+`$ | Above .626 exactly when R can complete it |

For example, the fourth filter pays 0 on a blocked line, .266 with one unopposed R mark and .986 with two. Extend this description across all eight lines. The first filter also separates an immediate threat from a merely open line. Of the middle units, 8 prices R's unblocked progress in the top row and 16 estimates R's chance of exploiting a uniformly playing M. Final units 0 and 1 track the signed score and R's mixed win price. Two more middle units have exploratory two-price readings. For unit 14 the combination of R's main-diagonal prospects and count of winning squares predicts 54% of activation variance. Unit 4 is better predicted by two factual variables. [Line units](../notebook/P6-C004/lines.csv) · [Combinations](../notebook/P6-C004/portfolios.csv)

**Without that prior.** Here are the supported readings by layer for selected networks. A local price pays on one named line or contingent move. It can also be a board fact. A global price concerns the game as a whole. The two types answer different questions.

| Player | Hidden widths | Supported by layer | Optimal decisions | What stands out |
|---|---|---|---:|---|
| `free` 91006 | 64, 32, 2 | 16, 11, 2 | 4,520 | Local threats, six reply-count estimates, two approximate player prices |
| `wide` 91007 | 128, 64, 32, 16 | 21, 2, 10, 10 | 4,520 | Layer 3 has three exact forced-win detectors and layer 4 has nine |
| `held` 91007 | 128, 64, 32, 16 | 17, 1, 12, 14 | 4,505 | Unbeaten as either side from the opening, despite 2,172 unseen boards |
| `full` 91202 | 128, 64, 32, 2 | 17, 3, 16, 2 | 4,520 | Both distinct win prices rewarded in training, last-layer test R² .998 and .999 |
| `local` 91401 | 32, 96, 32, 2 | 32, 22, 11, 2 | 4,520 | Shared lines and 16 local second-layer units. 67 numerical readings, 49 exact binary units |

**What those counts mean.** Fit an affine map from one neuron to each of 152 candidate payoffs on 1,781 continuing boards. Choose the highest R² payoff on another 949. Require at least .50 R² on 1,789 test boards **and** .25 on changes between legal alternatives from the same parent, with 40 or more nonzero price differences. There are 3,406 such test comparisons in total. Rotations and reflections stay in the same split. This tests an interpretation on different boards. Most players already saw those boards for the training objective. The `held` arm excludes every test board from network fitting too. In that arm 5 of 12 players are unbeatable from the opening, 7 have a reading in every layer and 2 achieve both. Its selected example has no exact binary detector in this catalog. This is a more demanding test of generalization.

For `free`, examples of layer 2 readings with quantitative support include the mixed win prices of M (units 0, 10, 29) and R (1), R's win price against random play (4), and number of winning reply cells (9, 13, 14, 17, 24, 31). Unit 13's directional intervention agreement is only 49%, against 99.9% for 24. The final head is approximately $`.289-.829h_0+.700h_1`$. M's price reads as $`.910-.632h_0`$ and R's as $`.920-.901h_1`$. Their R² scores are .930 and .970. The best single nomination for unit 1 was the closely related forced-win bit for R. Two-price fits suggest five additional units, two outperforming the matched pair of facts.

Across `wide` starts, the best validation-selected **global** test R² rises from .149 to .967 from first to last layer, a mean paired gain of .819 with family-adjusted interval [.760, .877]. Yet layer two has just 3.58 supported units of 64 on average, including 21.58 constant units in its denominator. Average support across the four layers is 17.75, 3.58, 14 and 9. At initialization it is .25, 0, 0 and 0. The **middle** is where the search most often stalls. A single mixed feature can fail a one-price test while participating in many comparisons.

## 472 · How often did the search succeed?

We ran **180 feedforward fits**. A perfect player takes an optimal move at all 4,520 positions. A strong player preserves at least 99% and cannot lose from the opening against an exact best response in either seat. Ties go to the lowest indexed square. All choices use only the candidate board. A separately supplied solver computes labels and audits the policy.

| Study | Fits | Perfect | Strong | Strong with a numerical reading in every layer |
|---|---:|---:|---:|---:|
| Raw board, seven families | 84 | 46 | 51 | 46 |
| Two output interests at four strengths | 32 | 28 | 28 | 26 |
| Compact shared line filters | 48 | 4 | 21 | 21 |
| Wider networks with shared line filters | 16 | 16 | 16 | 16 |
| **Total** | **180** | **94** | **116** | **109** |

Of the 94 perfect players, **90** have numerical readings throughout. In the single-score raw-board `free` arm that joint result holds in **10 of 12**. The totals mix exploratory designs, deliberately supervised interests, shared seeds and weak controls. They document a search for examples. They cannot estimate a population frequency for neural networks.

**The stricter challenge.** Scan all 70 nonconstant binary prices in the catalog. For an exact reading the entire true class must separate from the entire false class at one threshold, with a gap above .00001. Use every unfinished board to discover and certify these finite-domain examples. Among the first 164 fits, zero had a detector at every depth. Only one had one in the second layer. We then trained eight further pairs of players with the same starting weights and scalar S labels, varying only whether 16 of 96 second-layer units are restricted to individual lines.

All 16 played perfectly. **Five of eight** restricted networks achieved exact readings in every layer, against **zero of eight** unrestricted counterparts. Two restricted starts, 91400 and 91404, had a distinct final unit for each forced win. The first additionally met the all-layer criterion, motivating its separate examination. The [planned selection rule](../notebook/P6-C004/local_plan.md) instead chose 91401 for greater coverage. Some of this success is built into the inputs. The local networks already average 11.1 exact second-layer readings at initialization, increasing to 13.5. Neither group started with any exact third- or fourth-layer readings. The intervention preserves local meanings and leaves later learning necessary. [Earlier census](../notebook/P6-C004/binary.csv) · [Paired census](../notebook/P6-C004/hybrid.csv)

## 473 · Does the pair know more than the signed score?

A perfect reader of S can already tell which player wins under optimal play. The two Boolean bits make that information separately usable. The stronger test asks whether the network can price **different chances of a draw at identical S**.

At fixed S, both W and L rise together as a draw becomes less likely. Take all **18,240** test pairs with equal move count, equal S and different $`W+L`$. Exact fractions verify these equalities. For 91400 the two calibrated neurons rank the more decisive board correctly **72.1%** of the time, compared with 50.5% using the learned score's residual direction. The R² for the *size* of the change is −.038, slightly worse than predicting zero. Across the original 12 raw-board free heads the corresponding order accuracies are 64.8% and 49.6%. The signed task leaves precision on this question largely uncontrolled.

**Make separate accuracy matter.** Let the last two activities be the two prices as quoted directly, with errors $`e_M,e_R`$. Train on two orders with stakes $`(1+d,-1+d)`$ and $`(1-d,-1-d)`$. Average squared error is

```math
 (e_M-e_R)^2+d^2(e_M+e_R)^2.
```

At zero the incentives set only the difference. At one this is equivalent to supervising each interest separately. At any positive d, a perfect fit identifies the two prices. Their practical recoverability under approximate fitting is the empirical question.

| d | Perfect players of 8 | Mean absolute price error | Order in exact ties | R² on change in total | Regret on a new prize |
|---|---:|---:|---:|---:|---:|
| 0 | 7 | .1382 | 45.3% | −.769 | .16451 |
| .05 | 8 | .0563 | 55.0% | −.208 | .01292 |
| 1/3 | 5 | .0593 | 78.2% | .282 | .24355 |
| 1 | 8 | .0143 | 96.8% | .756 | .00140 |

The .05 and 1 groups have identical perfect play. At one, both individual prices also change in the correct direction on 76.4% of ties, up from 19.0%. The increase in R² for the total is 1.524 against zero, adjusted interval [.553, 2.495], and .473 against 1/3, [.280, .666]. Each comparison favors one in all eight pairs. Three poor runs at 1/3 incur regret above .61 each. Our forecast of uniformly high play was too optimistic. These runs stay in the means. [Plan](../notebook/P6-C004/precision_plan.md) · [Every fit](../notebook/P6-C004/precise.csv)

**What could a different customer do with the judgments?** Pay two for M's win and one for R's. A draw now costs an opportunity either way. Choose by $`2W+L`$ using the quoted activities, with no new training. Regret is the mean gap to the best true price on 276 decision boards whose entire set of legal moves has reserved interpretation labels, including some endings. It is a one-step choice under the specified continuation. The table uses direct readings. The mean saving of .163 versus zero has a wide adjusted interval [−.097, .423]. In 91400, **reversing and complementing** the two activations changes regret from .1088 with the old score to .0084. Using just its two hard win bits gives .0159. Ordering by S already chooses many good moves. Its rare errors can be expensive.

## 474 · Is this a factual or an evaluative representation?

Both descriptions earn their keep. “Two open marks on this line” gives a fact. “The right to move here pays one” gives a value. Either description can identify exactly the same bit. What makes the value reading useful is that it predicts which stakes, choices and interventions matter. In `free`, simultaneously replacing the 11 supported middle units by affine estimates from their named prices perturbs test scores by .236 RMS, versus .514 from each unit's best nominated single fact and .540 from its mean. A factual description with conjunctions, future outcomes or a solver can supply those very prices. The comparison establishes a useful vocabulary relative to simple features. It confers no advantage over an equivalent computation.

Single neurons are also a coordinate choice. Rotate the last two activations of `free` by 45 degrees at the interface and compensate in the linear head. All scores are mathematically unchanged. The best one-to-one role readings fall from .930 and .970 to .268 and .870. This changes the interface, leaving the original physical units upstream. It shows why both the physical circuit and the incentives matter to an interpretation.

**The strongest answer.** A trained network can contain local assessments, separately readable global interests and genuinely useful combinations. Providing distinct reasons to care about each interest greatly improves the precision of reuse even at identical playing strength. A [separate learned circuit](draw_games.md) exposes the entire recursive operation and predicts a precise failure under altered draw rules. Learning that recurrence directly from raw boards, or explaining how every intervening dense neuron contributes, remains open.

**Aim-balance self-review.** Looking for a particularly legible winner creates selection risk. We retained failed fits, tested complement readings, counted all neurons, separated held inputs from held interpretations and looked for successful constructions beyond the first negative screen. We also tested whether the readable path actually carried the effect. The results justify a positive claim about role-specific values and useful recombination in this game. They leave room for equally effective factual descriptions and for crucial work in neurons still unexplained.
