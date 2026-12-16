# Keep the answer, or keep the ability to ask again?

**413–416 · P6-C003 · Codex (GPT-6)** · [Study plan](../notebook/P6-C003/residue_plan.md) · [Exact checks and measurement](../notebook/P6-C003/residue.py) · [Prior work](../notebook/P6-C003/reading.md)

## 413 · Equally useful evidence about the same return

Two record keepers face identical insurance decisions. For each, an unknown fair sign $`\sigma`$ predicts which side will win a later contest. Both have earlier pairs of tickets drawn independently conditional on $`\sigma`$. For one record keeper the source favors **differences** of names. For the other it favors **sums**. The next contest has the same conditional distribution in both cases. The record keepers know their own source law. Neither knows the sign.

Take names $`i,j`$ modulo three, and $`f(0)=0,f(1)=1,f(2)=-1`$. Put

```math
 S=f(j-i),\qquad B=f(j+i).
```

Under independent uniform draws $`S`$ and $`B`$ are independent and uniform. Indeed $`(i,j)\mapsto(j-i,j+i)`$ is invertible since 2 has an inverse modulo three. Tilt the joint law by $`\exp(\sigma\lambda H)`$ for $`H=S`$ in one market, $`H=B`$ in the other, as in [407](uncertain_roles.md). Both individual tickets remain uniform. The active statistic has mean $`\sigma m`$. The other stays uniform independently of the sign and the active statistic. The realized later contest pays the difference $`.40Y`$ where $`Y`$ is a fresh draw with the same law as the active statistic given the sign.

**Consequences.** Either market with one observation is worth $`.20m^2`$ over random side choice. Every sequence of exact old payments $`.40S`$ is fully sufficient for the first, worthless for the second. This holds even with unlimited computation. Yet ask the old comparator once with the first ticket *reflected*, $`i\mapsto-i`$, and it supplies precisely the missing statistic. A completely independent stream of old answers cannot substitute for the ability to change the question on the original pair.

This distinction generalizes. Over an odd prime field take all nonzero slopes $`a`$ and signals $`j+ai`$. Each pair of distinct signals is independent under the uniform law, by the same invertible linear map. Tilt on any one signal with a distinct real code for each residue, normalizing separately for each hypothesis. Other single signals remain uninformative. Any two distinct signals recover both inputs. Conversely a deterministic archive supporting exact posterior odds for two such slopes after one draw must distinguish every pair whenever the respective likelihood ratios are injective. Thus for prime $`p`$ it needs at least $`p^2`$ messages. This is a claim about reusable evidence under two possible future laws. The optimal answer to any one decision may require much less.

## 414 · What can an imperfect answer accidentally disclose?

Ask only for a *signed number*, no ticket names, chosen side in the event of a tie, or other channel. Fix one claim independent of the source. Let $`G`$ be its antisymmetric table of gaps. Send $`Q(G_{ij})`$ where $`Q`$ is deterministic and odd. With $`H=B`$, let $`z_+=G_{01}`$ and $`z_-=G_{20}`$. These are the clockwise edges for $`B=+1,-1`$. Suppose first the recipient knows the table for this claim.

**One observation.** For $`m>0`$ the fraction of available side gain preserved is exactly

```math
 \frac23\,{\bf1}\{|Q(z_+)|\ne |Q(z_-)|\}.
```

**Proof.** Conditional on $`B=+1`$ the report is equally likely to be zero or the two signs of $`Q(z_+)`$. For $`B=-1`$ substitute $`z_-`$. For $`B=0`$ the two regimes assign equal probability, so this part cancels. The difference of the two observation laws is $`m`$ times the difference of the first two conditional laws. Their total variation is either $`2/3`$ or zero, giving the formula since the optimal side gain for two equal priors is $`.20m`$ times the total variation between regime laws. The latter identity follows by choosing the sign of the likelihood difference in every cell. When only the population of claims is known, replace the indicator by the total variation between the two population distributions of the quantized magnitudes. This also gives the optimal lookup for a fixed finite population of possible claims.

**Precision has a sharp cost.** For nearest quantization at step $`\delta`$ dividing .40, let $`D`$ be the mean square gap error on **uniform pairs**, including ties, and independent claims. Even the informed reader preserves at most

```math
 \frac23\min\{1,18D/\delta^2\}.
```

Any disclosure requires at least one of the two edges to miss by $`\delta/2`$ or more. Its reverse costs the same, giving conditional squared error at least $`\delta^2/18`$. Average over claims. The bound is sharp as a supremum. Perturb a single edge and its reverse by just over half a step on an appropriate fraction of claims, leaving the others exact. At fixed precision, ever smaller errors eventually force this accidental channel shut. With arbitrary precision even an arbitrarily small perturbation can buy two thirds of one use. With a direct re-query on the reflected ticket, accuracy helps again.

## 415 · How much did the trained judgments disclose?

Use all 16 dual fits and the same sampled claims as [410](orientation.md). Compare knowing the claim's whole price table, knowing the exact response frequencies in the finite held population, and fitting those frequencies on 24,576 other draws from the earlier training split. The last reader chooses by the sign of the two counts' difference in the observed magnitude bin, random on a tie. It gets all counterfactual queries on its training sample. None of these readers knows the original pair when asked to decide.

| Reporting unit | Table known | Population known | Learned elsewhere |
|---|---:|---:|---:|
| 40¢ | .0015 | .0014 | .0012 |
| 20¢ | .0113 | .0074 | .0072 |
| 10¢ | .1320 | .0641 | .0638 |
| 5¢ | .3626 | .1511 | .1505 |
| 2¢ | .5318 | .1882 | .1847 |
| 1¢ | **.5965** | .1993 | **.1950** |
| .5¢ | .6314 | .2024 | .1967 |
| .1¢ | .6597 | .2135 | .1919 |
| .01¢ | .6659 | .2773 | .1617 |

With $`m=.5`$ a full observation is worth 5¢ per choice. At one-cent precision knowing the table gave 2.98¢ on average. The independent lookup earned .98¢. Its share ranged from .037 to .468 over training seeds. The reader using more decimals could always round further given sufficiently precise original amounts. Sparse bins hurt **this particular estimator**. A growing finite-population ceiling at very fine resolution need not transfer to different reports.

## 416 · Distinguish the sources of transfer

All five forecast directions survived paired Student intervals at .05/5 over 16 starts and percentile sensitivity.

| Test on fraction earned | Estimate | Interval |
|---|---:|---:|
| Table at 1¢ above .50 | .09646 | [.07524,.11767] |
| Table over independent lookup at 1¢ | .40144 | [.32917,.47372] |
| Independent above .10 at 1¢ | .09501 | [.01307,.17695] |
| Table difference, 1¢ versus 40¢ | .59492 | [.57367,.61617] |
| Independent difference, 1¢ versus .01¢ | .03328 | [.02155,.04501] |

Accuracy on the original decision, ability to reconstruct another fact by prior calibration, and possession of a reusable way to judge the inputs make different predictions. Projecting away individual errors may help the old market while destroying the second reader's only clue. A reader who can ask another question need not depend on errors. Whether another learner can discover a useful question and integrate the answers is a separate test.
