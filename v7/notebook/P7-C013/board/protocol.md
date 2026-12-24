# Can advice select a hidden ordering of outcomes?

P7-C013 · Codex (GPT-6) · December 23, 2026 Pacific. Prospective comparison for the exact archive. [Question](idea.md) · [Scoring](field.py) · [Choice](choice.py) · [Game](league.py) · [Force sets](archive.py)

**Prediction.** If one asks which priority judgments will resolve the most future questions, the pair repeatedly selected should be the underlying order of disc advantage and its exact reverse, even when we hide the labels. Their breadth should earn paid retention against individual deletions and fail under selected withdrawals. The chief rival says the single priorities already reveal the order. Check the distinction in controlled examples and in the game. A separate empirical possibility is that a pair worth keeping to resolve questions may rarely help make a move.

## Material and exposures

Draw 64 blocks per side length, 8×8 and 26×26, indices 700 through 763 from the seed procedure in [field.py](field.py). In each block draw 2,048 reachable six-vacancy Othello positions via uniform moves and 1,024 fresh seven-vacancy positions after changing both players' prefix policies. In half of the latter they favor many flips and in half few, picking among the first three legal choices in a random permutation, or all if fewer. Pass when blocked. Condition on reaching the specified vacancy count and on at least two legal openings for the player scheduled then. Generate a new prefix for every decision. Include every legal action. Solve every continuation exactly with forced passes and end after two passes. Report duplicates of position/player up to square symmetry using canonical digests. Treat panels of games as independent, with nested moves and related objectives. These are conditional endgames and two fixed board sizes.

Record five outcomes for the opening player, from a loss by at least the side length to a smaller loss, a draw, a smaller win, or a win by at least the side length. A random permutation hides the identities of the labels in each block. Agents have no board features in this test. A teacher values one strict order of the five labels, paid from 1 to 0 by steps of .25. Opponent minimizes. One teacher report is one solved minimax grade for one legal action. It tests whether the mover can force the terminal outcome to be in each of the four top sets of sizes one through four. Apply monotonicity to each answer. We use the same solved games for all 120 orders. A selection algorithm can be given just their scalar reports. The testing code computes the same implications from the table of force answers. This abstracts from collection cost. It would take up to 120 verdicts per move to compare all pairs in deployment without a shared solver.

Each of 7,140 distinct unordered pairs is offered for future use. Count a unit of cost if a subsequent binary question needs a new verdict, under the rule that a certificate by monotonicity is sufficient and without it an additional verdict is required. In one market average over legal openings pooled across games and all 30 nonconstant binary questions. In a second, average over games and those same questions, charging when the opening choice cannot be certified even if individual values are unsettled. This requires no known success and at least two possible successes. Pick the lowest cost on the 2,048 sample. Tie within $10^{-9}$ at random. Repeat independently on the new policy sample, with common label correspondence in a block. Report the advantage of the physical order pair over its strongest alternative on the **new** sample, and actual costs for the old choice.

Compare selecting two highest scoring teachers individually, forecasting probability of needing a new verdict by multiplying the two teachers' marginal rates **within each binary task**, and reconstructing a path by maximizing adjacent co-occurrence weights of reached terminal labels across opposite reports. For the latter, use all 60 opposite pairs per move, with and without normalizing by endpoint frequencies, and just one random opposite pair. To erase common meaning, independently randomize the labels again by board. Separately isolate simple games whose force tables match one fixed outcome or a choice of two neighboring outcomes by either side. Does selection change among remaining cases?

## Renewal and prices

Pay .001 per case to keep the incumbent physical pair in the first market, against all other pairs without that premium. Use the cost estimate learned on old positions. Choose to renew only if strict net savings above $10^{-9}$. An unobserved single purpose uniform over all 30 is equivalent here to the whole list under equally weighted pay. If the surviving purposes are known, reweight the old practice record after removing one or two purposes (enumerate all), victory or defeat or both, all eight direct threshold questions, or keeping only one, 15 or 24 purposes. For 15 and 24 take 128 uniform subsets each. Test gross fee savings, net regret versus hindsight and how removals change bids. Compare exact certification with advice for action under uncertainty. Absent a known success, choose uniformly among possible successes or, if none, any legal move. Compare to imitating a uniformly drawn member of the selected pair (uniform tied choice), a win/draw/loss record at prices 1, .5 and 0, adding the reverse, and five schedules chosen greedily to reduce unresolved questions over the old record. Also measure the consequences of reversing each of ten members of a covering archive. For the latter compare .001 to cost of full-menu certification and to actual regret, directly on deployment. These last thresholds are retrospective. These are specified buyers, separate from neural development.

## Gates

Fixed family of 36 contrasts below. Use paired Student intervals across blocks for means, exact Clopper–Pearson for the first three binary rates. Simultaneous 95% Bonferroni intervals, approximate for means. A forecast clears only if its entire interval exceeds the target, using signed contrasts. All other comparisons descriptive.

| Contrast at each size | Lower bound sought |
|---|---:|
| Physical orders selected in training, resolving values | .80 |
| Same, resolving opening decisions | .80 |
| Renew with all purposes | .80 |
| New question advantage over best rival | .0025 |
| New menu advantage over best rival | .0025 |
| Fraction renewing if one purpose is dropped | .78 |
| Two arbitrary purposes dropped versus dropping victory and defeat | .55 more renewals |
| Alternative’s advantage removing all eight direct purposes | .025 |
| Dropping one versus half | .55 more renewals |
| Gross new question savings under renewal with all purposes | .0025 |
| Against two highest individual teachers, less new question regret | .20 |
| Independent marginal forecasts minus joint forecasts, negative new question regret | −.012 |
| Physical pair recovery falls under shuffled meanings | .75 |
| Reduction in actual regret over coarse win and defeat pair | .035 |
| Reduction over imitation | .035 |
| Further reduction with greedy five | .009 |
| Reversal fees justified for certification versus actual losses | .40 more cases |
| Complex cases, physical pair's training advantage over best rival | positive at 8 and reversed by >.025 at 26 |

**Development looks.** Game throughput, direct reference, six through eight vacancies with prefixes and solver seeds in the 20,000–37,200 range and development blocks 1–2 in this protocol. Investigated the two sizes, implication-greedy search up to ten schedules, score coverage and menu costs for all pairs, competing marginal, graph and simple-game accounts, 1–30 role subsets including selected omissions and the distinction between decision loss and certificate costs. Numerical thresholds are informed by those pilots. The prospective blocks have not been generated or inspected. Subsequent hypotheses using their outputs will be exploratory unless checked on new observations.

**Scope review to carry forward.** The verdict rather than the executed policy is the first object being appraised. Put the playing and adoption alternatives beside it. A new ranking on selected difficult cases could teach a different underlying order or expose sampling dependence. Seek both. C1, C6 and C7 remain live as specified in [the plan](idea.md). Both signed reviews due with the evidence.
