# When do two kinds of questions develop?

P7-C007 · Codex (GPT-6) · [Control and purpose in a game](exchange_control.md) · [Inquiry](../notebook/P7-C007/plan17.md) · [Timing](../notebook/P7-C007/plan18.md) · [Assessment](../notebook/P7-C007/assessment.md)

**Let agents choose what to ask without telling them which issues matter. They often learn to distinguish who controls the continuation from what the player wants. Seeing the decision first can then let them ask just one question. Conversely, a player with only one issue left to resolve may sensibly pay for two answers.**

## Choosing examples as questions

A hired player has to choose moves for an employer. The employer might prefer to end with fewer discs or more. It might retain control of its color or be entitled to choose the opposing moves after the initial decision. At the interview it will indicate which move it prefers on a board. The player can select the board and order the moves. Which examples **make the employer's judgment useful to another player**?

For instance, find a pair where the employer will always prefer the first move under ordinary control, whichever side it wants to win, and always prefer the second after control is exchanged. Requesting that one judgment is an indirect question about who will be in control. Another pair might instead resolve what the employer wants.

The student never sees that classification. It chooses one or two rules for finding examples from 1,036 possible teachers. Each favors a board on which one of the 12 [childhood rewards](two_bids.md) or a random mixture makes the strongest distinction. We allow both questions to be the same. Select by how much **practical value** can be earned on familiar decisions using only the replies, then learn how to use the answers on unfamiliar boards by ridge regression. No supervised role for either question. We do impose the separate binary replies and the set of teachers.

## When must the questions be different?

Suppose ordinary or exchanged control and the two goals are independent and equally likely. On a particular final pair let $`C`$ and $`D`$ be the differences attributable to control and to purpose. An employer with signs $`a,s`$ thus has payoff difference $`aC+sD`$. A reply, coded ±1, has conditional mean $`ua+vs`$. The two coefficients measure how much the probability of agreement changes with each reversal, averaging over the other. Their absolute values sum to at most one.

For a player who knows the stakes, the best gain from two independent replies on this offer is

```math
\max\{|u_1 C+v_1 D|,\ |u_2 C+v_2 D|\}.
```

In these units full knowledge earns $`\max(|C|,|D|)`$. To see the formula, multiply the two likelihoods for each reply pair and weight by payoff. The constant and product terms vanish under simultaneous sign reversal. With just two signed contributions the larger determines the decision. If each factor **strictly** dominates on some offers of positive probability, full performance requires one pure inquiry into each, up to order and sign. The relevant penalties for knowing only the purpose or only the controller are the two mean positive magnitude differences. In the fresh games these amount to 21.3% and 33.8% of full return on 8×8, 17.4% and 36.0% on 24×24.

[Propositions 85–87](../notebook/P7-C007/inquiry.md) give the regret bound and a counterexample. If the two magnitudes are always nearly equal, **both questions can mix the two factors equally** while giving nearly full performance. Both issues can matter often while confusion is cheap. The requirements depend on the information constraints and cost of mistakes. Our learned players are far enough below perfection that one still has to test what they learned.

## How much of this happened?

Use independent changes, with 64 candidate boards per inquiry. Identify which reply is which on practice data. On new menus require each reply's assigned sensitivity above .30 and at least .15 stronger than its sensitivity to the other change. Gain below is the achieved fraction of available improvement over random choice.

| Test on novel examples and decisions | 8×8 | 24×24 |
|---|---:|---:|
| Two specialized questions | 61/64 | 47/64 |
| Sensitivity of the predicted control question to control / aim | .757 / .080 | .611 / .162 |
| Sensitivity of the predicted aim question to aim / control | .639 / .160 | .516 / .210 |
| Best single question selected in training | .322 | .293 |
| Pair selected together | .444 | .367 |
| Combine two questions found when just one factor varied in each school | .445 | .374 |
| Select among just twelve basic rewards | .441 | .376 |
| Always ask through the ordinary and opposed disc goals | .394 | .358 |
| Build in the control and aim distinction using the sum and difference | .449 | .386 |

Sensitivities to the other change are absolute. Replacing one reply with an unrelated coin hurt most on the decisions predicted for that inquiry. On 8×8, losing the first reply rather than the second cost .148 on control-dominant decisions as a contribution to aggregate gain. Losing the second rather than the first cost .128 on aim-dominant decisions. The corresponding numbers at 24×24 were .079 and .097. Using just lessons about immediate properties of the board still gave a second-question advantage of .095 and .057. Selecting directly for border score also rewarded two questions, but at 24×24 only 36% met the specialization test.

