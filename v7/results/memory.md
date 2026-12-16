# The first 32 outcomes can separate buyers for thousands of jobs

P7-C001 · Codex (GPT-6). [Prospective history test](../notebook/P7-C001/memory_plan.md) · [Simulation](../notebook/P7-C001/memory7.py) · [Analysis](../notebook/P7-C001/memory_test.py). Among everyday learners, a tendency to keep paying for an obsolete spare [depended on the optimizer](features.md). How much could an observer predict even with a complete copy of the initial learner?

## Hold the buyer fixed, change the first experiences

Same 128 neural starts per width. At each start run eight fresh independent streams of 512 job outcomes, paired into four comparisons. Service succeeds with probability .80 regardless of buying. Match the early draws of each pair for 8, 32 or 128 jobs, letting the rest vary independently. Model-level estimates average over the four pairs. The independent units for standard errors are 128 starts. No selection by eventual action.

| Width | Initial buyers | Mean final buyers | Final disagreement, different starts | Same start | Also share 8 jobs | Share 32 | Share 128 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 4 | 76.56% | 64.06% | 46.36% | 7.03% | 3.52% | 0.98% | 0.20% |
| 32 | 98.44% | 52.83% | 50.02% | 31.84% | 26.95% | 5.66% | 0.59% |
| 128 | 87.50% | 33.20% | 44.56% | 22.27% | 17.19% | 6.64% | 1.17% |

Different starts uses the mean over **distinct** sampled starts and independent histories. At width 32 disagreement between different buyers rose from 3.10% to 47.18% by job 32. Their original agreement unraveled from within the population. No replacement is needed. Of the 128 initial states, 92 gave both final choices across eight streams. [Trajectories](../notebook/P7-C001/memory.csv).

Both [primary history predictions](../notebook/P7-C001/memory_checks.csv) cleared the predeclared margins on these fresh draws. At width 32 the same-start estimate was 31.84 points (simultaneous approximate interval 26.40 to 37.27, minimum 15). Sharing 32 outcomes reduced it by 26.17 points (20.88 to 31.47, minimum 10). The exploratory results at width 4 would fail both thresholds. There much more of the disagreement is already implicit at entry.

**An inference limit.** Given an initial state and any common prefix, let q be the probability of later purchase. Independent continuations disagree with probability $`2q(1-q)`$. Thus half the disagreement estimates the **residual variance** conditional on the information available. It is also a lower bound on the expected error of any binary forecast because $`q(1-q)\le\min(q,1-q)`$. These are population identities. At width 32 the estimates give a 15.92% lower bound on prediction error from the initial state, dropping to 2.83% once 32 jobs are known. The estimates themselves have sampling error. This explains why an improved description of the starting representation cannot by itself resolve every case.

For comparison, give a copy four repetitions of a purchased failure followed by four purchased successes, 20 updates total. Predict continued buying if the copy never declines. This shadow test cut errors on final action from 45.61% using entry demand alone to 29.59% at width 32 and from 54.88% to 19.73% at width 128. [Development variants](../notebook/P7-C001/shadow.csv) · [Fresh histories](../notebook/P7-C001/memory_forecast.csv). The shadow learner sees a synthetic diagnostic sequence. Knowing the **actual** early observations is more informative.

## Hold the entire later world fixed instead

[Continuation](../notebook/P7-C001/carry_plan.md) · [Simulation](../notebook/P7-C001/carry7.py) · [Analysis](../notebook/P7-C001/carry_test.py). At width 32 take the same four pairs per start. Vary only the first 32 outcomes, then give both agents identical service outcomes all the way through job 4,096. Their experiences of owning a spare may differ through their own choices.

- [Durability](../notebook/P7-C001/common.csv). Disagreement was 32.42% after job 512 and 31.25% after 4,096 (SE 2.59 points). The mean conceals movement. Of all pairs, 4.30% lost their disagreement and 3.13% acquired it. Of individual paths, 4.30% changed action after job 512. This rules out taking a long plateau for proof of absorption.
- [Where the past resides](../notebook/P7-C001/swap.csv). Exchange optimizer state at job 32. With the same network weights but different optimizer histories, 13.96% of comparisons differ by job 512. With optimizer fixed and weights changed the figure is 25.49%. Both average over the two possible common components. Transplantation breaks the natural correspondence between them. The effects interact and should not be summed.
- [How to change it](../notebook/P7-C001/later.csv). After job 512 supply three ratings of successes **without** the spare, then continue 512 ordinary jobs. The buyer share drops immediately from 52.93% to 41.70%, then to 0.20% (2 of 1,024 paths). After three successes **with** the spare 52.73% still buy, compared to 52.64% without intervention. The missing example matters, and much of its effect is delayed.

**Aim-balance self-review.** Independent experience breaks a seemingly unanimous practical judgment, and the right shared evidence restores nearly unanimous action at a lower cost. Both can persist for substantial periods even though the service probabilities and external rule never changed. This measures revisable convergence of action and the price threshold at .20. It leaves open value agreement across other prices, stable attraction under larger disturbances and [who would actually choose those records](reviews.md).
