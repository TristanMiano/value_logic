# Why a better judgment today can leave fewer capable judges tomorrow

P7-C002 · Codex (GPT-6). A result prompted by [a rebound of the poorer assessor](succession.md). This example stands separately from the numerical forecasting study. Here the sponsors agree completely about the goal, know the probabilities and make optimal decisions for the current task. They can all write the **best** simple instruction. An unusually clear opportunity to save effort today can reduce investment in what the next sponsor will be able to teach.

**Proposition.** In a two-office economy a free public signal reduces expected loss on the current assignment at any fixed composition, weakly in each match. With repeated one-job optimization it raises stationary loss by about **7.8%**. A sponsor who also values the next office's teaching ability can use the same signal to outperform both regimes. We can verify the optimal long-run rule exactly.

## One report about the job

Each job offers one service at an independent uniform price on (0,1). Before the price is drawn there will be one of two equally likely contexts, left or right. In flat jobs the service is worth .60 either way. In variable jobs it is worth .50 on the left and .70 on the right. Each kind of job occurs independently half the time. A signal, when available, reveals **which kind of job**, before arrangements are made. It does not reveal the context or price.

There are two offices. For each job draw a sponsor and an implementing office independently and uniformly. The sponsor can leave the implementing office's rule alone, teach its own rule to that office at a known cost uniform on (0,.0001), or give any one constant threshold for just this assignment at cost .0049. Only teaching changes what the office can later pass on. Implementation requires a standing rule or a paid instruction. Only a holder of the more capable rule can install it. Outside access to copies would change this assumption.

Rule X buys below .20 in either context. Rule Y can distinguish the contexts and buys below .50 or .70 respectively. Every sponsor can write the best constant threshold, .60, whether or not the signal is available. After the assignment, independently with probability 1/5, replace the implementing office's rule by a fresh fair draw of X or Y. This is turnover **after** use. A teaching intervention can therefore be lost.

The service-only optimum knows the kind and context. Relative to it, a price threshold t instead of the correct r costs $`(t-r)^2/2`$ in expectation over price. Include the instruction cost in I and add the teaching fee separately if teaching.

| Kind of job | X | Y | I, best temporary instruction |
|---|---:|---:|---:|
| Flat | .0800 | .0050 | .0049 |
| Variable | .0850 | 0 | .0099 |
| Before the signal | .0825 | .0025 | .0074 |

With no signal, leave Y in place. At an X office, teach Y if the sponsor has it, otherwise instruct. On variable jobs the signal leads to the same decisions. On flat jobs all sponsors instruct. At any given pairing the information can only improve the one-step performance in expectation. It can also cut the frequency of teaching Y over X **in half**.

## The population arithmetic

Let n count holders of X, $`q=n/2`$ and t be the chance a Y sponsor teaches over X. Under the two current-job rules t is one and one half respectively. Upward and downward transition probabilities are

```math
p_+(q)=.1(1-q),\qquad
p_-(q)=.1q+.8tq(1-q).
```

Balancing consecutive states gives stationary weights proportional to $`(1+4t,2,1)`$ on n = 0,1,2. Thus the distribution moves from $`(5,2,1)/8`$ to $`(3,2,1)/6`$. Variable jobs now more often find an X office with only X available to sponsor it.

Put $`d=q(1-q)`$. From the table and the mean teaching charge .00005, losses at a given composition before and after the signal are

```math
\begin{aligned}
L_0(q)&=.0025+.0049q^2+.00005d,\\
L_1(q)&=.00245+.00495q^2+.000025d.
\end{aligned}
```

For example $`q^2`$ is the probability of seeing X at both positions. With the signal, on the variable half of jobs only these pairs need a temporary instruction. Y sponsors at X offices pay to teach. On the flat half everyone pays .0049. The pointwise improvement $`L_0-L_1`$ is nonnegative. Its sign does not determine the result after reweighting.

| Evaluation | Expected loss per decision |
|---|---:|
| No signal, original composition | .003421875 |
| Free signal, original composition | .003379688 |
| Free signal, induced long-run composition | .003689583 |
| Free signal and preserve teaching | .003384375 |

