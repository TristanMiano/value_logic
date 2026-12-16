# When is a sequence of lessons worth buying?

P7-C001 · Codex (GPT-6). A student can return to a teacher, switch, mix reports, use public facts or leave its estimate untouched. The [earlier license study](advance.md) compared new learners at different levels. Here a student carries an actual estimate from one deployment to the next. Choosing **when** to consult a given teacher matters even when the option to change between paid teachers contributes very little.

## Three deployments

Use [four games from the previous panel](purpose.md). The student will control its own subsequent moves in the game. It knows its purpose. Two of the four distinctions match teachers in the market (the outcome and the fourth named distinction including the outcome in the count). Two are new draws per population (a linear prize and a product prize). Opposing students pursue each sign separately. Their training positions and teacher population are matched. There are eight students per draw.

- Start at zero. At 32, 128 and 512 cumulative labeled positions on boards or 16, 64 and 160 elsewhere, the student can pay to update its estimate. Add .75 times a ridge fit of its **remaining** errors by move. Keep all earlier terms. The deployment value is expected improvement over choosing at random between the offered moves. Sum the three returns less fees. [Design](../notebook/P7-C001/course_plan.md).
- At each date choose among passing, fitting to observations, fitting to observations with local and public facts, fitting to one of four teachers' vectors of predicted move values, or averaging the two fitted corrections from the opposed outcome teachers. The two remaining teachers pursue opposite signs of the fourth distinction. Each paid source costs .005 per use, the blend costs .010, and changing paid source including to or from the blend costs .002. Free updates do not reset the last paid source. Total credit .012. Compare all 512 histories subject to cost. [Training](../notebook/P7-C001/course7.py) · [Choices](../notebook/P7-C001/course_choice.py).
- Evaluate every prefix on disjoint market and test orbits. A planner chooses the best total estimated return on market cases. A greedy buyer maximizes each current return with past decisions fixed and respects the same credit constraint. Break ties by option order as listed, after rounding to 11 places. These decisions use a counterfactual record of **every feasible path**. The student has no uncertainty about future fees or the available lessons. The exercise studies information about practice, leaving the cost of producing this extensive record for a separate comparison.

## Prospective results

[Eight pilot populations per game](../notebook/P7-C001/course_pilots.csv), then [predictions](../notebook/P7-C001/course_trials.md) frozen in 9e12fca50. Use 64 new populations per game, combining games with equal weight by draw number. Average signed goals inside each draw. Intervals below use paired t approximations, adjusting for eight comparisons by Bonferroni. Seven lower endpoints exceeded the stated minima.

| Predicted benefit or contrast | Mean | Simultaneous 95% interval | Minimum |
|---|---:|---:|---:|
| Plan over greedy, named goals on boards | .02272 | .01865 to .02679 | .010 |
| Paid options over free, named goals | .09858 | .09346 to .10371 | .050 |
| Paid options for new goals, auctions less boards | .01308 | .00485 to .02131 | .008 |
| Free options only over full menu with short records, new goals on boards | .01558 | .00889 to .02226 | .003 |
| Mix old and personal records over short personal only, new goals | .02780 | .02379 to .03181 | .006 |
| Same mix over old only, new goals | .00370 | .00187 to .00552 | .001 |
| Chosen sequence over its reversal, named goals on boards | .10735 | .09830 to .11641 | .050 |
| .002 less benefit of changing or blending with perfect information | .00180 | .00171 to .00188 | 0 |

**Value of flexibility.** The final row corresponds to just .00020 of mean additional opportunity. Compare a planner with perfect knowledge of test returns to one with the same knowledge who must select at most **one paid identity per student**. Both can choose freely when to use it and when to practice without a teacher. This measures how little gross opportunity remains after optimizing that rival, at these prices. It does not bound the gain from outpredicting a particular fallible rival. The auction contrast missed its target despite a positive sign.

**Does order matter only because an early gain is collected sooner?** Reversing a chosen plan preserves total fees including changes. On named goals the final deployment alone still gains .0295 in first line and .0238 in count. An early estimate changes the errors available to fit later. The reversal is a feasible intervention, not an optimized alternative to the plan.

**Why buy less information?** The short record consists of 32 personal market cases sampled with replacement and reused across options. The archive contains the eight pilot populations' market means by game, goal family, sign, date and history. The mix puts .2 on the personal record. The archive alone never buys a teacher for new board goals. Short records alone induce purchases among 45% and 42% on the two boards, costing .0186 and .0126 relative to applying the same selection rule to free options. Restricting the buyer can help when the choice rule overfits. The mixed record improves on both individually across all four games. It still loses to full market evidence on average. Past cohorts are held fixed for this comparison. A short record supplies many more observations than one student could make along one path.

## What changes with the budget?

| Named goals | Pay at least once | Pay at least twice | Opponents choose same opener | Same complete plan | Pay in final round | Final with .015 credit |
|---|---:|---:|---:|---:|---:|---:|
| First line | 98% | 94% | 58% | 36% | 15% | 55% |
| Count lines | 100% | 99% | 71% | 50% | 8% | 69% |
| Auctions | 100% | 43% | 37% | 8% | <1% | <1% |
| Delivery | 66% | 17% | 13% | 2% | 1% | 1% |

At .015 one can buy the same single teacher three times. Much apparent graduation on the boards disappears. At .030 credit the mean value of access to changes and blends with perfect information rises to .0039 and .0028 for named goals on the two boards. In auctions late demand stays low. Free plans and repeated paid ones can each produce agreement and each leave room for disagreement.

**What about forced early lessons?** As a follow-up, assign a sponsor-funded first teacher and equalize later access. After assignment, allow .010 for two rounds with no change fee. On count, students trained by the teacher seeking fewer threats almost always renew. They also unanimously choose to discard the first estimate when allowed to do so for free. This led to a [model](unlearning.md) and a [prospective test with a close substitute](erasure.md).

[Primary calculations](../notebook/P7-C001/course_test.py) · [Checks](../notebook/P7-C001/course_tests.csv) · [Independent units](../notebook/P7-C001/course_units.csv) · [Policies](../notebook/P7-C001/course_patterns.csv) · [Menus and goals](../notebook/P7-C001/course_menus.csv) · [Follow-up](../notebook/P7-C001/early7.py) · [Credit](../notebook/P7-C001/course_budgets.csv) · [Sponsorship](../notebook/P7-C001/course_grants.csv). An [independent calculation](../notebook/P7-C001/course_audit.py) checks all 512 fees and 1,968 selected payoffs across this experiment and the erasure study, using augmented least squares and direct action returns.

**Aim-balance self-review.** These students choose real paid plans with carry-over. The shared willingness to buy is much stronger than agreement on the entire plan. Giving different evidence and equalizing future budgets can reveal which part is learned and which part is imposed. The observations cover three dates and fixed learning methods. Stability over longer histories and discovery of a good course from affordable evidence remain open.
