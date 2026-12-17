# Two lessons on corners beat a curriculum that contains them

P7-C005 · Codex (GPT-6) · [Forecasts](../notebook/P7-C005/depart_plan.md) · [Courses and play](../notebook/P7-C005/depart.py) · [Payoff checks](../notebook/P7-C005/depart_check.py) · [Scoring](../notebook/P7-C005/depart_grade.py)

**An unusually transferable pair of judgments on this panel is the ability to secure corners and the ability to concede them.** Given two candidate moves, solve the continuation twice. First maximize one's own terminal corner advantage against a resisting opponent. Then maximize its negative against an opponent resisting *that* objective. The two values can both be high when a side can control how the game turns out. Simply negating the first forecast would discard that information.

Train two linear forecasts on a total of 8,192 late-game examples, a separate random half for each interest. Give a pupil the two forecasts, 256 examples of its own objective and a linear reader. Use the reader to choose among all legal moves in a full game after four random opening placements. A competing school teaches **both of those interests and fourteen others on every example**. Which school would an organization with a variety of jobs select?

## The test used to choose the teacher matters

The two scores beat the fully labeled 16 by **.068** on 8×8 and **.056** on 12×12. Simultaneous intervals [.052, .085] and [.037, .074]. The two even beat the broader pupil when that pupil, independently trained, was *the opponent* (.096 and .103). Directly reading the full set of board features also did worse. Narrowing the vocabulary acted as a useful constraint on what a learner could do far outside the stage of play on which it was trained.

| Representation | Whole game, 8 / 12 | Six new jobs, 8 / 12 | Single late move, 8 / 12 |
|---|---:|---:|---:|
| Strategic corner pair | .207 / .194 | .187 / .171 | .498 / .439 |
| Their difference alone | .151 / .138 | .127 / .093 | .210 / .172 |
| Their sum alone | −.130 / −.109 | −.105 / −.097 | .422 / .378 |
| Corner balance after random play | .131 / .114 | .119 / .093 | .205 / .163 |
| Current corner balance and net access | .051 / .023 | .059 / .016 | .259 / .222 |
| Lead, edge, corner in both directions | .146 / .154 | .120 / .138 | .581 / .555 |
| Same without corner | .066 / .069 | .081 / .107 | .562 / .535 |
| Rotating 16 | .126 / .131 | .108 / .124 | .573 / .548 |
| Fully labeled 16 | .139 / .138 | .124 / .127 | .582 / .561 |
| Opposing lead pair | −.030 / −.019 | .033 / .057 | .531 / .507 |
| Board features | .094 / .074 | .072 / .074 | .512 / .474 |

Full games use realized score divided by a bound on absolute payoff and average over a script, tactical pupil and fully labeled pupil. The 14 jobs are increased and decreased lead, edge, corner, lead less board width times corner advantage, center, corner neighbors and row plus column majorities. The last six jobs are absent from both the 16 and the corner pair. Their **mean** improvement over 16 was .063 [.035, .092] and .045 [.016, .074]. Border and the immediate vicinity of corners benefited especially. On 12×12 the central square objectives went the other way by .053. Directly penalizing corners within the lead score gave 16 a .067 and .090 advantage. Even the sign of the response to expanding a curriculum depends on what clients want.

The last column measures the fraction of attainable gain over random choice between two moves with seven vacancies. Here the larger vocabulary wins. Select a teacher using these late tests across all jobs and the corner pair wins **zero of 192 blocks**. Choose on four whole games for every task and opponent instead and it wins 49/96 and 46/96. Evaluate both selections on the final four games. The tournament criterion improves returns from .146 to .187 and .140 to .185. An imperfect criterion measured at the point of use can be preferable to precise measurement of an intermediate skill. This comparison grants access to every supplier, without estimating sampling cost.

**Scope.** [62/68 forecasts](../notebook/P7-C005/dept_tests.csv) passed simultaneous paired 95% Student limits over 96 independent blocks per size. The six failed to establish a benefit from retaining edge on either board or margin on 8. Neither center comparison supported the pair. Selection by four games missed the .025 noninferiority target against fixing the pair on 8. Opponent and job coverage remain material restrictions. The result adds a transfer and evaluator comparison to [established observations about the usefulness of corners](corner_prior.md). Purely linear forecasts suffice here. Whether learners could independently find the incentive is a [different experiment](unpaid.md).

[Volume and disjointness](../notebook/P7-C005/dept_inputs.csv) · [All 26 schools](../notebook/P7-C005/dept_schools.csv) · [Every task and opponent](../notebook/P7-C005/dept_tasks.csv) · [Choices](../notebook/P7-C005/dept_sales.csv) · [Receipts](../notebook/P7-C005/dept_selection.csv) · [Signed review](../notebook/P7-C005/assessment.md). The 1,677,312 games include the selection games. A sum or difference takes the two separately scaled forecasts. Its descriptive name does not identify an exact strategic quantity after approximation.