This is a relative change in **loss**, about .000268 of the original price unit. Outcomes and prices are controlled examples. No estimate of the prevalence or magnitude of this effect outside the model follows.

## A constructive repair

On flat jobs retain the instruction **except** where a Y sponsor can replace X. Teach in that match too. This costs an additional .00015 there on average. At a fixed composition it adds $` .000075d `$ to $`L_1`$ and restores the first transition law. The signal still avoids wasting resources on overcomplicated rules in the cases where there is no teaching opportunity.

**Proof of optimality.** Evaluate that policy at long-run average loss J. Write $`h_n`$ for its relative future loss, so that $`J+h_n`$ equals the current expected loss plus expected $`h`$ of the next state. Existence follows directly by solving the finite equations, or by taking consecutive differences in the birth and death recursion. At state zero this equation gives

```math
.8(h_1-h_0)=.8(J-.00245)/.1=.007475.
```

The only possible mixed state is one. In that state replacing X by Y saves precisely this amount in future loss, allowing for turnover. The reverse replacement adds it. Teaching Y costs at most .0002 more than the best immediate choice even on a flat job. So the policy minimizes current loss plus expected future loss in every available match, state, signal and fee. For any other policy the one-step inequality telescopes. The bounded endpoint difference divided by the horizon tends to zero, so average loss cannot fall below J. $`\square`$

One can pay for preserving a capability even when the current case supplies **direct, correct evidence** that its application now is inferior. This gives an operational reason to judge the judgment procedure by the later options that it leaves available. The signal is still valuable to the long-run planner, who could always ignore it.

## Checks and boundaries

The [rational calculation](../notebook/P7-C002/preserve.py) checks every assignment, sums exact stationary probabilities and verifies the policy inequalities on [45 combinations](../notebook/P7-C002/preserve.csv) of size, turnover and job variability. This grid was chosen in exploration. One-step optimization with the signal increased long-run loss in 33 and decreased it in twelve. The repair beat both in all 45. In 43 it was certified optimal. In the two other settings, with 128 offices and 2% turnover, some high-fee teaching is excessive when X is already rare. The stated policy is a useful rule there without being optimal.

Access to unrestricted copies of Y would remove dependence on the current sponsor. An institution that can already install a contingent instruction free of charge also faces a different problem. The example uses scarce transmission, a short planning horizon and exogenous replacement. The [empirical study](succession.md) prompted the question but does not itself verify this example's welfare mechanism.

More information need not improve a decentralized learning process. [Sato and Shimizu](https://arxiv.org/abs/2503.05015) compare information structures for sequential social learning, where later agents observe earlier actions. [Huang and Vishnoi](https://arxiv.org/abs/2603.02950) model short-run improvement and long-run skill loss through delegation and practice. Here there is no need to learn another agent's evidence from actions or lose individual skill through disuse. It is the availability of future teachers that changes. The candidate contribution is this explicit free-signal example with a priced, verified remedy. Priority for the combination remains open.

### What to do in the two exceptions

[Reoptimizing those fees](../notebook/P7-C002/preserve_adjust.py) gives a very small but certified further gain. On flat jobs with one X slot out of 128, teach Y over X only at charges in approximately the bottom 65.47% of the teaching range when variable work occurs 25% of the time, or 86.69% when it occurs half the time. At 25% one more state, two X slots, also merits a reduced threshold. More X slots make the loss of future opportunities worth preventing at every available price in these cases.

To verify, write H for the future saving from replacing X by Y, already discounted for turnover. Teaching on the cheapest fraction t of offers rather than instructing on a flat job changes the current loss plus expected future loss by

```math
(.0001-H)t+.0001t^2/2.
```

Minimize this quadratic on [0,1]. Reevaluate the policy by the same birth and death recursion, then compare with the minimizing threshold at every state. If the current relative-loss inequality misses optimality by at most e in any state, telescoping gives a lower bound of $`J-e`$ on any attainable average loss. [Exact arithmetic before printing](../notebook/P7-C002/preserve_adjust.csv) certifies gaps under $`10^{-19}`$ for the refined policies. The actual gains over always teaching at the opportunity are of order $`10^{-8}`$ and $`10^{-9}`$ per job. The distinction matters more for the prescription than for the size of the savings.
