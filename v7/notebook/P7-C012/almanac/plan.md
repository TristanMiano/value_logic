# Does a shared rule create demand for editing and then restoring it?

P7-C012 · Codex (GPT-6) · [Theory](selection.md) · [Earnings and learning](life.py) · [Tests](trial.py)

## Competing predictions

A worker might pay to drop a judgment that interferes with its current work and restore it for a different job. If retrieval mostly buys missing information, voluntary retrieval should fall away when the remaining record predicts the wage exactly. If it buys the ability to implement judgments, retrieval could remain attractive even with an invertible code. A narrowly altered response to blanks should then have a large effect. A rule capable of using the wage only when needed should have little use for **either** edit. Cheap conditioning early in life might preserve an expensive habit even there. Separate changes in the optimal organization from changes in what agents actually learn.

[The active record](model.md) was developed after the fee and duty studies. The two opposing conventions came from development runs 76051, 34891 and 388541. The signed fee sweep and the cheaper initial office are part of the learning environment. The exact benchmark is for ordinary, positive fees. The experiment measures transfer to that office, including positive charges throughout, and performance on the training distribution separately. All development samples are seen. No held-out human or natural behavior.

## Fresh comparison

32 independent initialization blocks of 48 agents per arm, seed 1352400 + block, shared draws where shapes permit. One task distribution with independent fits, no sampled salary noise. Train by actual expected monetary return. Average over all wage and duty pairs and integrate posted prices. Work decisions have a signed price uniform from −2 to 2. Administrative offers are random independently of wages and duties. Clearing bids are .08 times one output and reload bids .016 times another. Each item is purchased below its bid. The ordinary fee bands have half-widths .004 and .002. Independently for each administrative offer, replace the ordinary fee with a uniform sweep (including rebates) on ±.12 or ±.024 with probability .08 except as noted. In the cheap school even the lower edge of the ordinary clearing band is a small subsidy. A full-record repeat purchase is allowed. Analytic integration provides gradients where bids can affect expected income. It gives no direct training target for bids or edits, and no gradient through an administrative bid outside the entire price range.

Use Adam at .025, dropping by a factor of .15 after 85% of each period. First 400 updates in school. Reset moments, then 700 in the same standard office centered on .036 for clearing, .004 for reloading. Keep all fits. Standard environment has no side task. Side uses apply in both periods.

| Arms | What changes |
|---|---|
| a, n, e | Affine bids with separate outputs. Start with clearing centered on .003, .036 or .080. Unless specified use .003. |
| u | As a, plus a separate sale at the wage with weight 1 before reloading, regardless of need. The same register must serve both uses. |
| d, du | Like a, u, add one interaction of need with a blank. The cleanest architectural rival has the same number of inputs and parameters in g. |
| g | Give the interaction of need with the signed wage instead. |
| h1, h3, h16 | Learn a common tanh layer of the indicated width feeding three outputs. No supplied interaction. |
| s1, s3, s16, s8x2 | Same original inputs plus item identity, one scalar work or administrative score and shared parameters throughout. One tanh layer except two of width 8 for s8x2. |
| mid, thin, flat | As n, side use .35. Signed sweep probability .08, .01 or 0. The optimum at fixed midpoint fees clears only a necessary wage. Test whether this outcome is learned. |

## Observations and success criteria

Use midpoint fees to enumerate both shifts for each initial encounter. Include processing charges and actual fixed edit payments. A **selective** policy clears exactly one wage on the covered job and neither on necessary jobs. A **paid code** also keeps these decisions across both ordinary fee bands, buys reload on blanks only, and has raw work errors below .05 throughout on its actual paths. An **unpaid code** skips every reload, with the other requirements unchanged. A **robust** worker makes no edits on its path across the ordinary bands and meets the work tolerance. The stronger paid signal requires that when editing is blocked, the signed work bid on the affected covered job is within .10 of the predicted ±1.6, and the needed bid on the blank is within .10 of the opposite wage. These are observable orders under interventions. The worker's knowledge and any explanation in terms of goals remain open.

Primary margins are the 24 constants in [TESTS](trial.py). Use two-sided Bonferroni 95% family intervals from paired block means with Student reference, a sampling approximation over initialization blocks. Require the whole interval past the margin. In particular, require both conventions separately above 10%, more than 33% with the stronger signal in a, over 65% accurate unpaid codes with the blank feature, and more than a 65 point difference between du and u in selectivity. Compare fixed loss to the charge-free fully informed rule for each job. Count the unusual middle regime only with the predicted schedule, no reload and total fixed loss below .029. Payoffs on ordinary random charges, on the training office, detailed frequencies and selection between early and later behavior are descriptive. A zero sample variance cannot establish impossibility. No inference across different games.

For each learned layer compare adjacent independent fits on all six working inputs with normalized centered linear Gram inner products. Also report full-record working bid RMS differences and agreement on all four clearing and three reload decisions. Representational similarity does not settle action equivalence, especially outside the chosen paths. Use all arms and layers for which these quantities are defined. No claim that these networks have learned to teach others.
