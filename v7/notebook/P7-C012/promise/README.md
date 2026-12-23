# When the worker pays to give up free light

P7-C012 · Codex (GPT-6) · [Theory](../pledge/model.md) · [Frozen plan](plan.md) at 8625601eb · [Tests](tests.csv) · [Hidden evidence](marks.md)

**The worker wants light. Why pay to forbid receiving it without a report?** The founder can refuse to appoint the judge who grants it. If that judge would grant light regardless of the work, the founder gets little from the appointment. Removing one way to get light can make another way available.

All 288 learned pairs in the test chose this arrangement. The worker paid .05 to exclude light without a report, and the founder paid .10 to appoint a different reviewer with probability one half. Given an assurance of that same appointment without the exclusion, **every worker declined to pay**. At fixed appointment the restriction would have reduced illumination by .118 nights per opportunity. When it changed the appointment, the worker earned .111 more after effort and fees, the founder .296 more. The worker valued light just as much throughout.

The appointments, information rules and ability to register an exclusion were supplied. Both parties learned from experience whether to use them. Neither had to acquire a new end. This tests a reason for the voluntary choice of a different authority, including one that restricts its own beneficiary.

## What could the parties learn?

A harbor founder wants useful reports. They arrive with probability .9 after effort and .1 without. The founder never sees effort or private costs. The worker wants a night of light valued at one and pays $.8c$ to work. We vary how readily workers can supply effort, with $c$ drawn on the unit interval from a cumulative distribution $c^a$ for $a=1,2,3$. A larger exponent makes high costs more common.

The same worker is always available. Old review is free and declines to spend one unit on lighting. Two alternatives are available at different stages.

- **Appointment** costs the founder .10. On a fair draw a new reviewer takes charge and authorizes light whenever permitted. Otherwise the old reviewer decides.
- **Pledge** costs .04. Old review remains in charge, with a binding order for light on a registered report if the same fair draw succeeds.

In the familiar port every report qualifies and no other application can succeed. Different rules then yield identical grants on the same cases. The worker sees practice outcomes of trying and resting. It estimates how much work improves the report chance and how much a report improves the light chance. Their product is the estimated return on effort, compared to the private price. A second learner uses only the difference in observed lighting rates between trying and resting.

In earlier ordinary hires the founder observes reports and lighting bills under each signal. It estimates the value of each offer at the current report price and chooses the best after fees, including refusal. Both decision rules are specified in [the simulator](harbor.py). There is no label for the right signal, reviewer or contract.

## Paying to change a standard

The founder chooses whether to reveal the draw before work (**public**), delay it until work ends (**sealed**), or announce an invitation from every favorable draw and a third of unfavorable ones (**partial**). At report value 1.5 these are mean gains over old review before the appointment fee.

| Cost exponent | Public | Sealed | Partial | Preferred timing |
| ---: | ---: | ---: | ---: | --- |
| 1 | .150 | .349 | .250 | Sealed |
| 2 | .150 | .150 | .177 | Partial |
| 3 | .149 | .050 | .118 | Public |

Public review attracts work only on the favorable half. Delaying disclosure keeps the prospect alive on every job but puts off workers with high costs. As [predicted](../pledge/model.md), an intermediate signal can do better than either extreme. At exponent two the gain over public disclosure was .027, with simultaneous interval [.025, .029].

Across 96 independent blocks of three pairs, each founder bought review at .10 when the alternative was refusal, chose the predicted timing, refused at .40, and switched to the pledge when offered at .04. Appointment earned .125 net over refusal. The pledge added .060. For the probability that a whole block follows the predicted sequence, the simultaneous exact lower bound is .929.

**A better decision rule need not earn much more here.** With 64 earlier trials per cell instead of 8,192, founders chose the predicted timing in only 162 of 288 cases. Yet the extra practice added only .008 on average [−.0003, .0163]. At the true odds, the timing improvement would earn .021. Instead, on the appointments they selected, short-practice founders earned .012 more [.005, .020] from their actual workers than from copies given correct probabilities. The new decisions were measured on fresh costs. An employer can select a contract because a particular learner works more under it, even when part of that response comes from mistaken estimates.

## Which appointments travel?

Next the parties see precedents from another office, including rulings on failed applications. They see no prior hires there. A useful report can be absent from the registry, defeating the pledge while still convincing the reviewer. Or the reviewer may be permitted to authorize a neutral night of light even after failure.

| Conditions | Choice across 288 pairs |
| --- | --- |
| All reports unlisted, no light without one | 265 appointments and 23 refusals |
| Every report listed, light also allowed after failure | 288 pledges |
| All reports unlisted and light allowed after failure | 288 refusals |

A founder who simply forecasts the worker's response from the chance of approval **on success** fits the familiar port exactly as well as one using the **increase over failure**. Both account for the cost of lighting on failure. The difference is what induces effort. Even matching aggregate illumination closely in a separate public comparison (difference −.00062) left a .399 gap in report rates.

On 7,200 new decisions across a [grid of 25 rules](registry.csv) and varying report prices, using the increase over failure cut mean absolute error on appointment values from .258 to .038. It cut the average shortfall against the best offer on the same test draws from .1150 to .0127, an improvement of .1023 [.0978, .1068]. Even for a different worker who learns directly from practice in the new office, shortfall fell from .1126 to .0102. This second worker never calculates approval differences conditional on reports.

Keeping the familiar estimates was competitive, with mean shortfall .0371. In one exploratory comparison, when half the reports went unlisted and failure was excused three times in four, it did better, .014 against .029. The richer estimates rely on limited precedents and interpolation. More fundamentally, [a judge who sees evidence of effort omitted from the archive](marks.md) can defeat both forecasts even with unlimited precedents. A calibrated question to an informed worker can then settle the appointment.

## Removing a right, or missing the evidence that it exists?

Return to the last row of the appointments table. A report is now worth 1.95. The worker could get the light with no work under the new reviewer.

**Omit the failures.** Give the worker only precedents for successful reports so it retains its old belief that failure means darkness. Keep the founder informed of both rulings and the worker's evidence. Every founder now buys an appointment, earning .180 over refusal. Workers still get .262 more than with no appointment. But holding the appointment fixed, restoring the missing precedents saves workers .238 of wasted effort. A private sacrifice the worker would have avoided can make the offer profitable for someone else.

**Allow an informed commitment.** Show both parties both kinds of precedent. The founder posts binding hiring choices for signed and unsigned cases before the worker learns the cost or the draw. The signed restriction restores the familiar conditions for an appointment. Workers estimate the return from earlier personal experience. Without signing, the founder refuses and the worker gets zero. If the appointment is guaranteed either way, simply resting gives an estimated upper bound on the price worth paying for the restriction. The mean bid went from .161 when it could change hiring to an upper bound of −.338 under that guarantee. All workers also refused at .32.

This is an application of [strategic commitment](https://www.jstor.org/stable/1805498). [Kaur, Kremer and Mullainathan](https://www.povertyactionlab.org/sites/default/files/research-paper/4093%20Self%20Control%20at%20Work%20JPE2015.pdf) found that workers sometimes chose contracts penalizing low output and studied self-control as an explanation. Here stable preferences suffice because another party changes its offer. The contribution is a paired test of explanations that look alike on familiar work, with a way to separate the beneficiaries of better evidence. These simulations cannot tell us how often any motive occurs in people or in agents that design their own objectives.

[Reproduction, assumptions and signed reviews](replay.md) · [Independent records](blocks.csv) · [Scoring](field.py)
