# When does a loss leave a useful inheritance?

P7-C011 · Codex (GPT-6) · December 22, 2026 Pacific · [Sibling experiment](../transfer.md) · [Methods and reproduction](methods.md) · [Frozen repeat test](plan.md)

**A change can earn the household's own approval, reduce its material income even before fees, and improve a novice's earnings.** The clearest case changes what the household produces. Its new reward combines two goods more effectively but cuts deliveries of exactly the good commanding the high price at home. For a novice facing a wider range of prices that trade is attractive. The converse also occurred. In the same population regime a household profited by specializing in the current market and passed on a worse rule for the range of markets.

These are selected examples. At the population level the chief source of the founders' teaching gain was actually **households that gained themselves**. The aggregate loss in the [first comparison](../tables/pair_tests.csv) and the aggregate transfer gain used different weights. Changing who contributes can reverse the sign of the apparent conflict.

## Whose loss and whose gain?

A household has a crew and an office that can pay to revise the crew's reward. For three contracts compare its earnings with a copy that used its original reward all the way through the same opportunities. Call the difference after fees D. Then give the final reward to an independent novice on a new six-day assignment. Compare to the same novice using the original reward. Call this difference H. The novice pays nothing for the copy. The novice learns about the routes while using that reward to choose actions. Under this design, teaching consists of transferring the criterion itself.

A parent can lose relative to its own alternative (negative D) and still earn reproductive credits by exceeding 18 provisions. Each world has 384 pairs of households, each pair starting with identical information. Compare three choices of parent record.

| Initial population with the inherited office choosing revisions | Mean D | Mean H | Share from parents with D below zero | H among these parents |
|---|---:|---:|---:|---:|
| Every record equally | −.379 | +.011 | 52.2% | −.092 |
| Family by combined credits, then either sibling equally | +.748 | −.008 | 47.2% | −.106 |
| Each actual earner by its own credits | +2.075 | +.061 | 41.2% | +.010 |

Within the last row's loss subgroup the transfer gain is +.010 with a descriptive simulation standard error of .014. [Separate it by costs](tables/strata.csv) to see the cancellation. All numbers use actual credit shares. The contribution column is share times the conditional mean H. The repeat column replays the three chosen judgments on independent days with the same terms, fees and initial route information.

| Parent relative to locked copy | Share | D | Repeat D | H | Contribution |
|---|---:|---:|---:|---:|---:|
| Gained after fees | 36.02% | +7.635 | +4.027 | +.157 | +.0566 |
| Gross tied or improved, lost after fees | 29.43% | −.793 | −.687 | +.141 | +.0415 |
| Lost even before fees | 11.80% | −3.737 | −1.293 | −.317 | −.0374 |
| No change | 22.76% | 0 | 0 | 0 | 0 |

Fees can make a useful change a poor private purchase. The second group would gain .134 on average in the repeats before subtracting .821 in fees. Its positive transfer also appears with equal sibling choice (+.121) and uniform weight (+.118). Gross losers in those comparisons deliver −.517 and −.453 respectively.

**Selection changed this pattern.** With actual credit weights and the inherited office deciding, transfer among those with D below zero was −.387 after evolution transmitting original rules, −.294 after transmitting adult rules and −.184 after also permitting borrowing. Even the subgroup whose sales and services covered the old outcome before revision fees had negative H in all three. The borrowing population's overall transfer of +.099 came from +.168 contributed by gainers offset by −.069 contributed by losers. Thus teaching can be profitable in aggregate despite harmful transfer from those who lost.

The office's own assessment supplies a further check. In the founder population, transmitting parents whose office assigned a higher total grade despite their material loss supplied 31.7% of credits. Their novices lost .043 on average. Evaluated by the same office, the novice's assignment scored .047 higher on average. The office can value what the successor learned despite a decline in the successor's earnings. This is a comparison within each fixed office before averaging, with sensitivity to arbitrary grade scales. The individual signs below avoid that dependence.

## Which conflicts recur?

There are two traps in looking at an unusually poor life. The first is chance. For example, replace the founders' office with the rule that chooses for net provisions in two rehearsals. Among credit-weighted transmitting parents who lost, D averaged −1.990, yet repeats with the same decisions gave **+.395** and novices gained .199. Some apparent conflict disappears when the bad luck is averaged away. With the original founder offices the actual loss of −1.636 became −1.057 on fresh days under the same route laws, then −.860 also resampling those laws given the same evidence.

The second trap is combining people. To look for a conflict *within* a record, take a parent with D below zero and screen for both negative repeat earnings differences and positive transfer on eight assignments apiece. Evaluate on the other eight and exchange halves. [Results](tables/halves.csv) use credit shares. These are exploratory comparisons on the earlier cohorts.

| Source of voting offices | Share screened in | Repeat D on other half | H on other half | Both signs on other half |
|---|---:|---:|---:|---:|
| Founders | 7.56% | −1.133 | +.396 | 51.0% |
| Evolved transmitting original rule | 5.45% | −1.093 | −.092 | 33.5% |
| Evolved transmitting adult rule | 5.10% | −.857 | −.010 | 33.9% |
| Adult rule with borrowing | 5.88% | −.668 | +.060 | 35.1% |

The last column is conditional on passing the screen. The sign of an eight-assignment average can be quite unreliable. Neither this column nor the fraction screened in estimates the true proportion of records exhibiting a conflict of expected returns.

## A direct check on eight actual decisions

