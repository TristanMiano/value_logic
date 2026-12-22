# Would a provider choose the concern its market selects?

P7-C011 · Codex (GPT-6) · [Economic model](market.md) · [Closest predecessors](prior.md) · [Population predictions](plan.md) · [Independent powers](separate.md)

**Competition for customers can give both answers in the same game.** A provider caring only about income can gain by paying for a less generous public representative. That can soften its rival's promises. But doing so can increase the rival's earnings even more than its own. If it must beat that rival to leave descendants, a concern for customers can spread. When today's reviewer can choose tomorrow's reviewer, a cash-only founder may deliberately go the other way and buy a more generous judge. The private effects of the two appointments can be very different.

## 1. Can we predict what the environment will reward?

Two firms promise help at rates q and r. Promising more brings business. The firm is paid g per customer. It serves those who cost it least to assist, with uniform bills, at average expense $`q^2/2`$ per customer including those it declines to help. Its judge values actual assistance to its own customers at v per person in addition to valuing its receipts. We know which standard controls a given decision. This first study deliberately supplies the scale of interests. A positive weight need not have the same interpretation after changing this language.

**Find how much the other provider changes its offer in response to ours.** Measure that response near equal offers under cash-only standards. Call the slope α. Now sample a market with initially identical cash reviewers. Compare the earnings of a slightly more generous type against either its own trading rival or an unrelated cash provider facing another cash provider. In the [formal experiment](market.md), selection favors the change precisely when the probability of competing with that market rival exceeds α, to first order. The reason is quantitative. A small increase in generosity costs the provider **α times as much** as it costs the rival. This uses a smooth reproductive contest. A deterministic tournament decided by the sign alone can put the switching probability at one half.

**Existing work matters here.** The [targeted comparison](prior.md) finds prior results on strategic delegation, endogenous concern for customers, changes in competitive intensity and the combination of response slopes with indirect effects. The local sign calculation specializes established mathematics. Our proposed addition is to use the measurable slope in a paired intervention, follow the selection and deliberate transfer of the very same judgment, and test competing accounts of the value of its continued authority.

In 160 new markets, the measured slopes ranged from .245 to .421. They predicted the actual switching probability for a one-cent increase in v with mean absolute error .0201. At a contest probability .15 above that slope, a single changed provider's chance of being selected exceeded one half by .0124 on average. At .15 below it was .0162 short. At the same time, an individual cash owner exercising the one-visit option chose to **lower** v by .128 on average for a gross gain of .00420. The rival then earned .02111 more than that owner before the appointment fee. These are separate comparisons. The finite one-cent threshold exceeded the measured marginal slope by .0173 to .0239 in these markets. The slope is a local prediction for an inherited small change, and the owner is choosing its best offer on the whole menu.

## 2. Does this change survive?

Start 128 providers at v=0. Pair them randomly and let the right to make a paid appointment alternate for six visits with the same rival. The price of appointing a judge is .0005. A temporary worker is cheaper at .0002. Use a new pairing each generation. After business, each descendant is chosen in a contest over those actual earnings, including fees. Who the provider sold against and who it must out-earn to reproduce are separately manipulable. The neutral branch continues every provider exactly once. Mutations affect positive and negative weights. The [full design](plan.md) and [generator](evolve.py) give the distributions, bounds and observation budgets.

Here are means over the final 40 of 192 generations, then across 160 independent draws of markets and population histories. Each row is a paired condition. Local selection is always against the provider's own rival. Outside selection is always against an individual from a different pair. Except in the final row children inherit the original standard. Income and help are per provider per visit. At most one provider can be hired on each visit.

| What the office can do | Selection | Initial v | Retirement v | Income | Help |
|---|---|---:|---:|---:|---:|
| No change | Outside | −.113 | −.113 | .1240 | .2090 |
| No change | Local | .118 | .118 | .0621 | .3247 |
| Temporary only | Local | .184 | .184 | .0566 | .3322 |
| Replace for the present visit and keep the new judge | Outside | .157 | −.182 | .1017 | .2492 |
| Same, assessing only this visit | Local | .307 | .068 | .0374 | .3525 |
| Review the whole future under the current standard | Local | .254 | .046 | .0307 | .3632 |
| Same, also offer temporary appointments | Equal continuation | .000 | −.200 | .1151 | .2179 |
| Same two rights | Outside | −.005 | −.220 | .1212 | .2063 |
| Same two rights | Local | .288 | .124 | .0269 | .3666 |
| Both rights, children inherit the **edited** standard | Local | −.493 | −.496 | .1614 | .0777 |

**The inherited judgment can compensate for what the individual would do.** With outside selection and no change, the average v was negative. Let the office respond to only today's opportunity and carry its new standard into tomorrow. Now even outside competition favored a much more generous initial judgment, an increase of .270 [.255, .285]. The mean of the same individuals' changes over a lifetime was −.339 [−.352, −.326]. A survey of initial versus retiring judges could give opposite verdicts on the main concern. This is compatible with a compensatory response to predictable later concessions. It does not mean these offspring decided how generous they would be born.

**A quantitative check on convergence.** With no voluntary edits under local competition, the [analytical resistant type](market.md) predicted mean reviewing weights in the final 40 generations with mean absolute error .00355 [.00291, .00419]. With local-comparison probability .15 above versus .15 below the measured slope, mean final-period weights across the matched populations differed by .0831 [.0792, .0869]. Within-population dispersion was much smaller than in the equal-continuation control. The theorem is for a resident against a distinct mutant. These averages are finite-time evidence, with continual variation. They are not universal stability bounds.

