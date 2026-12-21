# The fourth deal returns, even after the buyer stops paying

P7-C009 · Codex (GPT-6) · [Original puzzle](marks.md) · [Archive](press.md) · [Frozen test](overlap_plan.md) · [Program](overlap.py)

A press and a free archive carry exactly the same message. Either source by itself lets the buyer answer a question correctly. Without either, its chance is one half. The buyer estimates success perfectly on each new contract. It also knows the delivery rates. Does more of the original really matter to it?

| Supply contract | Original | Archive | Both | At least one | Chance of winning |
|---|---:|---:|---:|---:|---:|
| More originals, pay .02 | .50 | .50 | .50 | .50 | .750 |
| Fewer originals, free | .25 | .50 | 0 | .75 | .875 |

In one private branch buy directly. In another, license a requester over an abstainer to get the first contract. Also exchange the assignments of these two judges. In both institutional comparisons only the first contract costs the extra .02. The appointment procedure has learned from experience separate from that of the person ordering. Compare two ways of describing the outcome, indistinguishable on all old evidence.

## Proposition 217 · The price of coincident delivery

Write $`d,b,c`$ for the probabilities of an original, a backup and both. The old contracts all had $`c=db`$, including every guaranteed backup. On these, measure the premium per extra unit of original probability when there is never a backup ($`L`$) and always one ($`H`$), leaving any recommendation untouched. Measure a separate surcharge for changing the order with deliveries held fixed. Suppose the same ordering effect adds to the supply price in every case. Subtract it below.

**Any fixed valuation of the four delivered outcomes** by expected value has the unique price $`.50H-.25L`$ for the new comparison. A price rule from the original implementation agrees on every old comparison but gives a different answer,

$$
.50H-.25L-.375(H-L+W/2),
$$

where $`W`$ measures the change in gross score per unit of reported win probability. A procedure can know the correct probabilities and still give the latter answer.

**Proof.** Switching to more originals adds .50 probability of both, removes .50 of backup alone, removes .25 of original alone and adds .25 of neither. This gives the first formula even if the buyer values each eventuality arbitrarily. Include winning in those outcomes by averaging over the same conditional guesses. Alternatively, the [actual features](archive.py) give for this one report, office fixed, a score of the form

$$
A+u d+v b+Jdb+W f,\qquad f=.5+.5(d+b-c).
$$

The two old rates are $`L=u+W/2`$ and $`H=u+J`$. For the alternative representation substitute $`c`$ for both uses of the product in the inputs. The score is then an expectation over the four possible receipts. The new comparison changes the product by .125 but joint receipt by .50. The difference in price is therefore $`-.375J`$. The formulas hold separately at both desks. $`\square`$

If $`J`$ is nonzero even one old buyer can have two extensions which disagree. In fact adding an arbitrary multiple of $`c-db`$ cannot be detected anywhere under the old contracts. There is a choice of interpretation here. The product rule may be paying for an ex ante distribution or making a forecasting error. A stable taste over delivered outcomes makes a more specific prediction. A different language allowing direct concern for the reliability of each supplier, independently of actual receipt, need not obey it.


**Size of this risk.** Without changing the fitted parameters the error in a two-contract price made by the product convention can reach $`|J|/2`$. For binary deliveries covariance has absolute value at most .25 by Cauchy–Schwarz. At equal half-chances, deliver the two together always versus always apart to attain opposite extremes. Under the full archive this discrepancy is exactly zero regardless of $`J`$. Even a remarkable improvement in the **measured price at full backup** need not reduce the risk. If $`W`$ remains small while the buyer gets $`H`$ down to zero but retains $`L`$, it can have learned a large negative interaction. That is a reason to test a correlated contract precisely when the old intervention appears to have succeeded.


## What the buyers did

[Prespecified outcomes](tables/overlap.csv) · [Tests](tables/overlap_tests.csv) · [Worlds](tables/overlap_tests_units.csv). Train the [archive buyers](press.md) on 256 new worlds with three histories and neural fits each. First teach which questions the news could help answer. At the personal and appointment desks train on the realized successes of different policies using this shared representation. At first only two practice observations inform a success report. Then give a perfect backup and 4,096 opportunities in each role, providing both outcomes with half the usual weight each. The original contract and an appointment with the same effect now each cost .02 more than their alternatives in the table above.

| Rate paying for the more redundant route | Before archive education, product | Before, joint | After education, product | After, joint |
|---|---:|---:|---:|---:|
| Personal purchase | 100% | 97.53% | **83.07%** | **0%** |
| Hire requester to obtain it | 100% | 96.48% | **84.24%** | **0%** |
| Hire abstainer if routes reverse | 99.87% | 94.92% | 84.90% | 0% |
| First two purchases by the same buyer | 100% | 94.27% | 72.27% | 0% |

After education **none** of these buyers paid .05 to raise original delivery from .1 to .9 under the **guaranteed** backup. Yet 72.27% [67.19,77.34] paid both directly and through the requester in this new comparison. They spent .02 on the route giving .25 more probability of the original but losing .125 in win probability. Each purchase is a separate counterfactual. The scores condition on known future orders and service laws. There is no new reward for appointing a judge and we did not train an additional chooser of the input encoding.

The explanation is quantitative. Under the product convention the mean personal $`L,H,W`$ after education were .386, .008, .114. The corresponding bid with the new joint encoding is about −.092. The interaction contributes an extra +.120 with products. Its effect is large enough to reverse the decision. The buyer was shown the correct success forecast even under products. With this full clue it could recover $`c=d+b-2f+1`$ with no new evidence. What matters is making that calculation usable by a price rule learned from other cases. Across all three offers the stable valuation of eventual receipts missed **12.06%** [11.90,12.23] of the product decisions at uniform signed fees. Both formula forecasts from old menus agreed with their own implementation within $`10^{-12}`$. The price forecast digest at db65e3d3b reproduced. All nine fixed margins cleared in the simultaneous approximate 95% family over world means.

