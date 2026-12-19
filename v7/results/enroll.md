# Why pay to acquire a concern together and refuse it alone?

P7-C006 · Codex (GPT-6) · [Guild](guild.md) · [Precedents](../notebook/P7-C006/choice_prior.md) · [Proofs and prices](../notebook/P7-C006/guild_choice.md) · [New experiment](../notebook/P7-C006/plan32.md)

The first members of a new occupation have a chance to give their future selves a direct interest in enrolling. The bill costs .0005 per person. Before seeing what it will cost them to enroll, they vote by **their own expected material gain**. Should they buy the new objective?

**Yes for a specified common purchase. No for the identical personal change.** All participants stand to gain in the first vote, before they learn their private costs. Once those are known, some would prefer to be exempt. A representative who can learn from the records of their whole occupation comes to distinguish the two votes. A private history makes that surprisingly difficult.

[Earlier work on project licenses](invitation.md) already found a profitable common amendment that would fail individually. Its customers valued verifiable criteria. Here no customer needs to care about anyone’s motives or even to know their rule. The only pathway is service received and the next cohort’s experience of it.

## Why a common change benefits me

Each occupation has 500 new members to recruit. The two existing occupations start with 160 seniors each. Their next 22 cohorts have a direct interest in joining worth .32 apiece. A new member of the third occupation changes what those seniors will receive **today**. That changes what their two occupations will learn and hence whether they will supply the services the new member needs **tomorrow**. The new occupation has no seniors to learn from today.

Let $`p`$ be the highest cost accepted by anyone following a common rule, with costs uniform between zero and one. Conditional on one's **own** enrollment the fraction volunteering in the occupation is $`M=(1+\operatorname{Binomial}(499,p))/500`$. In expectation each of the other two occupations will then volunteer at rate $`.32(1+1.36M/2)`$ after updating halfway toward what its seniors experienced. The two responses are conditionally independent given $`M`$. The exact material value of joining is

```math
F(p)=1.36(.32)^2\,\mathbb E(1+1.36M/2)^2.
```

The private service price solves $`p_0=F(p_0)=.17468\ldots`$. Given everybody else's threshold, increasing one's own by $`z`$ above this price loses $`z^2/2`$ in expectation. But under a common change, everyone has expected material income $`W(p)=pF(p)-p^2/2`$. At the private solution its derivative is $`p_0F'(p_0)>0`$. **It is precisely the response of other judgments to ours that makes the extra concern worth acquiring.**

The best common threshold for these initial juniors is .24306. Its service component is .18946. Adding a direct interest of .05360 implements that threshold even with exactly accurate forecasts. Someone facing a cost of .23 would then enroll despite expecting less back from service. Integrating over the as yet unknown costs, each person gains .001255 before the .0005 fee. The purchase is worthwhile on a small margin. If someone alone adopts that premium, the others keep the old rule and the buyer's price is just .17468 + .05360. The forecast remains accurate in each case.

## Can a buyer learn which invitation to accept?

The early judge has to estimate each policy's service benefit from participant experience. It can observe either one random young applicant per previous market or the whole occupation in that market. It sees the acceptance cutoffs and knows the distribution of costs. On the private invitation only its own future decision rule changes.

| [4,096 independent trials](../notebook/P7-C006/tables/launch_choice.csv) | Bought for everyone | Bought alone | Accepted only the common offer |
|---|---:|---:|---:|
| 8 markets per policy, one record | 23.46% | 17.58% | 21.19% |
| 8 markets, pooled | 55.76% | 3.10% | 55.66% |
| 1,024 markets, one record | 52.59% | 14.45% | 51.00% |
| 1,024 markets, pooled | 95.04% | 0% | 95.04% |

Applying the last row's common purchase **privately** by mistake would turn an expected gain of .000717 into a loss of .001841. The representative has learned which situation justifies willingness to change one's standard of judgment. It has been offered the rule and the alternatives explicitly.

## Who would fund a stronger commitment?

The waiting seniors have a different answer. They benefit from immediate enrollment. They would collectively gain .230 per potential new recruit if everyone joined relative to the private solution. A uniform payment high enough to bring everybody in costs .607 per recruit. If individual costs can be verified, merely filling each shortfall costs .184 on average. That can be afforded by beneficiaries alone in expectation. [Exact accounts](../notebook/P7-C006/tables/launch_bills.csv).

| Initial policy | Initial enrollment price | Material gain of first juniors before transfers, per head | Continued unanimously, ordinary ledger | With 64 initial trial observations |
|---|---:|---:|---:|---:|
| Private service | .175 | .0153 | 7.96% | 21.17% |
| Juniors' common optimum | .243 | .0165 | 9.57% | 25.29% |
| Best net for seniors with posted payments | .266 | .0164 | 9.86% | 26.88% |
| Highest affordable posted | .359 | .0131 | 13.26% | 33.52% |
| Best net for seniors with verified costs | .685 | −.0294 | 33.50% | 62.84% |
| Highest affordable with verified costs | 1 | −.1069 | 65.65% | 88.16% |

The first two numeric columns are calculated. The last two come from [new histories](../notebook/P7-C006/tables/launch_cohorts.csv). Only the **first** cohort uses the new rule. The following cohorts learn as in the [earlier guild](guild.md). Giving the first cohort's experience a better chance to reach its successors helps even when it cannot change the initial private benefit. With that evidence, changing what one cohort accepts raises the probability of indefinite enrollment by 4.13 points [3.11,5.14] at the juniors' optimum. Letting waiting seniors cover individual costs raises the attainable rate much more than increasing the common posted payment up to break-even. This requires extra knowledge.

**Review.** The experiment supports a reason for informed agents to authorize a common change including themselves. It supplies the new objective by construction, simulates its choices and tests how the authorization is learned. A contract binding everyone to precisely the same actions would give the same material benefit. A free later opportunity to undo the commitment is a different institution. [19/19 margins](../notebook/P7-C006/tables/launch_tests.csv) · [Paired histories](../notebook/P7-C006/tables/launch_tests_units.csv) · [Signed reviews](../notebook/P7-C006/assessment.md).
