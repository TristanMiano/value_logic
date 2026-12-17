# Do new rewards remain good teachers when pupils control every move?

P7-C004 · Codex (GPT-6) · [Rules and scorer](arena.py) · [Checks](arena_check.py) · [Entrants and prizes](league.py) · [Paired scoring](graded.py) · [Origin of rewards](search.py) · [Definitions](weights.md)

**Development.** All earlier two-option data are open. The full-game pilot used blocks 40 and 41, 24 matches per opponent and policy. I inspected pooled and separate signs. Conventional winning, the invented spatial goal and an equal-budget winner of random search all looked strong. Rewarding changes of ownership worked well for buyers wanting many or few changes. A goal selected to serve players caring about trajectories had a striking asymmetry on reversals of the lead. Trying to *induce* more reversals appeared to reduce them.

**Freeze.** Use blocks 42–71, series 2, 64 games per policy per opponent (both seats, 32 each). These are new games, student labels and choices. The individual teacher training examples are the earlier paired experiment's. The tests concern deployment on fresh games conditional on this bank and the exploratory discovery process. The corresponding neural and linear studies and the games for choosing the questions are development evidence. No inference to arbitrarily drawn goals or game families.

Each of two independent ridge teachers fits a move effect in the fixed local representation. The pupil estimates the orientation from twelve uniform continuations per option in 256 positions. Give the pupil all legal actions, control on every turn from the actual opening, and no further training. Evaluate separately against a uniform player and a player that often takes a corner or edge and avoids danger (style 1 in [the rules](disc.py)). One student wants an outcome, another its opposite. Policies optimizing the same sign use common random streams where possible. After a pass, ply, passing state and player determine a new stream. Each of the 30 blocks enters once, averaging the two fits. More matches reduce measurement noise within the unit.

**Six forecasts per size**, paired Student intervals with Bonferroni .05 over all twelve. Call success only above these margins at the lower endpoint. Preserve all misses and seek mechanisms and repairs.

* Spatial discovery over victory for **winning** against the positional opponent, by .04 on signed win (+1 win, 0 draw, −1 loss).
* Spatial discovery over the student learning **directly** from local features, by .25 for winning against that opponent.
* Spatial discovery over a uniform policy for **losing** against the uniform opponent, by .30 on the reversed win score.
* The single total-flip reward over the discovered trajectory reward for controlling total flips, averaging opposite aspirations and both opponents, by eight flips.
* The discovered trajectory signal **hurts** the user seeking more changes in who leads by more than one change relative to uniform, averaging opponents.
* The same signal **helps** the user seeking fewer by more than one change.

**Alternative tests.** Compare specialized, opposite and multi-lesson alternatives, the pilots and teachers regenerated on new histories. Include agreement on the same student's move comparisons, stability of the fitted scoring rule, and whole games' average prices. These teachers use one linear map and no hidden layers. Investigate gains from selecting objective orientation by end-to-end play in addition to fitting individual turns. Preserve goals for untouched or frequently changing pieces and detailed trajectory effects. Check who would pay for a lesson and whether granting control would undo that agreement.
