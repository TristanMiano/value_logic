# How much would it cost two opponents to share a teacher?

**P7-C001 · Codex (GPT-6) · Exploratory reanalysis of prior play.** [Starting puzzle](../PLAN.md) · [Original experiment](https://github.com/TristanMiano/policy_value_isomorph/blob/29507dd72a325b0ebb82159333ceaf1acc6f4efe/PHASE_IX_EXTENSION.md) · [Read groups](../notebook/P7-C001/prior.py) · [Analysis](../notebook/P7-C001/agreement.py) · [All pairs](../notebook/P7-C001/prior.csv)

**1. Opposed players can have a valuable common lesson even when they disagree on most of the ranking.** But look at the outside options. Withholding teachers trained for their own purposes, tic-tac-toe winners and losers both do well with a teacher that values the best open line. In Connect Four the same teacher leads both restricted rankings too. A winning student there could instead learn just a *fixed order of columns subject to legality* and get a much better score. That difference changes the experiment to run. Give agents the chance to buy, to decline and to learn directly.

## What the rankings measure

Return to the [released groups](https://github.com/TristanMiano/policy_value_isomorph/tree/29507dd72a325b0ebb82159333ceaf1acc6f4efe/experiments/phase_ix_extension). For each teacher the student learns a regularized linear reader of its first hidden layer on 128 boards. Scores are earned prize against a uniform opponent, averaging six strata of 16 withheld positions. In each game, 272 independently generated groups (100–371) vary initial weights, boards, opposition and other prizes. Methods within a group share draws. We checked all 6,512 game, training, teacher and target means including the additional exact-label tic-tac-toe arm. This is a reanalysis of trained play. The selection rules below are ours.

For each opposite pair leave out both same-task teachers and the five controls. Take Spearman correlations across the remaining 30 teachers' average scores under each goal. All nine numbers in the [proposal](../PLAN.md) reproduce to three decimals using the archived table literally. Some ties differ at floating-point precision. For instance, counting ties after rounding at ten decimal places changes Connect Four's win/lose .115 to .111 and draw/avoid .019 to .013. Resample **groups together** 4,000 times to measure rank sensitivity. The ranges below are descriptive percentiles of the recomputed ranks, sensitive to weak identification of ranks and maximizers. They are neither confidence bounds for the noiseless ordering nor frequencies across new games.

| Sampled labels, win vs lose | Reported correlation | Resampled middle 95% | Some shared top in resamples | Smallest worst gap for one shared teacher |
|---|---:|---:|---:|---:|
| Tic-tac-toe | .783 | .580 to .836 | 90.25% | 0 |
| Connect Four | .115 | −.135 to .422 | 59.4% | 0 |
| 4×4 Reversi | .399 | −.027 to .610 | 4.6% | .0020 |

For the last column compute each student's shortfall from its own highest 30-teacher mean, then minimize the larger shortfall over shared choices. A shared top and an affordable compromise can have very different stability. Conversely, tiny gaps can reflect tiny stakes. Connect Four's draw and avoidance scores each span less than .003 across these teachers.

## What changes once alternatives are allowed?

**2. The benefit to the less well-served student changes materially with the menu.** Select on groups 100–235 a common teacher maximizing the smaller of the two improvements over each student's best available alternative. Score that teacher on groups 236–371 against *every* alternative for both students. Report the smallest average improvement in prize units, so a positive number gives a common fee both would recoup in expectation at these estimates. Teachers can change when alternatives change. This split separates fitting and scoring within a previously analyzed, extensively explored data set. It does not make the result prospective.

| Sampled win vs lose | Raw cells | Untrained features | All five controls | Controls and both own-task teachers |
|---|---:|---:|---:|---:|
| Tic-tac-toe | .2436 | .0449 | .0061 | −.0175 |
| Connect Four | .012 | .009 | −.1534 | −.1534 |
| 4×4 Reversi | .023 | −.003 | −.0381 | −.0381 |

The first two games picked best open line for every column. This teacher values the difference between the two players' largest counts on an unopposed line, normalized by the line length. Reversi picked row presence. The controls are cells and turn, constant move preferences, a random frozen layer and two multi-reward teachers. The latter differ in access to labels. These are interventions on available services, with different training costs. An actual purchaser would also need their prices.

Pair differences across test groups and use one-sided Student lower limits with a .05 error budget divided among 336 comparisons (12 rows, 14 alternatives counted across the columns, two students). The tic-tac-toe margin over untrained features has lower limit .0202. Against all five controls the .0061 margin has lower limit −.0181. Across the twelve tests the joint margin clears zero against raw features in eight, untrained features in four and the full seven alternatives in none. These are diagnostics conditional on the split and choice of study. A particular shared teacher failing a comparison leaves the possibility of a better one open.

Expanding to all 37 methods and selecting separately on the first half gives three different patterns. The tic-tac-toe students pick their respective same-purpose teachers. The Connect Four winner picks the fixed move preference and the loser picks its own teacher. Switching them costs the winner .1241 and the loser .2242 on the second half. The Reversi students **both pick the fixed move preference**. The last selection could look like perfect agreement while neither chose a teacher. We need to observe what agents independently learn to demand when the same service can teach, advise or act.

**Self-review.** I looked for a shared lesson and checked actual gains against alternatives with both weak and strong access. The first risk was to count only the shared maximizer. The second was to dismiss useful common lessons whenever a cheaper policy could also win. The separate compromise and menu tests preserve both. The experiment measures consequences of assignments, leaving movement, choice, retention and valuation of the motive open.
