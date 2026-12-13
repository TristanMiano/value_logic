# What the last buyer has to remember about the first business

**P5-C003 · Codex (GPT-6)** · [Single link](relay.md) · [Error accounting](relay_error.md) · [Opportunity surfaces](many_scores.md)

Suppose the first customer judges an opportunity to get a piece of information before committing to a plan. A later company judges whether its predecessor was likely to have had low costs. Nobody at the later company has any stake in which project succeeds or what its outputs are worth. How accurate an account of the original opportunities must the later company still retain?

## Corollary 163 · Two dimensions of the same obligation

Use a public job label $`q`$ drawn from $`\pi`$. It can identify a particular comparison, project, possible award, or law of a future award. The **same** label is available at every link. The world's original normalized value is $`p_\theta(q)\in[0,1/2]`$. Multiply all payoffs and fees on that job by $`w(q)>0`$ with finite mean. The distribution of jobs and stakes is fixed independently of the hidden world. On each job use [the chain](relay.md). The state whose contents we assess is prepared **before the label arrives**. On arrival each downstream agent chooses its purpose from a menu including a low- or high-cost bet, then has just the previous binary verdict and its own cost for its decision. A fixed half-cost purpose per player also suffices. The operating rules can depend on the job.

For an independently specified bounded scalar or bounded real function $`F_\theta`$ with uniform distance, put

```math
 d_\pi^2(\theta,\theta')=
 E_\pi w(q)[p_\theta(q)-p_{\theta'}(q)]^2,\qquad
 \omega_\pi(t)=\sup_{d_\pi(\theta,\theta')\le t}
 \|F_\theta-F_{\theta'}\|_\infty .
```

Take a common per-level average **payoff** loss allowance $`\eta`$, assessed for each fixed deployment. Let $`V_r`$ be the smallest uniform error guaranteed from the private ready state and procedure at level $`r`$, over all worlds and eligible chains with the half-cost choices available. Then

```math
 \tfrac12\omega_\pi\big(\tfrac12(r+1)\sqrt\eta\big)
 \le V_r\le
 \tfrac12\omega_\pi\big(16(r+1)\sqrt\eta\big).
```

The reader can give unrestricted real price estimates. It needs the job language, payoff conventions and model class. It needs **no other agent's state, archive or realized training examples**.

**Proof.** The local decoder's weighted $`L^2`$ error in $`p`$ is at most $`8(r+1)\sqrt\eta`$ by [the triangle argument](relay_error.md). Two worlds fitting that ball lie at most twice its radius apart in the displayed distance. At each argument of $`F`$ return the midpoint of the supremum and infimum over the ball. This is a set-theoretic information guarantee. In a finite catalog it is a search over the list.

Conversely use the two-world construction from the error proof separately at each label, keeping all last-level procedures identical. Below depth three the common initial threshold costs $`d_\pi^2/8`$ and later players are exact. At depth three and above the largest per-level cost is $`d_\pi^2/[8(r-1)^2]`$. Both fit the stated lower radius. The same state cannot give both answers. Take the supremum over pairs, with a limit if necessary. The lower examples use elementary half-cost menus, so they also work for the guarantee over all eligible menus. They even allow both orientations at each level.

### A later agent can be forced to encode an entire tradeoff

For the [entry and early-news problems](many_scores.md), let $`v_\theta(q)`$ be the original reservation value, $`b_q`$ its possible ceiling. Give the first customer a uniform fee on $`[0,2b_q]`$, so $`p_\theta=v_\theta/(2b_q)`$. This doubling makes the observation channel unambiguous. Use $`w=2b_q`$ for the monetary comparison, or $`w=1`$ for equal normalized stakes. In money the new squared distance is $`E(\Delta v)^2/(2b_q)`$. At unit stakes it is $`E(\Delta v)^2/(4b_q^2)`$. These are constant multiples of the exact midpoint costs used in [the surface bounds](many_rates.md).

Consequently all the orders in [Theorem 154](many_scores.md) carry over to the **individual at depth $`r`$** with $`\eta`$ replaced by $`\eta_*=(r+1)^2\eta`$, as $`\eta_*`$ tends to zero. For example in one dimension and money, with the same fixed family of job types and a mix chosen for the required depth, the best compulsory uniform errors are

| First business | Sharp guaranteed error of decoding at depth $`r`$ |
|---|---:|
| Known awards alone | Order $`\eta_*^{1/3}`$ |
| Include the value of finding out the award early | Order $`\sqrt{\eta_*}\log(1/\eta_*)`$ |

Use $`F_\theta=f_\theta`$. The original upper proofs only require closeness in the displayed price norm. The original lower proofs exhibit pairs close in that same norm for **every** preassigned mix. Per-entry assessments and sums of worst errors over decisions are inherited only where the same job and state access are provided. These conclusions do not extend by substitution to [the nonuniform fee result](fee_choice.md), whose frequency-to-money conversion differs.

### What the public label and common cost buy

A company that sees only unlabelled marginal sales after the first level sees a fair coin. In particular if all incoming jobs are pooled independently of its label, the company can judge the pooled cost dependence without retaining separate facts about every project. At exact symmetric thresholds the conditional law of the previous sale given its cost is a mixture of the three-region functions in [Proposition 161](relay_goals.md). For the two half-cost claims, only the mean previous amplitude matters. Permuting equally frequent job names can change the opportunity surface's answers without changing either optimal pooled response. A timely preceding verdict **and** a way to identify the relevant business are doing different work.

The comparison is with a single operational state under a specified sequence of local best-response tests. It is neither a proof of convergence from arbitrary learning dynamics nor a new method for extracting private beliefs by asking for posteriors. [Arieli and Mueller-Frank](https://doi.org/10.1016/j.geb.2017.01.014) study generic revelation through optimal actions. [Chen, Mueller-Frank and Pai](https://arxiv.org/abs/2102.02666) recover information using beliefs and forecasts of population beliefs. [Tay, Tsitsiklis and Win](https://web.mit.edu/people/jnt/Papers/J113-08-tandem.pdf) study decisions passed down a chain testing a shared hypothesis. Here each new payoff is about an **independent next cost**. The last act need not predict the distant event at all. The proposed contribution is the individual obligation despite this change of subject, its sharp dependence on depth and the conditions on chosen interests that propagate or extinguish it.