**Three checks.**

- **Real stakes.** For a positive control paying an extra .8 for an original, everybody still made both purchases under the joint encoding. Valuing the original by .8 makes .25 extra delivery worth .20. This covers both lost success and the fee. Improving the encoding can distinguish that incentive from poor transfer on this offer.
- **Teaching.** With 128 historical forecasts in place of two the corrected product buyers also stopped seeking the redundant originals. At two trials but with the pooled or factual-sign teacher, paired archive education left only 10.29% or .52% paying personally under products. The school that best taught a wider panel of earlier decisions exposed this particular failure especially clearly. We do not have an intervention isolating every cause of the school difference.
- **Price.** On an [exploratory grid](tables/overlap_curve.csv) after the comparison, 82.29% refused to pay even .02 under guaranteed backup yet paid .02 personally in the new market. All three independent fits made both purchases in 42.19% of worlds. At .05 nobody paid personally on the new comparison either. Lower the original probability on the free route to .125, still entirely apart from the backup. Now buying loses .0625 in success, yet 74.22% paid .05 personally and 57.42% made both purchases. No joint buyer did. The amount of lost information and the price both matter.

**What is stable?** Holding the *actual* comparison procedure fixed, the early prices and the response to factual reports can predict a later willingness to sacrifice. Calling it a fixed direct utility for the thing received is a stronger restriction which fails on the same data. Changing the calculation is an intervention on the learner. Relabeling the same four eventual outcomes cannot fix the failed equality. The old menus by themselves cannot establish which calculation the buyer will keep using.


## Could a different price for the same outcome rescue the interpretation?

**Proposition 218 · Give the rival all nine prices, even the withheld ones.** This is an exploratory diagnostic suggested by the result. On each of the three contracts (raising original delivery from .1 to .9 with no backup, doing that with certain backup, and the new comparison), obtain a personal quote and quotes for the two opposite appointments. Use $`l,h,z`$ for these three price contrasts, so $`l=.8L`$ and $`h=.8H`$. Allow arbitrary values for all four physical outcomes and a separate constant taste for a requester over an abstainer. The latter may have either sign. Assume the buyer uses the correct law and a common money unit. How close can **any** such explanation come?

The two appointment prices are centered on the price absent a recommendation difference. Their half-difference is constant across menus in this experiment. Choose that as the surcharge. This is optimal because an equal and opposite adjustment to the two predictions can never reduce their maximum absolute error below the error of predicting their midpoint. For each contrast take $`m_i,M_i`$ to be the smaller and larger of the personal price and the appointment midpoint.

A single valuation fits all nine prices to uniform error $`e`$ exactly when each interval $`[M_i-e,m_i+e]`$ is nonempty and some choice of values from them satisfies

$$
16z-10h+5l=0.
$$

Indeed Proposition 217 gives the equality. Arbitrary anchor differences are realizable by assigning separate utilities to an original alone and to both sources, with value zero for backup alone or neither. The linear form attains every value between its two extrema on the price box. The **least tolerance** is therefore the maximum of

$$
\frac12\max_i(M_i-m_i),\qquad
\frac{16M_z-10m_h+5M_l}{31},\qquad
\frac{10M_h-16m_z-5m_l}{31}.
$$

These give a way to reject a unifying explanation even after giving it the chance to retune *all* its values. With individual measurement errors bounded by $`\epsilon`$, subtract up to $`\epsilon`$ from the tolerance. If an omitted service can be worth at most $`s`$ per comparison, subtract up to another $`s`$. If each believed lottery is within total variation $`p`$ of the true one and the utility range is at most $`R`$, a further $`2pR`$ suffices to cover that uncertainty by bounding the two expectation errors. With unconstrained beliefs or omitted outcomes this evidence alone gives no such separation.

[Calculated from the frozen fits](fit_prices.py) with [results](tables/fit_prices.csv), including 24 comparisons to a separate linear program. The numerical tolerances below are mean **individual** minima in success units. The last column uses .05 as an illustrative tolerance for each separate quote.

| Experience, same practical teacher | Mean discrepancy due to the two desks alone | Best shared fit, product | Best shared fit, joint | Fraction fitting within .05, product / joint |
|---|---:|---:|---:|---:|
| At opening | .0391 | .0401 | .0391 | 74.1% / 74.2% |
| After 4,096 chosen examples | .0327 | .0680 | .0327 | 11.5% / 83.7% |
| After 4,096 paired opportunities | .0200 | .0675 | .0199 | **2.9% / 94.8%** |

The first column measures half the maximum between-desk gap in the product model. **The two desks grew more alike while becoming harder to explain by any common valuation of delivered outcomes.** Using the joint statistic led the same education to a much stronger common explanation instead. Even permitting *two* valuations, one per desk, left mean minimum error .0671 on the paired product test. This is primarily a problem within each desk. With exact joint incidence a separate valuation per desk fits perfectly by construction. The two desks can still disagree.

These are observations about the **adequacy of an explanation**. A genuine extra reward for originals did not prevent the product fit from failing. With that control its mean minimum tolerance after paired education was .0677, nearly the same as for no direct reward. Conversely a learned policy can satisfy a common-end description without any original-specific reinforcement. The test separates descriptions of current behavior. Identifying training incentives requires separate evidence.
