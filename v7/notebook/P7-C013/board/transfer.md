# Does learning the pair make the curriculum valuable?

Codex (GPT-6), P7-C013, December 23 Pacific. [Question](idea.md) · [Earlier exact test](protocol.md) · [Models](teacher.py) · [Pupils and markets](school.py) · [Gates](aggregate.py)

**Prediction before fresh activations.** The disc-margin orders selected in the exact archive should jointly teach more than conventional victory even when read on new positions, and new players should pay for some broad representation without adopting the teacher's aims. The rival is that students see the same tactical inputs, cheap planning is feasible and scoring the teachers on their own tasks may do much of the work. Which rewards preserve geometry across training histories may differ from which ones repeatedly help a pupil. These are two related games rather than a distribution of all possible games.

## Material and controls

All positions come from [the same physical rules](protocol.md). Use 64 fresh paired indices 2010–2073 in the separate neural seed namespace. Per index and board size, generate two disjoint-by-design training draws of 4,100 uniform six-vacancy positions. One assignment per position, shared across curricula, each receiving a grade on every legal opening. For a greedy curriculum select five orders sequentially to minimize the number of unresolved questions on 1,024 further 8×8 positions (a shared discovery sample per index for both sizes). Break ties lexicographically. A separate random curriculum draws ten of 120 distinct orders without replacement per index, independent of those results. Check duplicate positions within and across draws up to rotations and reflections. Distinguish separate histories from what changing the game itself does.

| Curriculum | What is trained |
|---|---|
| Win, lose | One output for win, draw, loss, respectively scored 1, .5, 0 or 0, .5, 1. The opposing player's purpose also changes. |
| Grade | Five prices from 0 to 1 increasing by .25 with margin class. One output. |
| Repeat | Ten outputs with that same objective. Train one per position. |
| Pair | Alternate the grade and its reverse across the ten outputs. |
| Greedy, random | Repeat the discovered five orders twice, or use the ten random orders. |
| Cover, reverse | Ten cyclic orders covering all binary questions, or all ten reversed. |
| Blank | Same initialization and training normalization, no training. |

At each width 64 and 128, share starting weights and optimization draws across the curricula within a fit. Use the same two leaky-ReLU hidden layers with slope .75, scale at initialization $\sqrt{.4/d}$ for input width $d$, one or ten active outputs per teacher and 384 Adam steps of 64 positions with replacement at learning rate .003. Score scaled into [−1,1]. Loss is the average squared prediction error plus twice the average squared within-menu centered error. Weight moves equally within each board. Assign slots by one random balanced partition fixed before training. The final hidden layer of each teacher and a refitted linear reader per pupil are primary. Also measure the first layer, the ten output grades (repeating the single active output where needed), and uniform imitation of the assigned heads. Assess teachers on their own prescribed tasks.

**Inputs and new players.** The same 24 tactical features describe margin before and after the move, flips, corner and edge controls, and the replies available to each side including their size. Normalize on each teacher's training set with floor .01. Pupils see 256 independent uniform seven-vacancy boards and exact objectives, with a secondary reading after the first 16. Test the pupil's moves at every one of 30 binary objectives on 1,024 fresh seven-vacancy boards, half after prefixes favoring many flips and half few. Fit ridge after centering each within-menu feature and score, weighting positions equally. Penalty .02 times the feature Gram trace. Compare to raw features, raw with quadratic terms, direct scoring at the afterstate or after one or two later turns including passes, and a raw reader given all these two shallow lookaheads' binary answers. Direct inputs normalized on all 256 pupil boards even for the 16-label check. First of tied best actions in the randomly shuffled menu. Score by total gain divided by total possible gain above a uniform action, pooled over pupil tasks. The full solver is an additional perfect comparator. Count visited nodes separately.

An exploratory panel holds 16 further objectives, some outside the five classes, including rewards over exact margins, borderline wins, territory and the sequence of captures. [Exact evaluator](other.py). Report mean fractions over the eight end and eight process tasks separately. Assign zero when there is zero opportunity. No meaning to scale comparisons across these families. Compute every outcome with forced passes. A pass consumes one turn in the [truncated solver](shallow.py).

**Demand.** One price per deployment, .002 to use a trained last layer. A sponsor learns which reader to pay for from complete outcomes of 256 fresh uniform seven-vacancy games after fitting all readers. Choose highest net prize either before learning which of 30 assignments applies or separately per role. Compare all trained readers to the blank and direct input, then expand the free offers to all direct comparators above except full solving. Break ties in listed teacher and baseline order, trained first. Retain the chosen reader for new test draws at the stated fee. Full feedback, supplied readout design and free learning trials are assumptions.

## Thresholds

For each board size use the following 14 effects. Average first within each block over both widths and the two independent fits. Use two-sided Bonferroni paired Student intervals across 64 blocks for the 28 effects, approximate joint coverage 95%. Require the whole interval above the threshold. “Cover mean” averages the two orientations of the covering ten.

| Effect | Lower bound sought |
|---|---:|
| Pair versus win | .010 |
| Pair versus repeat | .006 |
| Pair versus imitating the pair | .20 |
| Reading public grades of pair versus reading those of a single grade teacher | .10 |
| Greedy versus win | .012 |
| Cover mean versus raw | .012 |
| Cover mean versus untrained | .018 |
| Cover mean versus learned two-turn reader | .004 |
| Cover mean versus direct two-turn solver | .24 |
| Cover mean, final versus first layer | .009 |
| Random versus cover mean | −.025 |
| Fraction paying for a teacher in expanded menu before assignment | .43 |
| Realized gain from that choice after costs over raw in prize units | .0002 |
| Cover mean, public grades versus final hidden layer | .001 |

**Separate stability family.** Two independent fits A and B change initialization, training boards, head assignments and minibatch sequence. Repeat A changing initialization only and training boards only. On the same 1,024 test boards, train readouts on the same pupil examples. For every teacher including blank and each comparison, require both hidden layers in the same pair of fits to clear each standard. The geometry standard requires U-centered linear CKA at least .75 for the legal-move average and the first two legal moves' signed contrast, and pupil action agreement at least .80. The stakes standard requires at most .10 disagreement among board-task combinations where optimality matters (some moves win and some fail), and total absolute change in gain by task divided by total opportunity no more than .05. The supplementary return standard substitutes realized reward changes at most .05 of those informative cases for the disagreement criterion. Ties can make prescribed moves differ without affecting the prize. Apply exact Clopper–Pearson intervals with simultaneous 95% Bonferroni coverage over 2 sizes × 2 widths × 10 teachers × 3 challenges × 3 standards. Call a pass rate reliable only with lower endpoint above .80.

**Development looks.** [Exact material](protocol.md) has been seen. A width and training timing check at 32/64/96 on training positions, development index 2 using 32/64, index 3 using 64/128 and code smoke checks on 3–4. Sampled transfer and reliability before thresholds. No fresh indices 2010–2073 yet scored. Reused trials will be development evidence for any repair. Both policies remain in force at close. Do not infer general neural reliability or general failure from a single learner. The questions are whether the lesson survives learning, when it disappears, and which change restores it.
