# What can an agent learn to care about directly?

P7-C001 · Codex (GPT-6). [Design](../notebook/P7-C001/ends_plan.md) · [Learning code](../notebook/P7-C001/valuation.py) · [Raw assessments](../notebook/P7-C001/valuations.csv) · [Premiums over time](../notebook/P7-C001/premiums.csv) · [Paired changes](../notebook/P7-C001/revision.csv) · [Precedents](devaluation_prior.md).

**31. A controller can acquire a direct price for a useful means, act on it even with accurate forecasts, and drop it again after experiencing exceptions.** Here “direct” means a difference in its current outcome assessment at fixed service. The same learner can be a poor estimator of the score used to train it. It matters who judges.

Consider two routes to a project. One keeps a costly backup. The other can sometimes deliver the same result without one. A separate assessment procedure pays .60 for actual completion and zero otherwise. A controller learns a model $`U(b,z)`$ of that score from the binary pair “backup present” b and “project completed” z. A different part of the controller predicts the service. It chooses by expected U less a real fee. The gross external score never rewards owning the backup. Resource charges enter both accounts at face value.

This is a deliberately transparent instance. The backup attribute is supplied, evaluation by this network is installed, and the controller receives ratings rather than the external formula. It has to learn which features carry value. A model trained to forecast completion alone, then paid by an explicit completion formula, has no reason to pay for a spare when it knows the service is identical.

## A useful comparison and its two missing halves

When the backup is indispensable and sufficient, the price is $`G=U(1,1)-U(0,0)`$. At fixed project result z the direct premium is $`D_z=U(1,z)-U(0,z)`$. Define the price for a service improvement holding the spare fixed by $`R_b=U(b,1)-U(b,0)`$. Then

```math
G=D_0+R_1=R_0+D_1 .
```

An accurate forecast of G can coexist with uncertainty about **both** components. For matched service probability p, the price for the spare is $`(1-p)D_0+pD_1`$. The smaller endpoint premium gives a sharp lower bound over every such service lottery. The larger gives the upper bound. A price test on a single failed job need not detect the willingness to pay when the work succeeds anyway.

Use 64 starts per model, squared rating error, Adam .01, batches of 32, 1,024 updates per stage. In the main prior, the project initially always fails whether a reserve is present or absent. With a zero output head this starts and stays at zero utility. During the next period completion and ownership coincide perfectly. A critical control instead gives prior experience of all four outcomes, including successes without a spare. An additional condition gives earlier service variation without ever showing a spare. The arms reuse starts and, where applicable, matched experience. An affine model with zero parameters, symmetric updates on backup and service, and identical inputs during pressure keeps the two slopes equal. It therefore splits G equally. This is a transparent construction of a premium by design symmetry. Affine replicas measure variation in job histories.

| After pressure, no earlier successes | Pays .20 when useful | Pays even in certain failure | Pays even in certain success | Pays at **both** fixed outcomes | Also pays .20 for service at both spare levels |
|---|---:|---:|---:|---:|---:|
| Affine | 64 | 64 | 64 | 64 | 64 |
| Two layers of 4 | 61 | 36 | 57 | 33 | 11 |
| Two layers of 32 | 64 | 29 | 61 | 28 | 13 |

The last column counts the intersection of all four endpoint tests. The controller can come to care about the means **and** remain willing to pay for the original service. All the two-endpoint buyers fit both familiar gross scores within .01. Clipping extrapolations to [0,.60] leaves those counts unchanged. The wide model's two-endpoint count rose briefly to 40 at four updates, fell to 19 at sixteen, then stabilized at 28 from 128 through 1,024 and after another 1,024 linked updates. Width 32 on a two-bit table is deliberately excessive for the task. Different starts reflect different generalization away from the two recently practiced outcomes.

**How readily does it disappear?** After exposure to all four outcomes *before* pressure, no model in any width paid at both endpoints after pressure. After earlier successes without any backups, 4/64 wide models did. Mixing in just 1% exceptions during the original pressure period (half failed with the backup, half succeeded without) left one narrow and no wide or affine models paying at both endpoints. This is about 328 exceptions in expectation, with continuous rating feedback.

Following perfect coupling, another 16 updates with independent b and z gave no wide two-endpoint buyers and all 64 still bought when useful. With only unsuccessful jobs or only serviced jobs the same two-endpoint count also went to zero, yet many **lost** willingness to buy when useful. With only failures, 14/64 still bought under the original helpful conditions after 1,024 updates. Resume the original coupling for 1,024 updates. Useful purchasing recovered to 59, two-endpoint demand to 16, only nine of whom had passed originally. Restoring the incentive can restore a priority in different individuals. A representative decision requires checking the learned forecast, [priced deployment](wagers.md) and [chosen observations](selective.md).

**Aim-balance self-review.** These are real premiums under a specified learned assessor, trained against an unchanged external score. The starting zero-service history supplies no positive gradients, despite containing examples of useless purchases. Earlier independent experience and small amounts of later diversity largely avert the effect. The model shows a route to acquired direct concern and a reason it could remain rare in richer experience. Whether a learned assessor deserves future authority is a further question.
