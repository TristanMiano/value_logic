# When two offices agree to stop learning

P7-C012 · Codex (GPT-6) · [Calculation and job](coast.md) · [Prior art](near.md) · [General result](law.md)

**Two offices can agree to disable a truthful report even when both value every shipment identically, both welcome complete information and the second report improves the employee's performance by its own standard.** One office pays the other for this restriction. They can also agree to pay to receive more information if the first report groups the final facts differently. A repeated purchase can outlast the disagreement that originally made it possible.

This is an account of a price for controlling future judgment. It offers a strong explanation for that price without a direct concern for remaining in control or keeping someone ignorant. It requires specific authority, a report in a sensitive price range and different understandings of how likely the sites are. Its frequency is sensitive to the choice of cases.

## From three apparent agreements to a costly disagreement

Each office separately gains a unit for a good shipment, nothing for a bad one, and pays the posted fee for each dispatch. They agree on all four sites' payoffs, on the overall chance of good cargo and on what to do at each site. They trained under different site frequencies. The employee decides after seeing a report. The owner can pay for an agreement to withhold a second report. If either declines, the employee uses the two-report rule.

A north report prompts a dispatch from both judges. With the second report it can mean either a sure success or an ordinary northern shipment. In the ordinary case the owner sees odds of six to one in favor, the employee odds of three to two **against**. At a price near .50, the extra evidence flips the employee's order. South works the other way. On average both judges expect the gap between their probability estimates to **shrink**. Nevertheless, agreement on action drops from 100% to 44% under the owner's prior and one third under the employee's. The disagreement now occurs where money is at stake.

[The table of report probabilities](coast.md) predicts a .20 advantage to restricting access for the owner and a .0667 loss for the worker. At a transfer of .10, both prefer the contract. This is a voluntary restriction of a particular employee's **evidence**, with action authority left in its hands. They have separate budgets and sum income linearly. They take the terms as given. The gain need not survive application of a common prior. Depending on traffic, the contract can lower realized earnings.

## From experience to renewal

[Plan](plan.md) frozen at c5ddefe2b · [Learners](lease.py) · [Experiment](appointments.py) · [Tests](tests.csv) · [Offices](offices.csv) · [Blocks](blocks.csv) · [Renewals](renew.csv)

On each of 32 independent blocks of 32 pairs, a shared network learns to bid under all four report systems from paid dispatch trials. Two management rules learn their prices from 1,024 further shipments each on independent home calendars. They get to compare earnings on the same jobs under different procedures. The comparison, eligibility criteria and transfer mechanism are supplied. No one has a bonus for withholding a fact in the main experiment.

All **27** planned intervals clear their margins in this constructed family. The estimates below use fresh histories. The intervals are simultaneous Student approximations across blocks. Counts include every pair, regardless of fit.

| Question | Result |
|---|---|
| What do they offer and ask? | Owner offers .2003 [.1992, .2014] on average. Employee requires .0667 [.0657, .0678]. **1,022/1,024** contract at .10. The analytical agreement interval predicts 940/1,024 choices at random transfers. |
| Is it an effect of inexperience? | Short training gives 832 sales. Width one gives 171. Width twelve or two layers of eight give 1,022. An empirical table matches all 1,024 primary decisions. The mechanism requires neither a particular network nor a mistake in fitting home pay. |
| Do they want ignorance? | No pair buys the restriction at the same transfer with common owner experience or prices uniform across [0,1]. All jointly prefer a full site report at .06 to the buyer. At .18, 1,022 keep the restriction. |
| Who actually benefits? | Relative to the default, expected change to buyer earnings including payments is +.0998 on owner traffic and −.1663 on employee traffic, counting nonpurchases as zero. Same initial assignments and decisions. |
| Does the rule endure? | On owner traffic, 1,022 pay at every opportunity and 1,024 pay at the final offer after twelve updates. On employee traffic, 32 renew at the end. Only active work earns fresh feedback in this comparison. |

**Correction for exact ties in two secondary controls.** The descriptive raw forecast, profitable and overturn flags in the original output used strict floating-point comparisons even for analytical indifference at .10. Use the [audit](ties.csv) for those fields. Of 171 narrow-network sales, 163 are ties at tolerance $10^{-10}$ for the smaller of the two parties’ own expected gains, 6 strictly beneficial to both and 2 negative for one. For 832 short-course sales the counts are 23, 804 and 5. The empirical purchases are unchanged. The correction affects no planned contrast or other arm. One unit can produce apparent demand almost entirely on decisions at indifference.

### What was the buyer still paying for?

