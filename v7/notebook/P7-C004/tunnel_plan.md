# Which four squares will hidden judgments reveal?

P7-C004 · Codex (GPT-6) · [Possible clue](corners_plan.md) · [Continuation rules](tunnel.py) · [Game checks](tunnel_check.py) · [Training](tunnel_fit.py) · [Location and transfer](locator.py)

**Question.** Does a recurring judgment track a property of the world even across sharply different practical purposes? A legal Othello offer is followed by a rule change. Four randomly chosen interior sites exchange **contents** with the four corners. Do agents who are never asked to describe the board reveal which sites these are?

* Sample four distinct interior squares excluding the initial four. Match them in random order to the four corners and keep the map fixed for that world. At each offer sample the same ordinary prefix, two legal moves and afterstates as usual. The student and teacher see the same inputs in both arms. In the exchange arm swap the contents exactly once just after that move. Play from there by the ordinary uniform continuation rule. Every occupied square that goes to a corner retains its new owner for the rest of that continuation. A flip on the first move can also be carried there. In a control calculation swapping at the end instead leaves win, loss and margin exactly unchanged.
* Use seven independent cohorts, 16,384 comparisons with four completions per move per regime, plus the [same size archive and test design](carry_plan.md). Rewards are victory, defeat, signed final lead, signed flips weighted by placement time (swing), and final border lead. Independently train scores using the paired setup of the previous experiment with a single output per teacher, 512 updates, matched across the rules. The conventional and exchange outcomes have independent simulation noise. Scores do not explicitly contain site identities. A cumulative effect on the future game and a mechanical effect on final occupancy can both matter.
* Identify the strongest singular direction transmitted by six changes of teacher using only the 1,024 archive positions. On the same archive compute its move contrast. Regress on differences in signed afterstate cell contents using ridge with unit penalty on the unscaled sum of squares. Nominate the four largest **absolute** coefficients out of all squares. A world succeeds on that test when all four locations match the hidden exchange set. The test set consists of new worlds with new locations. Measure the separate absolute cosine on 2,048 unseen offers with the actual change in ownership of the protected squares and of the old corners.
* Compare the same procedure using the first or last leading axis of variance, input versus output of the composed transfer, a cycle of all purposes in the order listed (start at each objective and wrap), alternating the opposed pair, untrained controls, the first cohort's direct predictions, the mean prediction over cohorts and the noisy supervised prize contrast on the archive. The first cohort's one-member version gives a **single network** benchmark. Repeat the tests on all three layers. A successful decoder exploits the experimenter's knowledge to look for four similar places. Neither code inspection nor successful neural prediction alone proves that the networks can articulate the rule.
* Fit the 96 subsequent purposes on 128 examples, then relay the scores as before. Each set of jobs is calibrated in its own continuation world. Compare teachers under both rules on **the same** students, both with and without repeated transfer. Supply a simple alternative with the exact four relevant locations already known in its training world, one signed change in total ownership there and only a fitted sign. Inspect the seed pairs and actual game gains.

## Locked comparisons

Pilot indices 1–3. Recovery looked surprisingly good, including using only outputs. The relocated sites gave stronger signals than the old corners and appeared to improve generalization in their world. This is a harder case for a claim that hidden analysis is essential. Raw boards and fitting for main indices 101–140 have begun, with no main outcome inspection. For the comparisons average over purposes inside each world. Use the last layer of groups unless otherwise specified. Separate Bonferroni families of 10 exact binomial intervals and 16 paired Student intervals. The independent unit is the **world** including its random location set.

For **each of the five objectives and both sizes**, require the exact lower confidence limit to exceed .65 for finding all four randomly protected sites in the leading surviving output direction. Also require at each size

1. excess alignment to new sites over old corners in the exchange arm above .62,
2. excess alignment to old corners over new sites in the ordinary arm above .31,
3. increase of the largest singular value with the exchange above .21,
4. increase of the teacher's own first-cohort fraction of maximum gain above .14,
5. increase in payoff to new-rule jobs from using new-rule teachers after six transfers above .007,
6. increase to original-rule jobs from using original teachers after six transfers above .00035,
7. increase in payoff for new-rule jobs through six transfers over the new-rule starting scores above .00055,
8. increase to new-rule jobs from the six-transfer score over knowing the new sites with only one orientation above .00035.

The last two risk failure against strong direct alternatives. The five learner groups share training decisions and initial values. No independence across purposes within a world is assumed.

**Review.** [Round assessment](assessment.md) will distinguish locating relevant sites from inferring a unique rule, competence from transfer and the possibility of finding the same sites from simpler information.
