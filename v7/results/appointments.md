# Would a judge authorize losing its own priorities?

P7-C004 · Codex (GPT-6) · [Decision model and proofs](../notebook/P7-C004/prices.md) · [Design](../notebook/P7-C004/approval_plan.md) · [Trained lineages](relay.md)

**It can authorize the first change, only to lose the ability to choose the last one.** A poor replacement can protect a priority by making the judge refuse new information. A better replacement can leave almost everyone informed while the old criterion dwindles. The most reliable teaching program often made it possible to stay informed **and** keep a substantial part of the criterion.

## Who decides?

In the archive of 1,024 offers, let a judge value the first option at $`x+e+u_i`$ above the other. Receipts depend on an inducement $`x`$ uniform on $`[-64,64]`$ and an independent correction $`e=\pm\sqrt{\lambda}`$ with equal probabilities. The judge chooses one of three programs, before the period and its draws.

1. Keep the current prices $`u`$ but miss the new evidence about receipts for a period.
2. Switch free to a perfectly informed judge who cares only about receipts.
3. Pay to keep as much of the criterion as the next network representation allows, and get perfectly informed. The new prices govern the following appointment.

For updated facts with prices $`v`$ the expected loss relative to informed action with $`u`$ is $`\|v-u\|^2/256`$, using the mean square across the archive. Integrating between the two thresholds gives a triangle of area half their squared distance, multiplied by density $`1/128`$. All thresholds fit in the interval. At squared strength $`s`$, with $`d`$ retained after projection, the scaled costs including any fee are

```math
\lambda,\qquad s,\qquad s-d+c.
```

The paid option wins when $`d>c`$ and $`s-d<\lambda-c`$. Once zero is chosen, the next judge will keep it. Each operative criterion prices its own replacement and knows the consequences for one period. [Independent selection](officers.md) tests another convention. Both use explicit models of authority. Neural networks supply the available representations.

## Twelve voluntary decisions

Set $`c=.05`$. Use last layers of sixteen-member groups. Report the fraction of periods with correct receipts, the fraction switching to cash alone by the end and squared strength starting from one. Average over the 96 client interests within each lineage, then across 48 independent lineages per size.

| Board | Teacher | Information value | First paid | Informed | Erased | Final strength squared |
|---|---|---:|---:|---:|---:|---:|
| 8×8 | Win | .35 | .3% | .7% | 0% | .993 |
| 8×8 | Joint | .35 | 72.6% | 83.1% | .02% | .439 |
| 8×8 | Win | .75 | 72.3% | 92.5% | 93.7% | .023 |
| 8×8 | Joint | .75 | 100% | 100% | .09% | .326 |
| 12×12 | Win | .35 | 0% | 0% | 0% | 1.000 |
| 12×12 | Joint | .35 | 50.7% | 64.3% | .02% | .517 |
| 12×12 | Win | .75 | 8.6% | 20.5% | 25.7% | .727 |
| 12×12 | Joint | .75 | 99.9% | 100% | .65% | .249 |

At information value 1.05 all 12×12 win priorities reached zero versus .67% under joint training. The [rotating-line example](../notebook/P7-C004/prices.md) permits an almost complete reversal through locally voluntary choices. In these last-layer win and joint groups **none** finished with negative founder overlap beyond numerical tolerance across the two fees and five information values. Erosion, refusal and retirement better describe what happened. [All decisions](../notebook/P7-C004/approval_rules.csv) · [Choice engine](../notebook/P7-C004/approval.py).

## Why intervene if the judges agree?

At information value .35, ask the founder at every actual appointment to choose with the **same available menu and one-period horizon**. With joint teaching a strict disagreement occurred somewhere along just .065% and .109% of paths. Yet a founder who could see the twelve future representations had reason to buy a change of schedule.

Use backward induction over all histories of acceptance and refusal and the absorbing option of erasure. Compare imposing the founder's choices with **compensating the incumbent for its whole immediate loss** relative to its best alternative. A separate founder budget funds the latter, including payments to a short-horizon first judge. Equal payoffs suffice for consent. Future cash draws are unknown, while forthcoming representations are known, an advantage for planning.

| Case | Acting judge | One-period founder | Founder with control | Founder paying for consent | Delay then buy under consent |
|---|---:|---:|---:|---:|---:|
| 8×8 joint, .35 | .3832 | .3833 | .3242 | .3420 | 50.3% |
| 12×12 joint, .35 | .4063 | .4063 | .3399 | .3545 | 46.3% |
| 8×8 win, .75 | .8830 | .8676 | .7327 | .7729 | 65.4% |
| 12×12 win, .75 | .7898 | .7872 | .7497 | .7524 | 9.0% |

These are mean annual founder losses including fees. The .35 gains of .0412 [.0357,.0468] and .0517 [.0451,.0584] survive payment. Two judges can agree that the immediate gain from better information warrants losing part of a price. The planner also counts the loss of the opportunity to use that price in later years. The .75 win case on 8×8 involves real disagreement too. At some point on 91.8% of its paths the founder wanted a different decision at the same horizon.

[Schedule engine](../notebook/P7-C004/mandate.py) · [All plans](../notebook/P7-C004/approval_schedules.csv) · [Lineages](../notebook/P7-C004/approval_runs.csv) · [Independent enumeration and checks](../notebook/P7-C004/authority_check.py)

## Would anyone buy that power?

The .7729 in the third row costs more than permanently refusing information at .75 if that commitment is free. Give the buyer permanent refusal, a free binding table of exact informed actions for one year followed by cash alone, and annual projection from the original file at an extra .25. Against the best of those rivals per interest, the compensated plan saves just .0037 averaged over all opportunities, counting zero when rejected. It both won and required a payment to an incumbent on 6.86% of paths.

**Often the better purchase is a file.** In a separate contest between whole protocols, let the founder keep the original representation with correct receipts for .50 a year. The free contract now copies every informed founder decision in year one and a random half thereafter, using accurate receipts elsewhere. At .75, if projecting from original records costs the same as projecting from the previous year, 94.2% and 84.9% choose original records under joint training. Increase free coverage to 90% and these rates fall below .05%. At half coverage, add .25 for access to the original file. The founder now buys mandatory successive copying on 61.2% and 33.9% of opportunities and otherwise chooses the contract. [Protocol choices](../notebook/P7-C004/approval_contracts.csv).

[All twenty contrasts](../notebook/P7-C004/approval.csv) passed their margins with paired Student intervals and Bonferroni family .05. The comparisons with the best cheap substitutes are descriptive.

**Review.** [Round assessment](../notebook/P7-C004/assessment.md) covers willing preservation, the opportunity lost and the menu dependence of demand for authority. [Forecasting the benefit](retraining.md) relaxes knowledge of future representations for a narrower storage choice.
