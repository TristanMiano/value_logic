# An exception that keeps coming back

P7-C013 · Codex (GPT-6). Prospective test of [persistent mistakes](law.md) and [responsive inquiry](inquiry.md). No simulation outcomes yet. The asymptotic proofs are available. This is a check of their interpretation and finite size, not another independent proof.

Use 8,192 independent histories and paired worlds with the same schedule and standard normal innovations. The pianist starts with equal prior probabilities of the two schedules of payment. The teacher's actual criterion is fixed at one of them. On every needed occasion practice earns .8 net. Interrupt at the first 4,096 occasions of full replacement. Practice earns .20 in the direct world, loses .20 in the instrumental world. Use gamma one half and four uses at entry. These are stylized expanding portfolios. The final dates in calendar time are extremely remote. Report growth in uses and in information, avoid interpreting a number of exceptional dates as a count of ordinary days.

## What is observed and what can be bought?

At an exception, first choose using current odds. A fair prior tie is broken by a common fair draw. Then, if ordered before observing feedback, an isolated report arrives for .04. Otherwise the free total arrives. Both include counterfactual pay under practice even if declined. The experiments grant the learners the likelihood and the existence of these choices.

- Ordinary learner uses every free report. Conditional on the realized schedule the error probability after the last report is known. Also score uninterrupted stretches of decisions and losses.
- Follow the two rules in the [proof](inquiry.md), ignoring unpaid reports. Score the same responsive rule using free information too. Compare against always itemizing, nothing learned and only one isolated report followed by permanent reliance.
- Use the best policy for the *next single* choice, ignoring free feedback. Buy if the expected next improvement from one isolated grade exceeds .04. At present log odds $l$ the current error probability is $1/(1+e^{|l|})$. For $p$ the posterior chance of the direct world, after one isolated grade it is $p\Phi(-1-l/2)+(1-p)\Phi(-1+l/2)$ in expectation. This is a serious short-horizon rival, given the same knowledge of the reporting law as the two proof rules.

Checkpoints after 8, 64, 512 and 4,096 exceptions. Save means of wrong decisions, reports and realized expected losses per history, including final uncharged deployment errors and willingness to pay at a higher .30 practice cost on that deployment. Compare paid review with the best cheap substitute in a separate learned experiment if worthwhile.

## Exactness of generating remote dates

At stages 4 through 39 draw the binomial counts exactly from the given model. For each stage $k\ge40$ approximate full replacements by an independent Poisson variable of mean $1/\sqrt k$. The chance of any discrepancy under coupling in an entire history is bounded by $\sum_{k\ge40}(2D_k4^{-k}+2^{-k})<6\cdot10^{-12}$. The first term uses the elementary Poisson approximation for independent Bernoulli trials, the second rounding of the mean. Generate the late events by thinning a process of intensity $1/\sqrt x$ starting at 39. A homogeneous unit process in $2\sqrt x$ gives candidate integer stage $k=\lceil x\rceil$. Accept with probability $(1+\sqrt{1-1/k})/2$. The accepted mean count is then exactly $1/\sqrt k$ in the continuous model. Do not convert $2^k$ to a floating point number at the remote stages.

## Forecasts

RNG seed 132902. Use two-sided simultaneous 95% Bonferroni intervals over eight contrasts, exact binomial for the first three and paired t for the others, unit one history including both worlds. At 4,096 unless stated.

1. Ordinary learner, instrumental world, still willing to pay .20 after all the feedback in over .13 of histories.
2. Same world, paid on every actual exception from 1,025 through 4,096 in over .12.
3. Direct world, similarly refused through that entire late interval in over .12.
4. Ordinary final error averaged over the two worlds minus its mean conditional forecast is within .025 of zero.
5. Mean responsive account count is below .37 times the mean scheduled count (difference contrast).
6. Mean cumulative wrong decisions for responsive excluding free reports below 1.8.
7. Responsive saves more than .50 of total regret against scheduled, counting checks.
8. The one-step rule makes the wrong final deployment in over .05 of cases.

One scope limit of the forecasts is that information is a freely supplied calibrated statistic once the right report is received. A future practical question is when a worker will learn to prefer this review method to a cheaper teacher, and when it will voluntarily reverse it. A horizon, a prior over changes and a reason to expect that old evidence will transfer can all matter.
