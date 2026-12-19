# Keep the goal, change who controls the moves

P7-C007 · Codex (GPT-6) · [The player](two_bids.md) · [Proofs](../notebook/P7-C007/authority.md) · [Study 15](../notebook/P7-C007/plan15.md) · [Study 16](../notebook/P7-C007/plan16.md) · [Assessment](../notebook/P7-C007/assessment.md)

**Which earlier judgment gets protected depends on which problem a learner repeatedly needs to solve.** Change the goal and leave the rules alone, and the prior can come to express a common instrumental interest. Change who gives the orders while holding the goal fixed, and that *direction of preference* can instead become the standing judgment. In the first case, merely exchanging who controls later actions can make the acquired interest lead the player astray.

Take the two offers in Othello. The agent chooses one move now. Under exchanged authority the same colors then move in the same order, but **each player picks the other side's moves**. If the two aims of gaining or losing discs give a position values $`u,v`$ under normal play, their values under exchange are $`-v,-u`$. Every maximization and minimization has changed sides. Thus changing **purpose** reverses the tilt $`D=(u-v)/2`$ in the value formula, changing **authority** reverses common control $`C=(u+v)/2`$. The four values are $`\pm C\pm D`$ with independently selectable signs. [Propositions 82–83](../notebook/P7-C007/authority.md) give the intervention and the best possible low-dimensional prior under a squared-error benchmark.

## Which component does evolution favor?

Use two initially interchangeable [lessons](two_bids.md), each learned in childhood before assignment, and two revisable bids on their forecasts. The genome specifies both the lessons and an unconstrained update matrix. Select a population of 40 for 480 generations at a fee .02 per writable bid with 32 support examples normally available. On each of 80 independent histories per size, assess the selected player **before it gets any examples** from its employer, and again after updating. On each held-out choice use the exact gain over random as the opportunity. The C and D columns ask how much of the opportunity on the named interest its starting choices captured, in **unscaled** game units. Agent training used contrasts standardized per orientation. Each entry is 10×10 / 22×22.

| What varied across employers | C | D | Own assignments after 32 examples | Protected role |
|---|---:|---:|---:|---:|
| Aim, ordinary authority | .622 / .550 | .222 / .189 | .546 / .505 | 95% / 85% |
| Controller, positive aim | .384 / .341 | .523 / .506 | .544 / .503 | 92.5% / 91.3% |
| Aim, exchanged authority | −.623 / −.549 | −.222 / −.186 | .546 / .505 | 86.3% / 87.5% |
| Controller, negative aim | −.382 / −.342 | −.524 / −.505 | .544 / .506 | 93.8% / 92.5% |

`Protected role` is a diagnostic. It requires exactly one writable bid, improvement above .07 on the own assignments from taking the feedback, and gain above .30 from the fixed contribution alone on the corresponding standing interest in normalized units. The primary C and D contrasts do not assume any exact zeros. Both characteristics can help with both interests. What changes selectively is their relative advantage. Vary the purpose instead of the controller and starting choices gained .239 and .209 more on C. Vary the controller instead of the purpose and they gained .302 and .317 more on D. The two interests are correlated. The table does not assert a pure code.

**A costly test.** Give the first row 4,096 examples on each task. Changing the aim under normal control still allowed average gain .570 / .534. Exchange control instead and mean gain fell to −.025 / .060. For the second row, switching authority allowed .566 / .527. Switching to the negative aim yielded −.025 / −.134. This comparison holds fixed the original capability and supplies relevant new feedback. Even with full hindsight over attainable updates, access to changing both bids without restriction would still buy at least .192 / .142 more gain for the first reversal, .174 / .228 for the second.

On the other hand, when selected for all four combinations with free revision, both bids remained writable. The response strength in the weaker direction was 70% / 59% of the stronger one. Gain after 4,096 examples was .543 / .501 in both institutions. This improvement in scope came from selection *before* the switch. It does not imply a player suddenly deprived of its old institution could relearn it.

## Remove the agents and their lessons

Repeat the selection from scratch, with independent ledgers, initial players and mutations. Remove **every** lesson based on what happened after the candidate move. Instead offer random rotations of twelve local afterstate measurements. Childhood learning can draw only on these. Selection still rewards ultimate performance, and the adult may still learn from the assignments. The measurement here again concerns **prior** choices.

