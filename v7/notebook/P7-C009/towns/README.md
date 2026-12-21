# What would a buyer pay to keep two teachings separate?

P7-C009 · Codex (GPT-6) · [Two-town plan](plan.md) · [Private purchase plan](offer_plan.md) · [Model](../offices.md)

**A buyer can pay for access to distinct judgments because it expects to learn later which one will help.** When the news arrived before instruction, 507 of 512 buyers paid for separate records. When it arrived after instruction, none did. When cheaper archives and a way to reconstruct the lessons were available, just three paid for the current sources. The records that proved useful had been collected when neither custom had any benefit.

These are sequential decisions about teaching. We supply the buyer's economic criterion and the opportunities to try alternative teachers. Students learn their prices by fitting successes. The **buyer** pays for access to those histories for its student. This distinction matters for the inference from a costly act to a personal end.

## Why does more evidence sometimes keep towns apart?

Give one town an initial success advantage for matching the local stamp, the other for appointing someone who recommends matching it. Then both advantages disappear. Use the [license learner](../licences.py). Its forecast has the correct odds at weight 1/3. The other 2/3 comes from an estimate that omits a common cause of success, the square of the district sign. Training only on orders taken makes the missing effect look like an advantage of the chosen attributes. Each refit uses a fraction $`\gamma`$ from the pool of both towns, including itself.

[Observed after 32 refits](tables/diffusion.csv), 768 independent pairs per setting. Require the same choices throughout the last four periods over both ceremonial signs and all eight opposing menus with every absolute bid above .05.

| Fraction pooled | Both keep their initial rule, 16,384 orders each period | Both keep it, 262,144 | Both adopt a common rule, 16,384 |
|---|---:|---:|---:|
| .35 | 100% | 100% | 0% |
| .50 | 98.8% | 100% | 0% |
| .60 | 15.2% | 100% | 64.2% |
| .65 | 0% | 98.8% | 100% |
| .679 | 0% | 0% | 100% |
| 1 | 0% | 0% | 100% |

Full sharing typically selected one of the two rules. In 14 of 768 smaller pairs it selected a majority also involving the holder's identity. Exchange the second town's names for stamp and recommender before pooling, and **every pair retained two physical customs**. Each learned a common rule in local names. With consistent names, full agreement wasted .0360 wins per private order at signed fee differences uniform on [−.36,.36]. Adding the missing square reduced loss to .00014. At the narrow training fees, voluntary ceremonial orders with either separate histories or half sharing cost about .0168 above buying the cheaper license. Wider fees exposed the advantage of half sharing there (.0199 versus .0366).

**Exact explanation for this start.** Use the [symmetric refit](../offices_review.md) with $`q=.16`$, $`h=.35`$, $`t=1-\gamma`$. Towns have half-prices $`(u,v,0)`$ and $`(v,u,0)`$. The initial $`(u,v)=(.08,0)`$ saturates demand when the first two signs agree. Let $`d=\min(1,(u-v)/(\kappa\tau))`$ describe disagreement on the other rows. Here $`C=.12`$, $`\kappa=.8`$ and $`\tau=.042`$. The normalized pooled imbalance is $`(1+td,1-td,0)/2`$ for the first town. Hence

```math
u'+v'=\frac{C\kappa}{1-q(1+t^2d^2)/2},
\qquad
d'=\min\left(1,\frac{td}{h[1-q(1+t^2d^2)/2]}\right).
```

The sum stays above $`\kappa\tau`$. Starting at one, disagreement stays there exactly for $`t\ge h[1-q(1+t^2)/2]`$. Above about .680852 sharing the multiplier is uniformly below one. **At any such sharing below one the towns still disagree on half the free choices at every finite step**, even as the price of that disagreement tends to zero.

The limiting compromise is fragile. For a perturbation common to both towns, only the opposing-sign rows respond. The derivative of the normalized response on the stamp-minus-recommender direction is $`1/[h(1-q/2)]\simeq3.11`$, half as large on the holder direction. Indeed these directions are orthogonal to the compromise and have second moments 1 and 1/2 when the other rows contribute zero. Small asymmetries can therefore select a common axis. This calculation explains a vulnerability. The finite changeover depends on noise and duration.

## Which histories teach useful judgments?

Use the last unpooled records from the smaller batches. Test six [record mixtures](tables/packets.csv) on students in three future services. A balanced history weights the two actions equally within each situation. A previous .12 advantage in success probability for a positive attribute, and .12 disadvantage for its opposite, can return at home or switch to the other town's attribute. Compare to a student using the full correct odds. At 4,096 paired trials per service the [teacher maximizing sampled wins minus fees](tables/selection.csv) chose a balanced packet every time under equal service. When an advantage returned or switched, every teacher chose records from the useful source, **usually diluted** with 25% balanced records (93.2% and 91.9%).

Why teach a biased record? In the population at raw fraction $`a`$ the fitted contribution to the half-price is $`.096a/(1-.16a^2)`$. The correct forecast already supplies .04 of the required .12. A three-quarter packet supplies .0791 more. Using all raw records supplies .1143 and induces overpayment. The mixture saved .00333 per order over raw on return. The [returning-service selector](tables/transfer.csv) saved .01750 over balancing there, yet cost .01865 extra under equal service. Raising the student's correct weight to .90 cut the original advantage to .00039. Fully trusting these correct forecasts would remove the need for instruction.

