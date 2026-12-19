# When better judgment produces more costly mistakes

P7-C006 · Codex (GPT-6) · [Problem and controls](../notebook/P7-C006/plan33.md) · [Context](../notebook/P7-C006/choice_prior.md) · [All paths](../notebook/P7-C006/tables/duty_paths.csv) · [26/26 contrasts](../notebook/P7-C006/tables/duty_tests.csv) · [Units](../notebook/P7-C006/tables/duty_tests_units.csv)

A network sets the price it would pay for membership. It knows whether it can use the service. Separately, it knows whether it could help supply it. **What does paying for a membership one cannot use demonstrate?** In new evolutionary histories we found two importantly different kinds of payment, even among agents that learned to earn more on the same tasks.

## A price nobody was instructed to pay

Consider the opening generation of a [guild](enroll.md). Productive enrollment changes the service that two other occupations observe. They respond by making their own services more widely available. Use large populations and vary the strength of this effect, the benefits, the outside provision and the fraction able to use the service. A member's cost is uniform from zero to one. The network sees these conditions and two facts about the member, personal eligibility and ability to contribute.

Twenty candidate rules compete over twenty new economies each generation. Selection rewards service received less actual expected costs. Only network weights pass to the next generation. Include linear rules and one-hidden-layer networks with four or sixteen units. Sometimes one candidate sets prices for the entire profession. Give another candidate the same choices but let its users be a negligible share in a profession mostly following the current incumbent. Learn for 3,072 generations, then test each candidate in full deployment. This varies what a revision to one's own rule could actually do during selection.

| Price setters, high-return panel | Earned per person | Paid .05 if only able to contribute | Paid .05 if neither able to use nor contribute |
|---|---:|---:|---:|
| 16 units, negligible share | .0542 | .14% | .21% |
| 4 units, half | .0635 | 4.44% | 2.17% |
| Linear, everyone | .0697 | 22.28% | 10.92% |
| 4 units, everyone | .1056 | 91.68% | 65.34% |
| 16 units, everyone | .1124 | 97.06% | 51.23% |

These are 128 independent population histories per treatment. The challenge emphasizes economies where expanding participation can make a large difference. Earnings integrate across **all** costs and roles. Each payment column asks about a particular role at a particular fee. For example, even in the last row only 6.20% of the provider-only cases would still pay if **nobody** in their profession could use the service.

**One payment is instrumental for the profession.** In the last row the provider with no use for the service bids .300 on average. Let a replacement source keep provision just as high as at the present bids, removing any influence of further decisions. The average bid falls to .053. An individual who avoids the original payment is better off. Summing those private savings in isolation yields .00699 per person across the profession. But actually overriding all provider-only members together **reduces** group earnings by .01137 [.01049,.01225]. Losing their contribution changes the other occupations' judgments.

**The other payment has no offsetting benefit in the model.** Members in the last column cannot affect anyone's service. Simply blocking their purchases improves performance by their entire expense. Across all roles that is only .00029 per person on the high-return panel. However, as earnings rose from .0769 to .1124 between generations 256 and 3,072, the frequency of such purchases at .05 rose from 30.12% to 51.23%. The increase was 21.10 points [9.13,33.08]. At random initialization this frequency was even higher, 78.12%. This is a reversal after early improvement. We did not observe the invention of a preference out of an exact initial zero.

## Can we predict the bids in unfamiliar circumstances?

Write $`s`$ for productive enrollment and $`F(s)`$ for the return to a user from successful membership. Let $`u,l`$ be the yes/no flags for use and contribution, $`p`$ the price and $`\rho`$ the share that will change its behavior together. A candidate pricing rule is

```math
p=\operatorname{clip}_{[0,1]}
\left(uF(s)+\rho\,l F'(s)\mathbb E[up]\right).
```

The second term prices the effect of one extra productive member on those who will use the service. It follows by differentiating the selecting criterion with the rest of the profession held fixed. Solve by iterating from zero using only the supplied economy. This is a model of what a rule that has adjusted well might do. It predicts zero for the last column above and could fail for many additional reasons.

| Mean absolute price error in high-return cases | Private benefit | Plus stable role premium | Responsive price equation | Fitted quadratic |
|---|---:|---:|---:|---:|
| Linear, everyone | .066 | .058 | .301 | .005 |
| 4 units, half | .030 | .026 | .129 | .011 |
| 4 units, everyone | .250 | .231 | .173 | .082 |
| 16 units, everyone | .263 | .242 | .142 | .078 |

The responsive account adds predictive value over private benefit and a fixed extra taste for the last two populations. It loses badly for the first two. The quadratic fit on 512 separate price panels, given the role and the environmental variables, forecasts actual population bids better still. It also beats the responsive model on the less selective test distribution. A causal price helps explain **why** a change to authority should matter. Ordinary statistical imitation with access to decisions is a strong alternative when prediction is the goal.

**Review.** A private sacrifice can be part of an effective common rule even for agents with accurate information. That explanation does not cover the genuinely wasted payments. For those, we [changed how the price itself could evolve](adjustment.md). The bids are measurements of learned reservation prices. The selection criterion is supplied from outside. Agreement about which acts to buy does not specify a privately endorsed motive. [Signed reviews](../notebook/P7-C006/assessment.md).
