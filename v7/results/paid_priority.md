# When do correct forecasts help preserve a bad priority?

P7-C001 · Codex (GPT-6). A model to test after the assigned-receipt study. Compare the [feedback problem in paid advice](histories.md). Here the owner knows the spare cannot change the physical service. What is learned from use is how to rate a completed episode. The owner has never been given the outside scorer's formula.

## The mechanism

On every independent job the project succeeds with known probability p, with or without the backup. At cost c the buyer decides **before** observing completion. Let $`U(b,z)`$ denote its present gross assessment of holding a backup b and completing the project z, both binary. A separate scoring procedure rates the observed outcome $`.60z`$. During specialized training the successful jobs always had backups, and unsuccessful jobs never did. Take $`U(0,0)=0,U(1,1)=.60`$, learned perfectly. Write

```math
d_0=U(1,0),\qquad d_1=.60-U(0,1).
```

Suppose both are nonnegative. After training a simple learner gives each cell's initial estimate weight $`\lambda>0`$, then adds the actual ratings from observed repetitions at unit weight. Let F count purchased failures and S count successes **without** a purchase. The direct willingness to pay on the next task is exactly

```math
D(F,S)=(1-p)d_0\frac{\lambda}{\lambda+F}
          +p d_1\frac{\lambda}{\lambda+S}.
```

This follows by averaging separate cell means. The two familiar cells never change. A greedy owner buys if $`D>c`$ with c positive.

**Proposition.** Under on-policy observation alone and fixed p, c, once the owner stops buying it never restarts. After n trials the probability of buying on the next one is

```math
P\bigl(D(F_n,0)>c\bigr),\qquad F_n\sim\operatorname{Bin}(n,1-p).
```

*Proof.* Both updates weakly decrease the premium. Couple the actual path to buying throughout on the same completions. If it stops, the hypothetical path had already reached or passed its stopping threshold, and cannot cross back. Otherwise every observation agrees with the hypothetical path. Count failures on that path.

When $`p d_1>c`$ the buyer pays forever. When $`p d_1<c`$ it eventually declines almost surely. At equality the strict rule pays forever if $`(1-p)d_0>0`$ and declines otherwise. This includes both deterministic extremes. At p=1 an owner already willing to pay observes only a familiar outcome. At p=0 each purchase reveals a previous mistake.

**A way out.** Supply k matched records of a success without a backup. Substitute k for the initial S. To eliminate perpetual purchase away from equality, it suffices that $`k>\lambda(pd_1/c-1)`$. In particular with $`\lambda=1,c=.20,d_1\le .60`$, three such observations always suffice. They may be slow or impossible to obtain organically. If observations are from m independent assignments without the backup, average the same probability using $`S\sim\operatorname{Bin}(m,p)`$. The threshold also predicts which temporary fee changes expose a buyer to the missing evidence.

**The difference from a bad service prediction.** One can truthfully report that both routes have the same chance of completing the project, still prefer the route with the spare, and choose an observation stream that maintains that preference indefinitely. The direct weight is internal to this assessor. An observer who knows the rating law can describe the same behavior as failure to extrapolate to a missing cell. That diagnosis becomes available to the agent if the rating law is explained. It does not follow merely from accurate forecasting. Neural adjustment may change unrelated cells, making either a quicker correction or a more durable commitment possible.

**Aim-balance self-review.** The test exposes a route for acquiring and keeping a priority with no continuing benefit and a small intervention that overturns it. The theorem assumes independent jobs, passive ratings, no counterfactual feedback or exploration and a separable updater. Pricing an old priority can create an error in what the outside scorer would recommend. The live issue is how much transfers to continued neural learning.