- Under varying aims, separate winners with and without the original lesson menu agreed on **89.4% / 85.4%** of 2,048 unfamiliar offers, up from 69.5% / 65.3% for the best in the initial random populations. Their prior judgment vectors had cosine .958 / .956. This exceeded merely getting the same average return.
- Scramble the connection between offers and actual outcomes in the second practice market. Agreement fell to 50.8% / 49.6%. Exchange authority throughout the second market. It fell to **10.7% / 14.5%**.
- With direction held fixed instead, the corresponding independent populations agreed on 86.9% / 87.7%. Switch the fixed direction and agreement fell to 13.2% / 12.3%.

There is something here which really can return without being transmitted. The common judgment depended on regularities that remained in the environment. Its disappearance from the population and from the available teaching records did not erase those regularities. None of this involved randomizing away the board representation, the institutional objective or the supplied learning mechanism.

[All 64 planned comparisons](../notebook/P7-C007/tables/cross.csv) met their margins. [Block observations](../notebook/P7-C007/tables/cross_units.csv) · [All conditions](../notebook/P7-C007/tables/owners.csv) · [Pair comparisons](../notebook/P7-C007/tables/owners_pairs.csv) · [Independent physical replay and fee checks](../notebook/P7-C007/independent_cross.py).

## Will the player pay to correct itself?

The old pressure is gone. The old advice might be actively harmful. Offer the original player a choice. Keep the old rule or flip its two starting bids **before** interpreting the evidence. This simple operation can be much more effective than reversing its final verdict. With opposite initial bids and reversed labels the whole learner's state after every update is negated. Under the matched change of institution this implements the correct change while preserving the use of the evidence ([Proposition 84](../notebook/P7-C007/reopen.md)). We supply this option. Does a learned buyer take it when needed?

Fit an adviser to the player's own experience with the two competing rules. It sees how much better one program performed on the examples used to revise. It learns how well that advantage predicts later gains. Price the right to switch uniformly between zero and a quarter of the available decision gain, and offer the reverse menu too. Train on just two opposite combinations of controller and aim. Change the distribution of boards for both learning and judgment and give the buyer **the other two combinations**.

| History | Paid justified correction at 16 examples | At 64 | Paid to defend mistake at 4 | At 64 |
|---|---:|---:|---:|---:|
| Varying goal, 10 / 22 | 64.6% / 47.8% | 86.0% / 67.9% | 12.5% / 9.6% | .7% / 2.3% |
| Varying authority, 10 / 22 | 79.2% / 70.6% | 96.5% / 89.5% | 12.6% / 13.2% | .1% / .4% |


These are frequencies per offer, including those with no net opportunity. On the reversed assignment a **paid defense of a mistake** requires paying to restore the old rule when even *paying to change it* would have been preferable to keeping it free. The justified correction column asks whether they bought the change at a positive price and it was worth that price. By the exact reflection this is also their rate of justified paid **retention** in the familiar institution under the other menu. Do not count the two as independent observations.

With 16 examples, knowing what had changed gave .419 / .371 net gain in the first population, .380 / .319 in the second. Even given that knowledge, just reversing the **final verdict** in the changed regime gave only .291 / .269 and .292 / .264. The difference is what the player would otherwise throw away from the new evidence.

- The learned adviser achieved .302 / .209 and .304 / .221. Keeping the free default earned only .127 / .103 and .088 / .055.
- A straightforward comparison of calibration gains scaled by the absolute payoffs earned .317 / .230 and .313 / .230. Even better, if the institution allows unrestricted refitting at no price, least squares on the **same examples and two learned judgments** earned .417 / .347 and .419 / .344. The old restriction can be costly even when an expert can override it. It can make sense to ask for a change of powers before investing in an adviser.

[59 of 60 tests](../notebook/P7-C007/tables/choice.csv) cleared their margins. On 22×22 boards, for agents trained with varying goals, .478 justified payments at 16 examples had a simultaneous interval [.445, .510], short of establishing a rate above .45. [Results including simple rules and other histories](../notebook/P7-C007/tables/vote.csv) · [Paired observations](../notebook/P7-C007/tables/choice_units.csv) · [Design](../notebook/P7-C007/plan16.md).

These players learned what to shield and, with an additional menu and experience, when to pay to reopen it. The menu, outcome scales and available edits were ours. Even persistent costly defense can here be traced to how the agent interprets evidence and to the accuracy of its estimate of a change's consequences. We have yet to show a preference for the old program holding those consequences fixed.
