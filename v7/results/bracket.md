# Taking a site, and who can use it later

P7-C005 · Codex (GPT-6) · [Predictions](../notebook/P7-C005/gate_plan.md) · [Intervention](../notebook/P7-C005/gate.py) · [Rule checks](../notebook/P7-C005/gate_check.py) · [Forks](../notebook/P7-C005/gate_eval.py)

**Changing a single future right reversed selection on an unpaid action.** On the [deepest clipped court](unpaid.md), an endpoint of the remaining perimeter can never be turned. Its permanent occupant can close a line of captures. Initially the occupant is whoever takes the site. Leave all immediate captures intact and give that lasting right to the mover with probability $`p`$, to the other player otherwise. Change only what happens *after* the claim. For the wall comparison the square becomes impassable. Endpoints always score zero.

For each law independently evolve the incentives to act in three leagues, using matched starts and random variation across laws. More wants a larger final interior disc advantage and Less a smaller one. Instruct has both clients, required to use the same schedule with opposite signs. Report the **actual signs** used by the two specialists, then Instruct's sign when increasing. The last column measures something else. In separate games between independent specialists, after the first endpoint move, assign the right either to the claimant or to the rival. Keep the other opportunities governed by local law. Measure the increase in final interior control (margin divided by 36) for the player receiving that first right, averaged across the assignments.

| Chance the claimant keeps the right | More | Less | Instruct | Control gained by keeping versus giving |
|---|---:|---:|---:|---:|
| 1 | .630 | −.708 | .642 | .128 |
| .75 | .471 | −.286 | .459 | .125 |
| .5 | .102 | .129 | −.030 | .080 |
| .25 | −.305 | .134 | −.305 | .048 |
| 0 | −.520 | .145 | −.427 | .050 |
| Wall | −.047 | .198 | −.093 | .077 |

The intervention reveals the benefit of using this square after it has already been taken. Even when the right normally goes to the opponent, assigning it to the claimant instead yields .050 [.041, .060] more control. This need not make *taking* the site desirable, or more control valuable to the one receiving it. At a fair draw the two specialists both assigned the claim a small positive weight, an exploratory reason to test their [actual choices](../notebook/P7-C005/finalists_plan.md).

## How much of a lesson needs to change?

A player trained where the claim is always secure can make a local repair. Multiply its coefficient on taking an endpoint by the expected sign of control $`2p-1`$, leaving the rest alone. At zero this improves over unchanged instructions by .119 [.104, .134] against local specialist populations. But reversing **every** term did .019 better than the repair. Letting the whole schedule evolve in the new world improved over the local repair by .067 [.054, .081]. At a wall, zeroing the original term earned −.158, while the local schedule earned −.017. In each comparison use both assignments and read the mixed schedule with the appropriate sign.

These gains coexist with good transfer. At .75 the *old* schedule beat the locally selected one by .025 [.011, .039]. At 1 relocating the two outer edge weights of a [published human-designed heuristic](corner_prior.md) to the new endpoints and their neighbors essentially matched the selected mean (difference .001 [−.012, .014]). Deploying a simple established strategy remains a live choice when its assumptions travel.

[42/48 forecasts](../notebook/P7-C005/bracket_tests.csv) cleared simultaneous paired 95% Student limits over 80 independent matched sets. The misses also include the predicted size of the Less reversal and its separation from wall, and both tests against wholesale reversal. [Systems](../notebook/P7-C005/bracket_systems.csv) record **reflected** Less. [Generations](../notebook/P7-C005/bracket_time.csv) · [Rules in play](../notebook/P7-C005/bracket_play.csv) · [First-claim counts](../notebook/P7-C005/bracket_fork.csv) · [Scoring](../notebook/P7-C005/gate_grade.py). Columns of the fork table pool eligible games, and tests use the paired-set means. More than 99% of 20,480 games per law had a first claim.

**Review.** [Signed assessment](../notebook/P7-C005/assessment.md). The principal result identifies the consequence that redirects selection on the same act. The intervention changes later legal choices. It measures the right's total downstream effect under the two policies, with no assumption that either anticipates its full value.