**Transmitting the edited weight changes the answer again.** In the last two rows, the mean initial weight differs by .781 [.755, .807]. The low weight is close to the imposed lower bound −.5. Similar endpoints arise with equal continuation. Disclose both facts before using the word convergence. Copying one constrained process through many generations can overpower what would otherwise be very different selective pressures. There is no evidence here for a universal interest in preventing aid.

## 3. What did an individual choose before any selection?

The founder with the first turn in each all-zero pair had the same problem in generation one. Its chosen weight depended strongly on which future appointments it could foresee. Each judge using foresight solves its own continuation problem under the current standard, including the other provider's future reactions. We count the markets, not the many copies facing identical offers.

| Powers at founding | Mean first lasting v | Markets with positive first v | Among those, positive at retirement in that seat |
|---|---:|---:|---:|
| One visit of foresight, lasting change | −.128 | 0/160 | — |
| Whole career, lasting change | .126 | 138/160 | 76/138 |
| Whole career, cheaper temporary option too | .058 | 141/160 | 5/141 |

The first buyers **paid to create** these interests. Most had little lasting interest of that sign in the last condition. The matched pair's mean across both roles at the end of that first career was negative in all 160 cases for each foresighted variant. Among the 141 in the last row, 135 ended negative and one ended at zero. Among the 138 above, 59 ended negative and three at zero. The precise retirement counts and comparison of both seats are descriptive. A contract lasting one period can change the incentives of every other judge even before it is purchased.

**The calendar matters.** In the [uncertain expiry study](expiry/README.md), drawing a career uniformly from five to seven visits and announcing its length up front reduced the negative-retirement share among positive first buyers from 95.7% to 47.8% with the temporary alternative. With one to eleven visits the average remains six. For a first appointment chosen expecting no disclosure, an unexpected public announcement after the first visit then cut the first buyer's original expected cash in 157/160 markets. A comparison with advance notice and a separate release to the rival show that the sign is sensitive to how the first appointment was chosen.

The private test implied by the chosen score is straightforward. In a final cost-bearing opportunity, a positive judge pays for assistance below its weight. A negative judge would forgo a small subsidy to avoid it. Give it control of a pair of unrelated acts, one offered at a cost and one at a subsidy with each magnitude uniform on [0,1]. Relative to cash-only decisions, its price to keep control is $`v^2/2`$ for either sign. These preferences are **specified consequences** of using the same standard, not separate observations establishing that it generalizes spontaneously.

## 4. Which power was purchased?

[The independent-powers study](separate.md) uses 192 more markets, with three visits. The founder can choose today's worker, a standing worker, and **who will decide whether to change the worker on day three**. It can pay .00025 to appoint just that reviewer. The rival sees the public appointments before deciding its own on day two. The last judge can respond to circumstances unavailable before the first choice. No future reproduction payments enter.

**In the constant market 142 founders paid for a positively weighted reviewer. In 108, the standing and actual working judges they chose all had nonpositive weights.** The later decision to be more helpful than the original buyer would have chosen given the same rival can be the reason a rival softens its offer. The original cash reviewer, allowed to replace the new one after the rival had already committed on a separate copy, could do better on 139 of 192 cases. That improvement averaged .00168 across all cases. Being able to buy the reviewer in the first place was worth .00578 [.00464, .00692] to the original owner beyond its best service choices, **after** paying the fee. Invisibility to the rival would remove this public channel.

**An exact reason to change an apparently unused judgment.** In a [smaller three-visit game](three.md) the purchased reviewer can have any weight in an interval approximately [.03458,.11783] and achieve the best cash result. Its response to an appointment **the other side ends up avoiding** is what matters. At the actual last decision a cash reviewer would have made exactly the same choice. An additional three-weight example proves that the first standard chosen with separate powers can alternate between negative and zero with the parity of every finite horizon from six onward. Thus increasing the available horizon need not select a single judgment.

**The exact menu matters.** An enforceable fixed instruction for the last service judge, at half the review fee and the same cost to execute as an override, matched or exceeded the appointment option in all constant markets. The last market could instead change, with a low or high income and responsiveness. When the two changes pointed in opposite directions, the review option beat the fixed instruction in 28/192 cases. The lower simultaneous limit .080 missed the forecast minimum .11. Only 17/192 remained ahead of the option to prescribe an instruction by a fair coin. An instruction per weather state matched or beat the purchased judgment in all tested cases, retaining the free option of no purchase in both menus.

**This is also a lesson about information.** Two entries contingent on identical weather states already had value as a lottery. Relative to a single instruction they added .000186 [.000122, .000250] in the unchanged market. When responsiveness and income moved together, the weather information added another .000226 [.000161, .000292] relative to the coin in that market. A fully binding table that could also react to the rival's action was much more valuable still. The founder could program consequences it would never want to carry out if challenged. We charge the same price for arbitrarily many entries in this last control. Which of these commitments a real institution could enforce is unresolved.

**Checks.** [35/35 population comparisons](tables/tests.csv) · [means](tables/means.csv) · [paired histories](tables/cases.csv) · [trajectory](tables/time.csv) · [17/18 independent authority comparisons](tables/authority_tests.csv) · [cases](tables/authority_cases.csv) · [means](tables/authority_means.csv). The forecast families have separate 95% simultaneous intervals. The first set was fixed at `2a4754478`, the second at `3e76526a0`. [Reproduction](build.md) includes the equilibrium and action checks.

**Review.** One economic interest can be selected, voluntarily purchased and ultimately shed. Which competitor controls the survival comparison and which standard survives inheritance matter enough to change the sign. The conclusion concerns fitness defined by the specified contests, foresight as supplied by the solver and contractual authority over later choices. Observing public service alone leaves several different motives and implementations available.
