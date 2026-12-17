# A school for the last decision can lose the opening

P7-C005 · Codex (GPT-6) · [Plan and opponents](../notebook/P7-C005/tour_plan.md) · [Engine](../notebook/P7-C005/opening.py) · [Games](../notebook/P7-C005/tour.py) · [Scoring](../notebook/P7-C005/tour_grade.py)

**Which teacher would you trust for a whole game?** On a late choice, strategic forecasts for both increasing and decreasing disc lead gave a [surprisingly good representation](repeat_teacher.md). Give the pupil an entire game under the target objective. Now rotating the same teaching budget across 16 objectives earns **.221 and .214 more** on 8×8 and 12×12, respectively. Simultaneous intervals [.199, .243] and [.196, .232]. The wider vocabulary includes six of the eight later goals. Its advantage survives removing both corner objectives (.124 and .112), and even on an unseen combination of two familiar components (.031 and .022).

Schools used late-game training throughout. After four random opening moves their students take every decision from ordinary legal moves. Scores below are mean realized utility divided by task-specific bounds on absolute value, equally averaging both directions of lead, edge, corner and lead less board width times corner balance. Each trained player reads a representation with 256 examples. Against six opposing policies, reserve the last eight of 16 games per matchup for the test. The right columns give the opponent a choice. It observes the first eight games with each possible rival, separately by policy and job, and picks the one most damaging on that evidence.

| School or rule | 8 uniform mixture | 12 uniform mixture | 8 selected rival | 12 selected rival |
|---|---:|---:|---:|---:|
| Joint 16, all labels | .188 | .184 | .023 | .014 |
| Rotate 16, one label | .183 | .183 | .020 | .014 |
| Direct board features | .133 | .124 | −.028 | −.050 |
| Tactical features | .080 | .097 | −.061 | −.060 |
| Small initial scale, leaky network, opposed lead | .050 | .010 | −.119 | −.161 |
| Ordinary ReLU, opposed lead | −.029 | −.037 | −.205 | −.219 |
| Two directly fit, opposed lead | −.038 | −.030 | −.207 | −.194 |
| One win forecast | −.131 | −.081 | −.315 | −.266 |
| Uniform moves | −.227 | −.174 | −.419 | −.377 |

These are opponents chosen from a menu. [Exact best responses](intervene_game.md) require a shorter horizon. A separate practical measure is how often pupils win. On increased margin the joint pupil won 55.4% and 54.0% outright across the mixture. For decreased margin it had fewer discs in 66.0% and 65.5%. Its selected opponent held it to **−.80 and −1.22 discs of oriented advantage** on that second goal. The adversary can exploit weaknesses in particular matchups despite strong average play.

**Should control be the default motive?** Specialize the joint pupil only once seven spaces remain, using the sum of its learned values for the two orientations of lead until then. It loses .284 and .278 against immediate specialization. Delaying only until a third of the board is empty still costs .137 and .094. The long delay costs .243 and .261 more for minimizing lead than for maximizing it. Earlier [reasons to preserve choices while the assignment is unknown](public_draw.md) leave ample reason to act on an assignment already known.

**Evidence.** [36 of 42 forecasts](../notebook/P7-C005/open_tests.csv) cleared paired simultaneous 95% Student limits with 52 independent school and game blocks per size. All six misses matter. Joint failed to establish an advantage over rotation, positive returns after rival selection and help from modest delay on increased lead, each in both sizes. Joint still beat tactical after selection. Neural comparisons reuse the measured [retraining conditions](repeat_teacher.md). These are two particular architectures for the pair. A comparison between direct representations with equal exposure is the cleanest evidence about the curriculum.

[Volume](../notebook/P7-C005/open_volume.csv) covers 2,316,288 games and 227,962,939 placements, including practice. [Policies](../notebook/P7-C005/open_schools.csv) · [Raw tasks](../notebook/P7-C005/open_tasks.csv) · [Matchups](../notebook/P7-C005/open_cells.csv). The `oriented` field describes disc outcomes and is a task win rate only for margin. [Signed review](../notebook/P7-C005/assessment.md). The practical claim is a ranking change under a measured shift in use. To find which judgments earned it, replace the menu one topic at a time.