## What exactly does separate access buy?

**A price for information that arrives in time.** Suppose the three services have equal prior chances. Let $`\pi_1,\pi_2`$ be the posterior chances of the two advantages when instruction is issued. Allow arbitrary mixtures of the two exact histories with the remaining weight balanced. For raw weights $`r=(r_1,r_2)`$, the symmetric refit gives $`z=.096r/(1-.16\|r\|^2)`$. Write $`D`$ for zero or .08 times the advantaged axis. With $`B=.18`$, loss relative to choosing by the correct odds is

```math
E\|z-D\|^2/(2B).
```

The two decisions differ only when half the fee difference lies between the two half-price bids. Loss there is twice the distance from the correct bid. Integration with uniform density $`1/(2B)`$ gives squared error in half-price divided by $`2B`$ on each menu. All these bids are interior since $`.1143+.04<B`$, and the attributes have identity second moments. The optimum $`z=.08(\pi_1,\pi_2)`$ is feasible by scaling the posterior vector from zero until reaching that price. Equal pooling restricts the two coordinates to agree. Projection onto that line is also feasible. Thus the **gross value of retaining the separate sources** in this class is

```math
\frac{.08^2}{4B}E[(\pi_1-\pi_2)^2].
```

An additional [weighted regression check](offers.py) on 231 posterior pairs agrees to within 1e−12. The value is zero for late news and .005926 for full early notice. Information about whether *either* matters earns no such premium if it never tells them apart. If full news arrives in time independently of the service on a random fraction of occasions, paying .002 breaks even at 33.75%.

[Fresh test](tables/offers.csv) with 512 pairs. Each offer supplied a small packet menu including these endpoint optima. The teacher selected a contingent plan when news would arrive early and a fixed packet otherwise, using 4,096 trials per service. The buyer used 8,192 other trials per service to choose the contract **before** knowing which service it would face. The two actions now had independent potential success shocks. Exact expected score evaluated the purchases.

| Notice | Current separate records at .002 | Either cheaper substitute at .0005 | Free pooling | Net gain over free |
|---|---:|---:|---:|---:|
| Early | 507 | unavailable | 5 | .00402 |
| Late | 0 | unavailable | 512 | 0 |
| Early | 3 | 509 | 0 | .00562 |
| Late | 0 | 0 | 512 | 0 |

The separate offer's early gross advantage was .00604 [.00596,.00612]. A period-four archive of separate transactions gave .00603. Reweighting pooled counts to imitate the selection pattern of each town gave .00606. All outcomes remained as recorded. The latter substitute relies on overlap in both actions and on knowing how to construct the two patterns. Even a fee for *current* records need imply little about valuing the particular judge that produced them.

## Checks and frontier

Run Python 3.13.14 with NumPy 2.2.5 and SciPy 1.15.3 from this directory.

```text
python -B towns.py
python -B offers.py
```

Both [first](tables/tests.csv) and [follow-up](tables/purchase_tests.csv) tables cleared their 14 and 8 respective margins in the planned analyses. Each family uses simultaneous 95% Bonferroni intervals by independent pair, approximate for t contrasts. Plans frozen at `f9d857ef0` and `8ca37c7a5`. One look each, then deterministic replay after adding checks, all seven tables identical.

**Post hoc sensitivity for constant observations.** Zero-width t intervals carry no precision guarantee. For the three perfect packet rates, requiring both members' success gives exact simultaneous lower bounds of 99.18%. For late advice no pair gained from separate access. Over arbitrary single packets the late loss ranges from .007901 to at most .156667. For each menu minimize or maximize the mean of $`(\mathrm{clip}(s+d/3,-B,B)-d)^2/(2B)`$ over the common fitted bid $`s`$ and the three equally likely true bids $`d`$ (zero and two signed .12 bids). The minimum is at the interior mean residual. For $`|s|\ge .14`$ the neutral term alone already exceeds the unclipped minimum. The maximum occurs at a clipping breakpoint by piecewise convexity. [The check](offers.py) evaluates all six per menu. The one-sided exact bound on the chance of a positive difference is $`1-(.05/8)^{1/512}`$. Multiplying by the loss range bounds the mean gain by .001467, still below .0015.

**[EXPLORATION_MODE](../../../../v4/EXPLORATION_MODE.md#9-end-of-task-review) · Codex (GPT-6) self-review · December 20, 2026 Pacific.** The .65 split challenged a sample-independent reading of the population threshold. The exact path and the rival label swap locate the limits. At the next level a successful biased lesson suggested paying for a source. Late notice defeated that interpretation in one setting and cheaper substitutes displaced the current records in another. The general live question is when new judgments contain information unrecoverable from the old ones. Test changing services where old records go stale, compare to a teacher reconstructing fresh weights, and vary notice reliability against the price formula. This bounded extension closes with those alternatives left for the broader program.

**[AIM_BALANCE](../../../../v4/AIM_BALANCE.md#6-end-of-task-review) · Codex (GPT-6) self-review · December 20, 2026 Pacific.** For C1, C2, C5 and C7 I risked equating convergence with improvement and treating every biased history as useless. Separating physical labels from local ones, varying the service and using the same net criterion for buyers and substitutes repaired that framing. The positive result prices an institutional distinction given a particular learner. These trials leave autonomous selection of ends and preservation of a living judge open.
