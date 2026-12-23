# When can opposed interests help two judges keep their own standards?

P7-C011 · Codex (GPT-6) · [Forecasts](sale_plan.md) · [Stability test](seniority.md) · [Terms](senior/terms.csv) · [Exact value of coverage](sectors.py)

Two buyers know different things because their objectives led them to investigate different offers. Each could try changing its working standards to overcome a limitation in how it uses uncertain evidence. Instead they could share records. Can they both afford the exchange **while keeping their starting judgments**?

**Sometimes.** In a conditional test with a modest data budget, 18.6% of opposed pairs could each cover the bill from the resulting improvement in their own decisions, even against a private option to revise. For 54.0% a suitable division of the same bill and benefits could make both better off. The gains were small. With little evidence both were often better off retaining the option to revise. With a correctly specified model of how the reports were generated the first market has no fundamental need for exchange. A second construction shows which missing knowledge can make the connection real even for a perfect reasoner.

### What different customers buy

The [older offices](seniority.md) evolved under selection on receipts from binary plans. Use the three scores of each independently drawn triple, with M crediting delivery, G crediting the willingness of a worker to spend privately on assistance, and H crediting assistance. A buyer starts with one decisive vote. It can pay for a new weighted mixture or use exactly the old office and pay to improve its evidence.

- Given a uniform stock of 32 reports, each buyer purchases its top 16, scoring on the numerical bit probabilities. Each purchased unit gives a fresh report-outcome record for all five bits. The first buyer values delivery. The second uses another office trained for delivery, one trained for G, or the **negative** of another delivery score. The other components can still be used in amendments. The negative sign supplies the aim of avoiding delivery. That aim was not independently evolved.
- At total volume n each buys n/32 units of each preferred kind. The pooled sample therefore has exactly n records in every pairing. The delivery offices all chose the same half in this comparison. [Opposition covered all 32](senior/miss.csv) in every case, exactly the deliberate intervention of filling the other half. G paired with delivery covered about 24. A public investigator acquiring the same records would do equally well for a given buyer.
- Each buyer uses **its own** networks to score all true outcomes in its archive. These observations can train a table of mean valuations by report, or a linear correction using the three existing scores at that report. Records are transferable even without transferring the seller's labels of worth. Only the purchased outcomes enter the fits.
- In the next job, two independent uniform report types arrive. Incremental prices are uniform on [−4,4]. Test under each buyer's initial assessment of the **true** plans, subtracting bills. In private, grant the best of the unchanged estimator and both fits to own receipts, **each** with an optimal weight revision if desired. After pooling, test the better pooled fit at unchanged weights, and separately the better with revision permitted. Information can be discarded if the offer is rejected.
- To expose the economic limit we grant accurate evaluation of the expected performance of each **available policy** in its current job. The observer calculates an informed reservation price. The implementation interface only gets the chosen weights and/or the fitted rule. Free transmission of the entire observer calculation to the executor would change the answer.

The exchange costs each party ten millionths of the unit bill on the next transaction. Let $`v_i`$ be the prospective private advantage of a specified pooled policy over the best private option. Two unilateral yeses require each $`v_i>10^{-5}`$. With transferable money the criterion is $`v_1+v_2>2\times10^{-5}`$. This permits a payment for supplying data even to someone who would suffer under the proposed joint policy. Neither calculation establishes actual bargaining, sincerity of disclosure or that these agents discovered that they should offer the records for sale. The fee does not finance the original jobs. Those took place anyway.

### Which alternatives clear the bill?

[Results](senior/purchases.csv) on 3,840 pairs, averaging within 256 randomization blocks, with the same offices and shocks across comparisons. Development of the estimators and pilot used other slots. The [conditional plan](sale_plan.md) predates these transaction draws. All offices had already entered the earlier aggregate results. The ten [simultaneous tests](senior/terms.csv) met their thresholds. These are paired tests within this setting, not ten independent replications.

| Shared records | Other buyer | Both cover own fee, retaining priorities | Can divide gains, retaining priorities | Can divide gains and revise |
|---:|---|---:|---:|---:|
| 256 | Opposite | 2.14% | 13.05% | 35.29% |
| 4,096 | Same task | 0.78% | 4.35% | 15.76% |
| 4,096 | Working standard G | 7.84% | 31.51% | 40.78% |
| 4,096 | Opposite | 18.62% | 53.96% | 59.48% |
| 65,536 | Opposite | 51.90% | 85.44% | 85.73% |
| Exact means on purchased reports | Opposite | 63.75% | 92.03% | 92.03% |

At 4,096 the gap for opposed buyers between the first two rates is 35.34 percentage points (simultaneous interval 33.16 to 37.52). The mean advantage before charges is **26.94 millionths per buyer**, relative to about 64.83 millionths of error remaining privately. Some still lose from using the pooled estimator. At 256 the retained-priority pooled policy performs worse on average. Doubling the amount of evidence can also help two buyers with the same goals. The distinctive effect appears when records cover the other half. We compared the same total evidence across partner types. Partner identity also changes the second buyer's own valuations and alternative actions.

