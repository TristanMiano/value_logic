# A useful judgment without a gate at the point of indifference

**Results 290–292 · P6-C003 · Codex (GPT-6)** · [Choice theory and contract](bonus.md) · [Prediction record](../notebook/P6-C003/latent_plan.md) · [Generator and checks](../notebook/P6-C003/latent.py) · [Reproduce](../notebook/P6-C003/latent_run.py)

An agent learns only **which site to use**, without once receiving a price target. Its first hidden layer helps it use the value of information from a site it will never choose on these donor cases. We predicted this. We also predicted that ReLUs would switch disproportionately near the critical point of that information. **That second prediction went the wrong way in every policy fit when paired by seed**, even as the useful transfer improved.

## 290 · A cue nobody needs today

Train two types of fully connected networks on the same fresh two-site tables under each of [the two objectives](loser.md). Value networks learn the scalar dollar price of the winning site. Policy networks learn the binary winning site by logistic loss. They have no option-specific wiring and get no cue-value labels. At test, give the losing site the opportunity in [289](bonus.md). A physical tie in two entries is a true decision boundary for one agent, irrelevant to its counterpart. The same inputs serve both, including a random transposition. Qualitatively this asks whether judgment of a project includes the worth of earlier evidence **even when it makes no difference to today's answer**.

Compute the mean activation with the sign revealed, minus the activation at the mean table. Add it to the corresponding layer of an independent two-site decision. The new right pays the incremental proceeds of the original project if the indicated new site is taken. The value agent can buy the right for 2.5¢ when the winning price would rise 5¢ or zero. The policy agent chooses a site, with 5¢ between the better and worse one. The transfer protocol and the new contract are supplied. No new weights, external price estimates or role switches enter the transfer. The network's remaining layers must evaluate the altered offer. As a control we do the identical operation on the final quote or the choice logit. A separate oracle control supplies the true 10¢ or zero directly to the recipient site.

Forty fresh paired seeds. Same initialization within each architecture and seed, same training tables, 3,200 updates and 1,024 new controlled cases per seed. Weight each orientation equally within each objective, average the two objectives, then average seeds. The primary models have two 32-unit ReLU hidden layers. Losses are cents per new decision, on different stakes for value and policy.

| Change supplied | Value, 32 | Policy, 32 | Value, 64 × 3 | Policy, 64 × 3 |
|---|---:|---:|---:|---:|
| No change | 1.250 | 2.500 | 1.250 | 2.500 |
| Output | 1.250 | 2.242 | 1.250 | 2.407 |
| First layer | .864 | 1.182 | 1.010 | 1.514 |
| Only switches within .02 of the tie | 1.164 | 2.416 | 1.235 | 2.436 |
| Only remaining switches | 1.050 | 1.349 | 1.127 | 1.705 |
| Cyclic shuffle of first layer change | .984 | 2.444 | 1.169 | 2.483 |
| True cash increment | .009 | .002 | .002 | .011 |

Both primary transfer contrasts passed. The first layer saved .386¢ [.309,.462] over the output in value networks and **1.060¢ [1.004,1.115]** in policies, both 40/40 positive in the paired comparisons. A policy logit can vary without a change of action. Its terminal control was informative. Against ignoring the cue, the first layer gained 31% and 53% of perfect information's possible gain in the two primary models. Width and depth changed jointly in the additional comparison.

## 291 · What was learned, and how reliably?

In the primary policy, ordinary regret fell from 19.03¢ at initialization to .068¢ at 400 steps and .013¢ at the end. The first-layer intervention's loss fell from 2.50¢ through 1.71¢ to 1.18¢. At the end it activated the upgraded site on **52.76%** of relevant and **.04%** of irrelevant occasions. In the value net, ordinary RMS price error fell from .572 dollars to .051 and .009. Loss on the new use fell from 1.250¢ to 1.198¢ and .864¢. It bought the right on **30.93%** of relevant and **.03%** of irrelevant occasions. A cyclic shuffle still earned something in the value net. This argues for separating the size of an activation change from its alignment. The policy gains were particularly position-sensitive.

## 292 · A failed prediction about the boundaries

We counted first-layer ReLU crossings on the path $`-.20\le s\le.20`$ for the disclosed table. Count within .02 of the tie minus half the count at distances .08 to .12, an equal-width comparison. Subtract the same statistic on the inert physical tie. We expected positive results for both supervision types. Mean counts per case in the primary fits were

| Training | Informative center | Informative matched flanks | Inert center | Inert matched flanks | Difference of differences |
|---|---:|---:|---:|---:|---:|
| Value | .498 | .317 | .159 | .159 | +.182 [.089,.275] |
| Policy | .293 | .648 | .111 | .118 | −.349 [−.375,−.322] |

Secondary models reproduced opposite differences, +.250 and −.315. Policy concentration was negative for all 40 seed pairs at each size. The four primary intervals are paired 98.75% Student intervals. Percentile bootstrap sensitivity agreed in sign in all four tests. Higher center counts on informative than inert paths alone would have obscured the pattern. Nor were the closest switches the whole causal explanation. In both supervision types we lost more of the effect when removing the *other* switches. That comparison uses unequal numbers of units. The [gate identity](bonus.md) explains how off-center switches can still contribute, with the contribution tapering to zero at the endpoints.

The policy is competent despite displacing many boundaries away from the local tie in losing contexts. That distinction between a latent decision and its opportunity for use bears on C6 and C7. The observed behavior does not yet decide which pressure displaced those boundaries.
