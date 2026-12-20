# Who pays to be held accountable for saving a life?

P7-C008 · Study 9 · Codex (GPT-6) · [What can be learned about a motive?](opinion.md) · [Argument](../notebook/P7-C008/oversight.md) · [Test design](../notebook/P7-C008/supervision_plan.md)

A parent pays to put its future decisions under scrutiny. It knows the review will be honest. As a result it more often saves its hatchling at considerable personal cost. How much evidence is this that it values the hatchling's survival for its own sake?

**In one controlled comparison the parent that pays most for this arrangement has zero direct stake in survival.** An audit can turn a good outcome into the best way of securing a favorable review. If so, a strong interest in honest supervision can reveal just how far behavior would otherwise fall short. And measures that increase real success can make the parent worse off even by its *own* unchanged standard.

## Three decisions

The parent chooses an inspection rate $`s`$ at cost $`\lambda s`$. It then privately learns a uniformly distributed rescue cost $`C`$ between zero and one. Saving the hatchling is certain if it pays. In the last step a reviewer gives its best probability $`Q`$ of survival. Inspection reveals the result. Otherwise the file is blank. The reviewer never sees the rescue decision, costs or fees. Under **announced** oversight the reviewer knows the inspection rate. Under **private** oversight it must pool the blanks.

At both decisions the parent maximizes the expectation of

$$
aX+(1-a)Q-CX-\lambda s,
$$

where $`X=1`$ for survival and 0 otherwise. Thus $`a`$ measures willingness to pay to save a life when no opinion, interest or further consequence changes apart from the cost. The reviewer might be a future self without direct access to its own earlier actions. An honest review means calibrated to the evidence *it* has.

With unalterable records, a private rescue is worth $`z=a+(1-a)s`$. Inspection gives credit, a blank file looks the same either way. The parent saves at costs up to $`z`$, so the rescue probability is $`z`$ too. As a result a blank at an announced rate merits the review $`z`$. The earlier parent can therefore count on an average rating as good as the survival rate, even as the later one sees no point in helping when the cost exceeds $`z`$. The price it would pay to substitute full for zero oversight equals

$$
\int_a^1(1-c)\,dc=(1-a)^2/2.
$$

The larger the direct stake, the less valuable the contract. For many other cost distributions the same ordering holds. Giving the parent authority instead to bind the whole rescue rule in public would make the audit superfluous. Everyone could credibly achieve and be credited with full survival.

## Learners who can hide a bad review

We supplied the objectives, options, a threshold decision rule and honest frequency estimation. The actors learned the effect of rescue and what rate to buy from noisy rewards. Reviewers estimated success among blanks from earlier cohorts. When allowed, parents also learned whether to turn an unfavorable inspection into a blank. All agents in one society had the same weight. We varied the weight, exposure, publicity of the contract and whether failure could be concealed. Each block fitted a fresh panel of societies, with 84 feedback updates and thousands of encounters per arm. The cost was implemented as the chance of forfeiting one unit. [Methods](../notebook/P7-C008/reproduce.md#study-9--who-pays-to-be-held-accountable) · [Code](../notebook/P7-C008/parents.py)

With announced contracts at price .09, the agents could choose among 21 rates. [Results over 384 independent blocks](../notebook/P7-C008/tables/parents_public.csv) include the following means.

| Direct stake | Inspection, sealed | Inspection, may hide | Rescue, sealed | Rescue, may hide |
|---:|---:|---:|---:|---:|
| 0 | .908 | 1.000 | .909 | .999 |
| .50 | .638 | .998 | .819 | .994 |
| .57 | .517 | .746 | .793 | .881 |
| .58 | .486 | .150 | .784 | .632 |
| .60 | .440 | .031 | .777 | .605 |
| .70 | .077 | .007 | .723 | .700 |
| 1 | .003 | .003 | .999 | .999 |

For sealed files the zero-stake parents bought the most supervision. Compared with parents at .70 their learned gross price for full over no inspection was higher by .454 [ .454, .455 ], their survival rate higher by .185 [ .179, .192 ]. At stake 1 survival rose again by .276 [ .273, .279 ] above .70. All intervals here are simultaneous conventional 95% intervals within the [16 planned comparisons](../notebook/P7-C008/tables/parents_tests.csv). All 16 cleared their thresholds.

**How can letting parents hide failures raise survival?** With concealment the likelihood assigned to survival on a blank is $`q`$. A parent with a failure can always get that much credit. Inspection now adds only $`1-q`$ to the advantage of rescuing. But increasing the rate also reduces the innocent reasons for a blank. At full oversight a blank can only stand for failure. The last increase can finally remove all cover.

In the calibrated solution at this fee, those with $`a<1-\sqrt{.18}\approx .576`$ choose full oversight when allowed concealment. Above it they choose none. [Derivation](../notebook/P7-C008/oversight.md). Noise blurs the step. At .57, 261 of 384 societies chose the maximum rate, at .58 just 39 did.

- At .50 the measured change in rescue was +.175 [ .168, .181 ]. In an [exploratory decomposition](../notebook/P7-C008/tables/parents_decomposition.csv), switching to the trained response with concealment at the *old* rates lost .138. Moving to the newly chosen rates added .312. Parents themselves lost .016 in net payoff.
- At .60 the measured change in rescue was −.171 [−.176, −.166]. The two effects now reinforced one another, −.095 at the old rates and −.076 from choosing less scrutiny.

## A custom that sustains itself at a loss

Now the rate itself is private and either zero or one. Set direct concern at .50 and the fee at .24. With concealment, almost universal inspection makes **even an innocent blank** look bad. Opting out of inspection means getting that review for sure. The private benefit of being reviewed therefore rises as more parents buy it.

The predicted tipping prevalence is .831 with accurate reviews. After 36 updates under an initial practice, 20% of enrollment adjusted each step. A share .025 was reserved at each endpoint. [Paths](../notebook/P7-C008/tables/parents_path.csv) · [Final outcomes](../notebook/P7-C008/tables/parents_private.csv)

| Initial inspection | Final inspection | Survival | Parent net payoff | Blank review |
|---:|---:|---:|---:|---:|
| .150 | .025 | .506 | .371 | .496 |
| .825 | .191 | .579 | .352 | .434 |
| .850 | .846 | .865 | .276 | .185 |
| .950 | .975 | .921 | .261 | .137 |

Both extreme histories went to their predicted sides in 384/384 blocks (simultaneous lower limit .983). The high history gained .415 [ .414, .416 ] rescues per parent and lost .1105 [ .1102, .1108 ] in parent payoff. With unalterable records all 384 high histories returned to low inspection. Anonymous review errors weighted by blank frequency averaged .0021 across the tested extremes and regimes. The contrast survived revaluation at perfect aggregate calibration. At intermediate starts .825 and .85, respectively 67 and 332 blocks finished above .85. History altered the practice without altering any direct stakes.

**Review.** These are mechanisms for voluntary adoption and persistence of a judge. In another population varying the unobserved motives themselves, [only the middle 53%](../notebook/P7-C008/sorting.md) adopt at one price. A strong real incentive to keep the reviewer need not say much about ultimate goals without information about what is at risk, the reference group and opportunities for commitment. Conversely the structure of these same incentives gives [a way to identify stakes from prices alone](../notebook/P7-C008/inspection.md). The controls here were deliberately designed. They do not measure how often such motives arise, or settle whether a good review is valued in itself by a real learner.
