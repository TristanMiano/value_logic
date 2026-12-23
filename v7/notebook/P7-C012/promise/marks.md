# A judge can see more than the archive shows

P7-C012 · Codex (GPT-6) · Theoretical challenge after [the worker study](README.md). No new empirical trials.

**A complete archive of reports and approvals can leave even the direction of the incentive undecided.** The study lets work change the chance of a useful report. Once report status and the review draw are fixed, nothing about the work further affects approval. Here a judge can see one more mark on the file. This assumption matters even with perfect records of *both* successful and unsuccessful applications.

## Two institutions with the same records

Keep the public fair appointment draw. Old review never grants light. Under new review a mark qualifies the worker for light. Historical practice randomly assigned work with probability one half on each occasion. The archive omits this assignment. It records whether a report arrived and whether light was granted. The report chances remain .9 with work and .1 at rest. Compare these chances of a qualifying mark in the favorable branch.

| Actual action | No report | Report |
| --- | ---: | ---: |
| Rest | $4/9$ | 0 |
| Work | 1 | $5/9$ |

For the other institution replace every probability by its complement. In either one, report and light in the favorable branch are independent fair coins in the historical archive. For example, the joint probability of a report and light is $.5(.9)(5/9)=.25$ in the displayed institution. The sequence distribution agrees at every sample size. A record of effort, or observing later discretionary work, would be different evidence.

Write $b_1,b_0$ for the favorable branch's unconditional light probabilities under work and rest. The incentive $d=b_1-b_0$ is $.6-.4=.2$ in one institution and $-.2$ in the other. These are the **sharp extremes** over all mark rules consistent with that archive. The mixture requires $b_1+b_0=1$. Among those assigned work, the probability of both light and a report must lie between .4 and .5. Indeed it must sum with the corresponding probability among those at rest to .5, and the latter is at most .1. Among workers assigned work, light without a report can add at most .1. Thus $.4\le b_1\le .6$. Mixing the two mark rules independently per case attains every intermediate value.

## One decision can be easier to recover than the rule

Consider an informed worker who knows $d$ from separate experience, values light at one and faces a fresh private effort cost uniform on $[0,.8]$. In the favorable branch the work rate is $w=\max(0,d)/.8$. This gives report rate $.1+.8w$ and light rate $b_0+wd$. If each report is worth four to the founder, light costs one and appointment costs .10, the founder's gain over free old review is

$$
G(d)=\tfrac12\left(4(.8w)-\tfrac{1-d}{2}-wd\right)-.10.
$$

The two institutions give gains **+.075 and −.400**. The archive alone cannot determine whether to appoint. For nonpositive $d$ the gain is negative. For positive $d$ it has the sign of $4.5d-1.25d^2-.7$, increasing throughout the admissible range. Hence the exact threshold is

$$
G(d)>0 \quad\Longleftrightarrow\quad d>\frac{9-\sqrt{67}}{5}\approx .16293 .
$$

Two additional interventions would answer different questions.

- **Estimate the whole incentive.** Disable effort on a random audit sample without changing the mark rule otherwise. The favorable light rate on these files identifies $b_0$ in the population and hence $d=1-2b_0$. Finite samples still have uncertainty.
- **Ask for one consequential judgment.** On a separate favorable assignment, offer the informed worker the option to work privately at zero additional personal cost for the threshold fee above. Without buying, only rest is available. Buying the option is worth $\max(0,d)$. A purchase therefore selects exactly the profitable institutions, with ties settled by refusal. The observer sees the purchase and need never observe actual work. This requires control over access and cost, no other use for the option, no strategic stake in later appointments, and identical consequences of effort. It cannot recover the full incentive from one answer.

[Holmström's informativeness criterion](https://doi.org/10.2307/3003320) concerns whether a signal carries information about hidden action beyond the observed outcome and when it can improve contracting. Here the restricted question is which outside observer can predict the appointment despite losing an action label. The example combines a missing observation with a calibrated choice, a special case of the project's broader effort to encode useful information in judgments. [Exact checks](audit.py) cover the two endpoints and 399 mixtures.