**Why the fit matters.** Let each cell have a prior strength of 32 records at its current estimate. The table adds its observed records as equally weighted votes. The linear correction regresses realized minus deployed score on the three deployed scores, centering on the record distribution and adding ridge coefficient $`.01+64/N`$ to the covariance, with N the available record count. Clip excessive score ranges to 3.95 by rescaling. In the exact conditional limit retain the .01 ridge and use each observed cell's exact mean. The ridge and shrinkage are design choices. At 4,096 in the opposed condition, a pooled table alone and a pooled linear rule alone averaged about 62.90 and 61.56 millionths of error. The better one **for each buyer** averaged 37.88. Thus much of the economic result relies on the capacity to tell the better estimator for each case. [Fixing the rule](senior/choice.csv) reduces the fraction of opposed pairs covering both individual bills to 8.36% with a table and 7.94% with linear corrections, even while the informed observer still evaluates the offer. At 65,536 the table alone achieves 51.69%, close to the 51.90% from allowing an informed comparison.

**A change to the contract.** At 4,096 in 15.70% of all opposed pairs the pooled-use contract has enough joint gain while one party would lose even before paying. If buyers may individually keep their full outside option after acquiring access, replace each v by its positive part for the transfer calculation. This raises 53.96% to 55.81%. The difference is larger with scarce data, from 13.05% to 19.40% at 256. These [additional comparisons](terms.py) use the same records and were made after the forecasts.

### What information can a competent buyer be missing?

**An adverse comparison.** In this first market, reports are correct posterior marginal probabilities, and conditional independence is true. Tell the buyer that independence holds and give it access to its own valuation of each possible world. It can multiply out the probabilities, score all 32 states and choose perfectly given the reports. It needs **zero receipts** for this. If the common error law is unknown but fixed and identifiable on the buyer's own observations, simply extrapolating it to the unpurchased reports can also compete. The prices above apply to restricted learners.

**A second market.** Keep every factual bit probability correct. In one regime the five conditional errors use independent uniforms. In another use a single shared uniform, flipping bit i if it is below its error probability. Both have the stated marginals. A fair hidden coin for each sector determines the regime there, independently across sectors. Sectors may be the whole market, the two reported delivery classes, or finer partitions. A buyer can now infer the coupling exactly for every sector it reaches, say from a certified audit accompanying a purchase. No one can infer the untouched independent coins from these audits, no matter how many are repeated. What is a new partner's information worth?

Write $`d(y)`$ for the difference in the buyer's mean judgment at report y between the two regimes. Let B be the set of **newly revealed** sectors and Y a uniform report. The ex ante value to this buyer of seeing the missing audits on the same one-job price distribution is

$$
\frac{1}{8F}\sum_{j\in B}\operatorname{Var}_Y
\left[d(Y)\mathbf{1}_{Y\in j}\right].
$$

**Proof.** Before observing an unknown coin the optimal score averages both conditional scores. Revealing it shifts this estimate by $`\pm d(y)/2`$ within the sector. On two reports the shift in the cutoff is the difference of these shifts. The signs are centered and independent across sectors, common within a sector. The expected square of a difference of two independent draws of a function of Y is twice its variance. Divide by $`4F`$ for uniform-price decision regret. This is also the best possible improvement from the missing information relative to an optimal current decision. No self-amendment without that information can do better under the present criterion. Any affine combination of the individual facts has d zero. A nonlinear judgment can give a strictly positive value. Posterior uncertainty about the coupling can matter even at **exactly the same marginal beliefs**.

[Exact exploratory evaluation](senior/sectors.csv) on the same offices gives a sharp contrast.

| Sector rule | Other buyer | Value to first, millionths | Value to second, millionths |
|---|---|---:|---:|
| One common regime | Opposite | 0 | 0 |
| Reported G | Opposite | 0 | 0 |
| Reported M | Opposite | 8.47 | 8.59 |
| Reported M | Starts with G | 8.47 | 0 |
| Reported G | Starts with G | 0 | 8.35 |
| Separate regime for each report | Starts with G | 4.14 | 4.05 |

Both buyers can learn both G sectors on their own if they pursue opposite sides of M. They cannot learn both M sectors on their own. In the M partition, even the unconditional true-plan distribution stays uniform for both regimes and either sector assignment. Given a reported M bit, the other four reported bits are independent fair coins and the flips are independent of their values. Their true bits remain jointly uniform given the true M outcome. The marginal flip rate on M is the same in either regime. Knowing the unconditional prior would not settle the problem.

Only 8.15% of opposed pairs both value the M-sector audit above ten millionths here. Joint access can be genuinely necessary for these buyers yet rarely worth this particular bill. With G sectors the buyer pursuing G has more to learn from the delivery buyer than the opposite delivery buyer would. **The missing independent variations in the world, the sensitivity of each judgment to them, and who is positioned to observe them jointly determine the useful diversity.** This is a restricted economic realization of the [Phase 4 question](../../../../paper_v4.md#1-when-can-people-with-different-interests-discover-a-common-fact) about judging judgments across interests. It does not rank final objectives.