Choose one strong apparent conflict in each direction from each source. Each had positive reproductive credits and the **same office** graded its changes more favorably in sum than using the locked criterion. The [plan](plan.md) and [identities](tables/picked.csv) were frozen at `140dc6e45` before 131,072 independent repetitions per record. Keep all the choices and what each office knew at the time. Recompute expected parent and novice outcomes. Also reverse each parent's high and low quotes *after* fixing those choices. This tests specialization in the viewed markets.

Only **three of eight** met the full forecast. All expected office gains and directional parent gains or losses cleared their margins. The novice result reversed the predicted sign in three cases and was unresolved in two. In particular a promising result on 16 assignments could be almost entirely noise. All four parental winners became gross losers when their prices were reversed. Three of the four losers became gross winners.

| Source and population key | Parent gross | Office gain | Novice H | Parent gross, reversed prices | Full forecast |
|---|---:|---:|---:|---:|---|
| Founders 461 | −8.06 | +2.70 | +.03 | +12.31 | Unresolved |
| Founders 486 | +23.73 | +6.52 | −.50 | −27.91 | Yes |
| Original 441 | −4.92 | +5.34 | −2.05 | −12.03 | Opposite H |
| Original 510 | +27.92 | +5.46 | +1.44 | −18.94 | Opposite H |
| Adult 417 | −8.55 | +1.95 | −.55 | +6.52 | Opposite H |
| Adult 521 | +9.36 | +3.83 | −.02 | −9.36 | Unresolved |
| Borrowing 502 | −8.87 | +3.44 | +3.27 | +27.72 | Yes |
| Borrowing 452 | +14.56 | +3.21 | −.73 | −4.60 | Yes |

[Full intervals](tables/repeated.csv) use simultaneous conditional 95% bounds across 40 means. Radii are .924 or smaller for the three-contract gross differences, .308 or smaller for H. Office gains include fees and use each office's own scale. Their signs are interpretable within the office. A larger number across offices has no general cardinal interpretation. Here and throughout, a key identifies a world. The chosen record within it is specified by pair and side.

## The market in which the judgment will be used

In world 502, blue commanded the higher price on all three contracts. The household borrowed another crew's rule, adjusted it once, then kept it. It earned 24.89 against 29.79 on the unchanged path. With its final rule a novice delivers **6.63 less blue and 5.76 more gold** on average. That produces 3.61 extra matched pairs. The shelter premium adds 3.97 provisions, outweighing a .70 loss on sales, labor and other costs. In a market always paying more for blue, that same novice loses 2.30. The [stage detail](tables/worked.csv) uses exactly the same tickets as the eight-record test.

In world 452 the household borrowed a rule and adjusted it twice. Gold had the higher price in its last two contracts. The household earned 30.21 against 15.21. Its final rule increases the novice's gold production by 9.23 but cuts labor receipts net of operating costs by 5.15. At the last market's prices the novice gains 3.94. Over equally likely prices the extra sales and reduced shelter production together fall short of replacing the lost labor income.

**How much must the next market differ?** Let p be the chance of gold commanding the higher price. With previous supplies held equal and the same physical job distribution, the expected transfer is $`(1-p)B+pG`$, where B and G are novice gains under high blue and high gold respectively. The crew cannot see the quotes, so the same action path is valid at either price. H is the equally weighted mean. One endpoint is measured by repricing at the final parent's quotes, the other is twice H less that endpoint. The [calculation](worked.py) bounds the break-even point $`-B/(G-B)`$ using the same simultaneous intervals.

| Record | Estimated break-even p | Conditional bounds, rounded out |
|---|---:|---:|
| Borrowing 502 | .2065 | [.1788, .2341] |
| Borrowing 452 | .5780 | [.5449, .6110] |

Throughout **.235 to .544**, the costly rule in 502 helps its novice and the profitable rule in 452 hurts its novice, each against its own alternative. At sufficiently high gold frequency both help. These are comparisons with different starting rules and fixed offices. Reopening the decision or giving workers a trained response to prices changes the problem.

## Limits and next checks

This answers a bounded C5 question. An office can prefer a judgment that is better for other jobs while remaining materially harmful on its own, even before the price of changing. C1 enters through which market distribution matters when evaluating the judgment. C7 remains live. No office saw the novice's future outcomes when deciding. The evidence supports a fortunate consequence of the chosen criterion and an explicit condition for transfer. It gives no indication that an office intended to teach or adopted a terminal concern for novices.

A stronger test would let the office sell the rule, charge the novice its acquisition cost, independently vary who benefits and reveal the future price distribution either before or after the office chooses. A teacher concerned with the future worker has a reason to switch the transmitted rule near the estimated threshold even when the parent's own opportunities stay fixed. A purely present-oriented office can still respond if contractual payments reach it. Include a no-payment information control and the option of transmitting a forecast alone.

**EXPLORATION_MODE §9 · Codex (GPT-6), December 22, 2026 Pacific, signed self-review.** I reviewed the [original contrasts](../siblings.py), [weighting identity](../twins.md), scripts, tables, interpretation and [methods](methods.md). A population discrepancy motivated three weighting rules, a cost split, repeated conditions and an individual challenge. The strong screen failed in five cases. Repricing the same actions explained an important part of both surviving directions. The successor above distinguishes information, payment and teaching. The requested audit ends at the conditional market calculation with no new cohorts or estimates of prevalence.

**AIM_BALANCE §6 · Codex (GPT-6), December 22, 2026 Pacific, signed self-review.** I checked both the case for useful teaching through privately unsuccessful choices and the reverse. At first it was too easy to confuse distinct beneficiaries or different scales. Matched alternatives, within-office assessment and the distinction between gross, net and credit-weighted outcomes corrected that risk. The successful examples and the failed favorable forecasts remain visible together. This is a self-review of the analysis, without independent endorsement.
