# Is the reward wrong, or is its use too rigid?

P7-C004 · Codex (GPT-6) · [First deployment](league_plan.md) · [Experiment](compass.py) · [Scoring](steer.py)

**Origin.** All league outcomes open. Both fixed orientations of the trajectory signal often suppress changes of lead. In the 24-game-per-side-of-market pilot (index 40, each opponent, balanced seats), a player with access to the current lead could correct that failure. A direct rule with more information looked stronger still. The time-dependent control helped less than feedback. No outcome from series 2 used here. Tested the independently written loop on 192 fixed-policy games against the original simulator, checking reversals, margin and number of moves.

**New play conditional on these teachers.** Series 2, 8 and 12, indices 42–71, two independent fits per signal. For each player, play 80 new games per opponent, alternating seats. Within block, pair on random streams. Learn which way the signal points towards more immediate gain by the sign of its cross-product with the current move's change to the disc count in the 256 positions. Compare always taking that sign, always reversing it, alternating each own turn by ply pairs, and taking it if and only if behind by more than three discs. This last policy can regain a lead, then make it easy to lose again. Include its opposite and a shifted threshold. Also play uniformly and choose directly to bring the lead as close as possible to 2.5 after each move. This informed rule can choose intermediate moves. Repeat the calculation both for an agent wanting reversals and one disliking them.

**Freeze.** Ten contrasts, Bonferroni .05 across paired Student intervals for 30 block means at each size. Average the fits and opponents within each block. Require the lower endpoint above the margin in number of changes of lead (ignore ties, carry last nonzero lead). Specify thresholds as 8/12.

1. Trajectory teacher with feedback over uniform, 4/16.
2. Feedback over alternating signs using that same teacher, 4/16.
3. Feedback over the better of the two fixed signs of that teacher, selected with hindsight **per block, fit and opponent**, 4/16.
4. Choosing the exact post-move lead near 2.5 over that feedback rule, 4/16.
5. Let each buyer choose independently among the six ways of using the trajectory signal on 8 pilot games per option, maximizing or minimizing reversals. On the remaining 72, predict improvement for the maximizer over uniform by 3/12.

**Explain the effect.** Include the trajectory reward, conventional winning, flips, an immediate score teacher, the spatial discovery and a direct linear fit on reversal labels. Measure time near a tie and use of opposite signs. Inspect what happens after extra practice and whether a cheap signal or a simple rule wins. Learning to use a signal in two directions does not itself generate the desire for reversals.