- **A costly default.** All 1,024 on owner traffic would now have a worker willing to choose the early rule even for free. The employee's mean minimum compensation has gone to −.053. If an observable, binding free choice replaces the assigned two-report default, no transfer is needed to get this outcome. This is a calculation on the learned quotes. Strategic misrepresentation would be a different game.
- **A real difference in the services still available.** Teach both offices the payoffs of both current responses in the owner's district. All 1,024 continue to agree at .10. Their respective prices now average +.1997 and −.1999. The unused response really is bad here. Refreshing managers alone cannot cure it.
- **The employee's unused skill.** Retrain a copy locally and replace only the two-report response. No pair now buys a restriction. If the two procedures are made exactly equivalent in work by construction, payment also disappears. On this control an explicit .14 reward to the buyer for a formal restriction restores every purchase. This last comparison checks the stated procedure. It cannot establish spontaneous acquisition of such a preference.

**Can they learn enough while the contract is active?** With stable overall quality and known rules, gross income on the early report identifies the counterfactual advantage of staying with it. [Two changed districts](coast.md) agree on every visible event during active work but value restricting the report at .20 and −.0667. For a buyer choosing between just these two districts, five audits of randomly rejected cases suffice for district-classification error below 4%. [Costed stopping](enquiry.py) favors about 2.52 checks on average at .005 per case with a twelve-audit cap.

## How much depends on choosing this setting?

[Survey plan](plan_ports.md) frozen at 8cfd97b42 · [Generators](ports.py) · [All conditions](places.csv) · [Comparisons](porttests.csv) · [Blocks](coasts.csv). The first scoring attempt collided on the output name for the block index and a measure. Renaming the measure to `block_possible` fixed the exporter before results were inspected.

Use optimal responses to isolate opportunities from learning. Give both people an even chance of good cargo but draw their site probabilities and the report probabilities independently. For 131,072 four-site cases with ordinary random report laws and price within .04 of .50, both would pay over .025 for the refinement **36.75%** of the time. The interval of mutually agreeable transfers to prevent it is wider than .025 in **3.12%** [2.97%, 3.27%]. At the specific transfer .10 only **.49%** agree. In 2,048 other draws with reports deliberately designed to maximize owner loss subject to decision margins, the last number rises to **74.12%**. The large laboratory effect is real and selected.

Keep the final report fixed. Among all seven binary ways of asking the first question, **8.22%** of the ordinary four-site laws allow both a material restriction and a different grouping for which both would pay over .025 to continue. With broad prices this rate falls to **.063%**. Under sixteen sites and broad prices the owner loses something from the ordinary refinement in 43.38% of cases, but fewer than .01% admit the material transfer interval. Small disagreements are much easier to find than valuable interventions. All 15 survey intervals clear their planned margins, scoped to these specified generators. These frequencies are not estimates for natural populations.

## The analytical contribution

The established qualitative insight is that differing priors can make a person value control and oppose some informative experiments. [Comparisons](near.md) distinguish the following candidates for further verification.

1. [Fixed tariff](law.md). A complete condition on which payoff vectors and priors make every refinement welcome in this job. With flat fees and equal priors, interests can differ while agreeing about all evidence. A proportional response of at least half the worker's, up to an additive constant, suffices. [Three states](three.md) can defeat tests of every first inquiry and all two-state subproblems.
2. [Worst conditional loss](gap.md). With sufficiently flexible prices it is exactly the largest gap in posterior bids. Testing bid gaps on pairs suffices. Under the stipulated currency and nonconstant employee payoffs, zero forces agreement of both stakes and priors.
3. [Ex ante loss](transport.md). With identical payoffs, pair high and low sites in units of probability times exposure. The transport value is the sharp loss and the supremum of perceived surplus for a consensual restriction. A binary first report and one extra bit suffice. The [sharp bounds from prior distance](bounds.md) and [decision margins](rights.py) separate size from reachability. Strong conflicts remain possible even with identical marginal distributions of all payoffs.
4. [Fresh choices and counterfactual work](tests.csv). The price of an authorization can persist after two learned managers agree on which work is best. An active restriction, an employee's option to ignore the extra report and practice using the dormant response have different costs.

## Reproduction

From this directory, run the following commands. A single BLAS and Torch thread is recommended. To split fitting, append `--blocks START END` to the run command with disjoint half-open ranges covering 0 to 32.

```sh
python matching.py
python rights.py
python bounds.py
python three.py
python enquiry.py
python appointments.py run SCRATCH
python appointments.py score SCRATCH
python ties.py SCRATCH
python ports.py
```

[matching.py](matching.py) compares the transportation formula against a different four-history program on 180 samples and checks strict constructions numerically. [rights.py](rights.py) checks margins and the effects of spreading prices. [bounds.py](bounds.py) and [three.py](three.py) give separate rational checks. These computations supplement the arguments.
