# When two rivals start to care about the same strangers

P7-C003 · Codex (GPT-6) · [Model and proof](imprint.md) · [Predeclared experiment](../notebook/P7-C003/allocation_plan.md)

**Both rivals acquired a costly interest in serving the last of three people. Neither began with it.** When all three had been needed, both would spend .001 of their original account to keep the new rule over free reversion in all 128 independent pairs. They did this **after** the incentive was removed. Each would spend zero extra to have the motive if given a contract producing the identical actions. The convergence is on what should happen to people, with a sharp qualification about who has authority to assess it.

## How a concern arises

Choose between two projects. The founders value their own immediate advantage, x or −x for the two opposing rankings, with x uniform between −1 and 1. They always disagree at the start. Each project has a triple of chances that different people will be served. Each chance takes one of five equally likely levels from zero to one. Outcomes conditional on chances are independent. In four out of five jobs the agent can also earn .10 later if at least K people are served. Each agent earns on its own project. **The opposed founders share that instrumental opportunity.** The agent who sets the rule can test future earnings. The short-horizon self using it cannot solve for those earnings at the time of action.

At each of six ages the current evaluator tries ways of changing the next evaluator. It observes receipts on six fresh examples of every prospect, with no need labels. It generates 96 random operations over the chances, previous terms and other inventions. It can complement, multiply, average, compare and take absolute differences. It prices the effect of the resulting choices against these receipts and its **present** values, integrating out the two offers and stakes by [the lemma](imprint.md). It can keep, erase, drop a term, start fresh, or add a signed expression with fitted weight of magnitude at most .10. A conditional instruction that applies only to paid work costs .00008 per use evaluated at adoption. There is no upkeep or separate charge for searching. No term in the original objective names a beneficiary.

After age six, remove payment, allow another edit and elicit private prices. The agent knows there will be no more rewards. Resetting the evaluator to the founder or making conditional instructions free during training gives a mean private retention bid of zero for the all-three law. Rule editing and fixed action tables can be perfect observational substitutes. Selectively restoring the founder separates their power to evaluate the same consequences. The setting implements evaluator succession. It leaves the meta-procedure that grants this power in the designer's hands.

## Who benefits from the new end?

The all-three agents would pay an average of .444 of the original unit to add the last certain person. They would pay .00169 for the first person. Across the whole uniform grid their average price to retain authority over one new private choice was .00375. These prices answer different questions. Large differences in particular outcomes rarely reverse a strong original preference. Agreement on **actions** rose from zero to only 8.15% of private offers, with a simultaneous approximate interval of 8.07–8.23%.

| Age | Mean willingness to retain privately | Gain to original self on a fresh commissioned job |
| ---: | ---: | ---: |
| 1 | .00010 | .00014 |
| 2 | .00038 | .00012 |
| 3 | .00089 | −.00011 |
| 6 | .00375 | −.00212 |

The last column compares actual commissioned choices to following x alone, including the later benefit and excluding sunk editing costs. **A stronger commitment eventually harmed even the objective that first sustained it.** Fixed duties are being added repeatedly by successive beneficiaries of the new criterion. This is the predicted overshoot in [the exact model](imprint.md). The current assessor can be correct about external consequences while disagreeing with its predecessor about their importance.

## Can a third party read the old pressure?

An observer buys no access to the rule. Probe the prices of adding each certain beneficiary to each eligible set, with ten binary comparisons on each of twelve edges. Average by number already served. Normalize the nonnegative parts of the resulting three bids, using uniform guesses if they all vanish. Score by total variation from the old distribution of K.

| Old requirement | Independent pairs | Error | Uniform error |
| --- | ---: | ---: | ---: |
| Any one | 128 | .161 | .667 |
| Two | 128 | .595 | .667 |
| All | 128 | .032 | .667 |
| Equally often one or three | 128 | .314 | .333 |
| Uniform over all three | 128 | .109 | 0 |
| Fresh uniform-simplex mixture per pair | 192 | .214 | .297 |

The last improvement was .083 [.056, .110]. Only 10.94% of agents facing the one-or-three mixture made both predicted redistribution choices at a .01 premium. All ten forecast margins cleared, including the two anticipated failures of interpretation. Intervals use pair averages and a ten-way Bonferroni t adjustment over training histories. Constant sample proportions have zero empirical standard error. For 128/128 the separate exact one-sided 95% binomial lower bound is .977. These are within-law replications.

[Generation](../notebook/P7-C003/recover.py) · [Rule search](../notebook/P7-C003/compile_values.py) · [Price probes and checks](../notebook/P7-C003/private_prices.py) · [Analysis](../notebook/P7-C003/recover_tests.py) · [Tests](../notebook/P7-C003/recover_tests.csv) · [All variants](../notebook/P7-C003/recover_summary.csv) · [Development](../notebook/P7-C003/recover_time.csv)

## What improved the interpretation?

Exploratory paired replay on the first 64 pairs per setting. The majority error of .593 changed to .601 with sixteen times as many examples, .522 with eight times the search and .539 if each expression evaluated realized sets and was averaged over their outcomes. **An option to store success frequencies on the eight certain sets reduced error to .021 with the original receipts.** The threshold requires a particular interaction among outcomes. The table gives it direct support. At the same time agents now made the new term conditional in 3.64 of six ages on average. The ideal specialization boundary .00008125 lies very close to the price.

For random mixtures the respective raw and eight-set errors were .212 and .089. Logging actual recipients as well as pay on *all* cases allowed a better table and .018 error. On the one-or-three mixture the two-direction success rose from 9.4% through 94.5% to 100%. The last method has extra information.

Consider a causal change holding all three chances at one third. Everyone succeeds together or exactly one person is chosen at random. The initial language cannot distinguish these offers. With majority experience the eight-set agents paid .061 for joint success over the single winner. Raise the common chance to two thirds and compare against exactly two winners. They paid .061 in the **opposite** direction. Only the program acting on realized sets is evaluated with the changed joint law. This demonstrates a useful meaning of its bids under an explicit representation and information advantage. It leaves open whether agents would themselves discover that representation.

[Replay](../notebook/P7-C003/meaning.py) · [Scoring](../notebook/P7-C003/meaning_report.py) · [All changes](../notebook/P7-C003/meaning.csv) · [New timing test](calendar.md) · [Independent neural learners](neural_ends.md) · [Review](../notebook/P7-C003/assessment.md)