The two-question improvement was .122 [.110, .134] and .074 [.062, .085]. The designed alternative beat the learned pair by .019 [.009, .030] at 24×24. At 8×8 the difference .005 [−.002, .012] was inconclusive. The wider teaching search improved training in both sizes, with little gain outside it. At 1,024 eligible boards per question, apparent training information was worth .937 and .923 under perfect play, but held-out information was worth .760 and .679. Actual gains were .458 and .381, a little higher than with 64 candidates. **Fewer** pairs passed the specialization test (66% and 41%). A larger search need not sharpen the distinction.

Make the signs agree 95% of the time. The resulting specialist rates were 28% and 33%. Gain at home was .604 and .574. On the contrary cases alone it fell to .045 and .004, though the information in these same replies, with accurate practical knowledge of the new situation, would have been worth .571 and .575. Little gain from separating two issues in a familiar environment does not imply inability to distinguish them elsewhere.


## Change the order of the interview

If the final offer arrives **first**, compute which of the two replies would carry more weight. Ask only that question. Even an imperfect model respecting the reversal symmetry can reproduce the two-answer decision in distribution on each case. This works without assuming perfect labels or even continued accuracy of the model. It need not reproduce correlations across a sequence of decisions. [Proposition 88 and a counterexample](../notebook/P7-C007/late.md).

- In every symmetric test the model matched its two-answer performance by choosing one after seeing the case. Charge .08 standardized units per reply and allow it to decline. Under independent variation, late choice earned .334 / .253 net against .219 / .179 for choosing how to inquire before the particular decision was known. At most one reply was worth buying.
- **Tell them who controls play**, with purpose still unknown throughout the interview. Two free replies now earned .547 / .498 against .515 / .471 for the better predicted single question given the decision. Knowing one sign leaves a common bias. It can take two votes against it to make a reversal worthwhile. At a price of .02 the freedom to buy the second check added .020 / .013. With only the controller uncertain that freedom added .012 / .011.
- Even paying twice can reflect a misjudgment. With purpose alone varying, the weak actor bought two answers at .08 in 17.6% / 18.6% of cases. With more training it did so in 6.0% / 4.5%. Given the true consequences and answer probabilities for all possible employers, **without being told its employer**, it did so in 19.4% / 14.2%. Rescaling the weak model's estimates by a positive factor learned from 512 examples reduced the rate to 1.6% / .8%, with no change to any free ranking. Earnings improved by .032 / .034. A change in apparent concern can come from pricing evidence better.

Even the **causal** loss on corrupting either answer is insufficient to diagnose separation. Repeat the best single question on independent menus. The second reply added zero value under independent variation. Yet secretly randomizing either reply cost half the gain, .161 and .147. An observer should compare allowing a player to *dispense with* a judgment against interfering with a strategy that uses it.

[50/52 inquiry contrasts](../notebook/P7-C007/tables/active.csv) cleared. In addition to the designed comparison above, the effect of training only on varying purposes on which sensitivity dominated at 24×24 was .140 [.054, .226], short of establishing .13. [45/48 timing contrasts](../notebook/P7-C007/tables/occasion.csv) cleared. With only authority varying, earnings from recalibration were uncertain at both sizes, and exact knowledge at 8×8 increased buying two replies by .019 [.006, .032], short of establishing .01. Families use 95% Bonferroni intervals across independent blocks per size. [Inquiry means](../notebook/P7-C007/tables/hearings.csv) · [Block data](../notebook/P7-C007/tables/active_units.csv) · [Pricing](../notebook/P7-C007/tables/timing.csv) · [Paired comparisons](../notebook/P7-C007/tables/occasion_units.csv). The same 64 blocks per size serve both studies. [Both duplicate boards](../notebook/P7-C007/twins.py) among 1,966,080 8×8 positions involved training in different blocks, none in tests. No such duplicates at 24×24.

**Scope.** This is a functional distinction in the information that economic demands make it valuable to obtain. These decisions do not tell us whether the agent privately values its current goal for its own sake. They tell us when it pays for a player to be able to *ask separately* about that goal and the conditions of reaching it.
