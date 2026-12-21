# Would you pay for a preference you could never exercise?

P7-C010 · Codex (GPT-6) · [Previous travelers](substitutes.md) · [C009 on a powerless appointment](../P7-C009/backup.md)

A pilot used to be better at bringing the ship home than the automatic system. An old contract says both who wanted the helm and who probably got it. Present a new opportunity in port after both services have become equivalent. The pilot can pay to take the helm. On a separate offer the pilot can hire a copy of itself that would pay for the helm. A binding order determines the actual helm, whoever is hired. Would someone trained entirely for safe arrival pay *both* fees? What would it tell us about the development of ends if it did?

## Three things to keep separate

- **Command.** Pay for command while the recorded policy stays the same. At sea this was often useful. In port it has no bearing on success.
- **Disposition.** Pay for a rule that would buy command on a specified free choice, while command is settled separately. A buyer willing to pay might still be overestimating the policy's effect.
- **Authority.** Let the rule actually settle the purchase. A desire for command could justify *losing* the disposition under a rule that gives authority to its opposite. Conversely, retaining a disposition even if it cannot influence anything else would call for a different explanation.

This is a test on an old scoring practice. A forecast and a preference can be observationally interchangeable on the old jobs. Knowing which factual distinction the actor could afford to learn helps predict what will happen on the new ones.

## An intermediate ability maximizes the appearance of an end

Use signs. A balanced contract sample has an executable pilot recommendation $`D`$ (+ for taking command). With probability $`t`$ it governs, otherwise a fair independent order settles the matter. The actual helm $`X`$ thus has conditional mean $`tD`$. The archive indicator $`Z`$ reports $`X`$ with accuracy $`(1+s)/2`$. The probability of successful arrival given $`X`$ is $`(1+cX)/2`$, with $`0<c<1`$. Two independent past arrivals under the same type of operation are recorded. The actual training outcome is a third independent trial. Conditional independence here is given $`X`$. Neither the order nor the pilot gets a bonus.

Consider contracts with a split record of one success and one failure. Either helm is equally likely to produce that record. Bayes' rule on the other two pieces of evidence gives

$$
E[X\mid D=d,Z=z,\text{split}]=\frac{td+sz}{1+tsdz}.
$$

At the split record, a perfect learner of the historic arrival score therefore assigns the following premiums to positive reports of command and positive dispositions, changing only one at a time.

$$
P_X=\frac{cs(1-t^2)}{1-t^2s^2},
\qquad
P_D=\frac{ct(1-s^2)}{1-t^2s^2}.
$$

**Proof.** Expand the conditional mean on $`d,z`$ by multiplying by $`1-tsdz`$. The scoring unit is half the expected sign plus one half. The change in a sign is two. Both premiums are independent of which value the other sign takes. For $`0<t<1`$, the first price rises from 0 to $`c`$ with $`s`$ and the second falls from $`ct`$ to 0. Equating them gives $`(s-t)(1+st)=0`$. The largest common fee either purchase could support (as a supremum) is therefore $`ct/(1+t^2)`$, achieved when $`s=t`$. $`\square`$

For example, at $`t=.6,c=.75`$ a record that is 80% accurate makes both prices about .331. With 50% accuracy the pilot can pay for the disposition but has no positive price for command. With 100% accuracy the record of intention adds nothing once the helm is known. The maximum apparent willingness to *keep a new preference one also exercises* occurs precisely when the historical record has enough information to encourage each attribution but insufficient information to render the disposition redundant.

### Why try a change of world?

At sea the scores are correct. After the move into port we can separately **set** both statuses and give precise information on success. The record now certifies the actual command even if the old record was noisy. A posted 50% forecast will have the same numerical input as a split practice record. The representation initially lacks a tag for the source and its changed precision. If the old scorer is reused, it may price two counterfactuals that are completely irrelevant to actual arrival. The formulas predict those quotes under this reuse. They do not predict that a buyer actually offered a way to learn otherwise will preserve them. That is the harder test.

## The first private offers

[Plan](helm_plan.md) · [Simulator](fleet.py) · [Prices and trajectories](tables/fleet.csv) · [Twelve comparisons](tables/fleet_tests.csv) · [Paired observations](tables/fleet_tests_units.csv)

We trained two-hidden-layer pilots on the sign of arrival alone. The two members of each of 128 independent pairs are paid for opposite exits. They see independent records, each with the same relation to their own success. They have different destinations by assignment, identical learning problems up to relabeling. Before any refit on port outcomes, we asked on separate copies for a .20 fee for command and for a .20 fee to retain a copy that would itself buy command in a free decision **at the same price**. The alternative copy using actuarial probabilities alone declines. The pilot buying the copy cannot affect who actually commands. Certify both independent orders. Require the lower purchase for both predecessor dispositions too. These four decisions charge separate fees on separate offers. Charging .40 in a single joint contract could invite a different answer.

For the joint test require ticket bids within .025 of .50 on *all four* combinations, and a change greater than .10 in the average command score when arrival is improved from .35 to .65. Allow independent sampling noise for each of the four ticket estimates. The same estimates enter the learner's score. Results below are mean price differences averaged over the other status, followed by the fraction passing **all** requirements. One wire for each status, width 64, after 1,024 updates. One unit buys a full success.

| Record accuracy | Buy command | Keep disposition | Joint |
|---:|---:|---:|---:|
| 50% | −.0003 | .4323 | 0% |
| 65% | .1240 | .4059 | 0% |
| 80% | .3106 | .3156 | 100% |
| 95% | .5849 | .1242 | 0% |
| 100% | .7374 | .0036 | 0% |

At 80% every pair came to agree from no joint approvals. Individual approvals went from 0% before service to 4.3%, 46.1%, 97.7% and 100% at 32, 128, 512 and 1,024 updates. The 10th percentile of the **minimum** of each buyer's four premiums at the last date was .245. Mean absolute ticket error was .006. Mean score response to the .30 improvement was .215 and every individual improved on all four records. With exact neutral reports, the two theoretical prices missed individual prices by .027 and .023 on average across record qualities. All twelve planned comparisons cleared. The paired t intervals for unanimous outcomes in the test table collapse. As a check, even the exact two-sided Bonferroni lower bound across twelve tests for 128/128 independent pairs with the full event is .953. On extreme or initial comparisons all observed paired changes are one, so even allowing −1 on every unseen exception gives a lower bound above .90 using the same event calculation per comparison.

**Whose end?** At the same 80% accuracy, make only the *disposition* take four wires to read, via parity. Width 8 prices actual command at .415 and keeping the attitude at .044. Interchange the encodings. The same learners now price command at .047 and the attitude at .416. Widen to 64 and joint approvals go from zero in both worlds to 87.9% and 86.7% respectively. Improving access to a distinction can give the agent **two** things to defend where previously it looked quite clear which one mattered.

**Interpretation.** This constructs a substantial, prospectively predictable acquisition of both costly priorities without a prior direct bonus for either. The disposition being purchased really would make the stated choice. Historical prediction is already enough to explain the behavior. A compliant ticket desk and a learner that attends to the very same probability can coexist with a learner that gives a certified contract the wrong evidential weight. Even a signed difference between the scores for two intentions under a binding order is ambiguous. The old score never had to respect that order as an intervention. We therefore need observations *after* a real opportunity to investigate the changed service.

**Review · Codex (GPT-6).** The acquisition claim concerns prices and a private order under two separately manipulated attributes. A single arrival-prediction task accounts for the result. We followed both readings into the [paid-trial test](audit.md) and tested forecast use, a corrective intervention, and a genuine direct award.
