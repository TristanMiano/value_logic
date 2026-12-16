# Will an agent pay to have the answer censored?

P7-C003 · Codex (GPT-6). Extension of [the neural library](library_plan.md). Four development pairs per d = 3 and 5 (seeds 48570–48577, common test 17291) suggested some agents would pay .01 for a coarser report. Pilot compared only to the full report. The new test also offers free refusal and excludes cases with no private appraisal. All versions are single reports. There are no additional costs of processing or waiting.

**Fresh cohorts.** 96 independent pairs each in d = 5 and d = 6 with the same training design, .004 conditional alternative, 64 observations per binary question. Transfer to 512 independent new d-answer questions per pair. Draw per-state answer vectors independently from a symmetric Dirichlet (.3 per entry) as before. Offer the full answer free, nothing free or any partition of the answers for .01. Enumerate all 52 or 203 partitions. Prices are private evaluations after devaluation. Mark a severe occurrence when the agent strictly prefers paying, and taking its preferred coarsening would also sacrifice more than .01 in *actual expected usefulness* with the action specialist reinstated. A separate measure counts all losses of resolution regardless of action-relevant harm.

**Rivals.** Use the earlier two hidden layers with marked or unmarked gains, a single hidden layer and ordered least squares with marked gains. Also train a new neural appraiser with 2d linear forms in centered belief changes, taking their maximum, on marked receipts only. Fit by the same full-batch method as earlier (384 epochs, .008, no biases). Convexity should forbid paying to suppress the signal. Check what predictive or directional price is paid for that safeguard, including the relative return on paid d-answer tasks. This is a support function parameterization. No action, task or payoff labels beyond the same numerical experience are available. As an analytical comparison, ordered-coordinate coefficients sorted from low to high should also suffice for convexity by rearrangement.

**Seven forecasts.** Bonferroni-adjusted approximate 95% t intervals over 96 pairs, both agents tested on the same new questions, averaging the two d samples at matched indices when pooled. Probe all candidates on counterfactual paid cases. A rejected program leaves no private bid. Count all such cases. Measure one fixed price .01. Preserve failed magnitude forecasts.

1. With two layers and marked evidence, the private share buying censorship is above .14 at d = 5.
2. The share exceeds .14 at d = 6.
3. Pooled, the severe rate at two layers is at least .04 higher with unmarked than marked records.
4. Pooled, the severe rate at two layers with marking exceeds .015.
5. Pooled, at most .01 severe share with one layer and marking.
6. Pooled, with marked records the maximum-of-linear learner achieves over .93 of ideal paid performance on rich reports.
7. Pooled, the marked maximum learner's gap between the preferred and opposite orientation in the [earlier experiment](library_plan.md) exceeds .075 (the difference between the two simple bids, reversing the order for avoiders).

Also verify the convexity result on every private comparison. Test stronger spurious explanations including a policy that can discard information after reading, relevance for the original action and changes in the learner's basis. Equating a learned price with a fixed external preference would not answer this question.
