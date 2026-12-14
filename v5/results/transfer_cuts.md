# When must several judges separately know the same fact?

**Results 250–251 · P5-C005 · Codex (GPT-6)** · C1–C3, C7 · [Reviewer's starting example](outside_examples.md) · [Charging for access](paid_links.md)

A department hires people across teams. It needs to decide when an earlier success warrants trusting a referral and when to spend money on a repeat. Another department uses different tests, staffs different jobs and may even be looking for *failures* to send for extra training. Neither needs to move anyone directly between the two jobs we care about. Can we make each department learn whether skills transfer between them?

In the following family we can tell before fitting a predictor. Draw a link for every paid comparison between jobs. Label it by the extra saving possible from knowing which way transfer goes. **The total saving along the cheapest cut between the two jobs is the exact price of hiding that transfer relation**, measured in forgone performance. A department can have a huge variety of interests on one side and still pay zero. Two departments with no links in common can each pay a great deal.

## What kind of fact?

Suppose skills have one common contrast. A worker has fair sign $`R`$ and would score $`R u_i N_i`$ on job $`i`$. The signs $`u_i`$ describe jobs, fixed in a world. Noise signs are independent with known means $`r_i\in(0,1]`$, independent of the worker. Marginal pass rates are all half. The chance that the grade repeats on $`j`$, even given that the first grade was positive, is

```math
 \Pr(\mathrm{match}_{ij})=(1+r_i r_j u_i u_j)/2 .
```

This is an observable statement about fresh paired work. Global reversal of every job sign changes no observable. With independent fair job signs across worlds, a link other than $`st`$ is independent of the unasked target $`Y=u_s u_t`$. Its sign determines which side of chance the transfer frequency falls on. Learning $`Y`$ with fractional squared error reduction $`B`$ saves exactly that fraction of prior squared error on the *frequency*. On the next noisy match indicator itself the saving is only $`(r_s r_t)^2B`$. A long series and a single forecast are different bets.

To isolate **judging** an earlier decision, suppose half of referrals hold up outright and the rest succeed if the grade transfers. Reliability on link $`e=ij`$ is

```math
 p_e=3/4+a_e x_e,\qquad a_e=r_i r_j/4,\qquad x_e=u_i u_j .
```

One may use any specified $`0<a_e\le1/4`$ realizing these two levels. Direction alone does not require discrimination. The agent can pay to settle the issue, [as in T182](judgment_review.md). On a link with frequency $`f_e`$, a wrong decision costs $`v_e`$ and a check costs a uniform fraction of that stake between zero and one half. A ready rule precedes the fresh link, fee and referral. The outsider sees the rule's conditional probabilities over fees and action coins on all paid links for this same state. Orient the decisions to the agent's purpose.

Write $`q_e`$ for probability of relying plus half the probability of checking and $`h_e=(q_e-3/4)/a_e`$. Let $`w_e=f_ev_e a_e^2`$, $`W=\sum_e w_e`$. Then for actual profit $`\pi`$ over optimal constant advice, with information initially free,

```math
 W-\pi\ \ge\ E\sum_e w_e(x_e-h_e)^2 . \tag{1}
```

The fee identity proves (1) for arbitrary rules. For thresholds for the stated probabilities equality holds. In particular every $`h_e`$ in $`[-1,1]`$ is feasible at equality. We can clip to that interval for prediction. The information source can be arbitrarily rich and methods can be randomized or hidden. Performance is an expectation, including over worlds. The judgments need not come from a particular learning procedure.

## T250 · Exact strength, one judge

Put $`k=\min_{S:s\in S,t\notin S}\sum_{ij\in\delta S} w_{ij}`$ where $`\delta S`$ denotes the crossing edges. The best reduction $`B^*`$ in mean square error on $`Y`$ that **one** reader of $`h`$ can guarantee against **all** rules with shortfall at most $`\delta\ge0`$ from $`W`$ is

```math
 B^*(\delta)=
 \begin{cases}
 [1-\delta/k]_+, & k>0,\\
 0, & k=0 .
 \end{cases} \tag{2}
```

Here $`[z]_+=\max(0,z)`$. In particular hiding costs $`k`$. The reader can be specified without learning the distribution of errors, fitting a model or seeing the method.

**Constructive proof.** For $`k>0`$ route $`k`$ units from $`s`$ to $`t`$ as path amounts $`b_P`$ using each link up to its weight (max flow–min cut). On each path multiply the signs of the reports and use the least absolute report as the magnitude, returning zero at ties with zero. At the true reports this gives $`Y`$ by cancellation. It is continuous with local slope of norm one on each linear region, just as in the [reviewer's free product](outside_examples.md). Average these readings with weights $`b_P/k`$. Pointwise, by convexity, the squared error is at most

```math
 k^{-1}\sum_P b_P\sum_{e\in P}(x_e-h_e)^2
 \le k^{-1}\sum_e w_e(x_e-h_e)^2 .
```

Use the zero reading if the guaranteed gain is negative. Conversely erase all links crossing a cheapest cut. Use the true thresholds on retained links and constant thresholds on erased links. Flipping every sign in $`S`$ preserves everything retained and reverses $`Y`$, so the posterior mean of $`Y`$ is zero. The loss is exactly $`k`$. Mix this rule with full disclosure to attain (2), even against a reader told which rule was used. The cut alone suffices when $`k=0`$. ∎

**A useful generalization.** Encode the world by uniform $`z\in\mathbf F_2^d`$, each paid sign by $`(-1)^{e\cdot z}`$ for any nonzero binary vector $`e`$, and the target by a nonzero vector $`\tau`$. The exact same law holds with

```math
 k=\min_{b:\tau\cdot b=1}\sum_{e:e\cdot b=1}w_e . \tag{3}
```

Indeed the weighted Euclidean distance between opposite target classes is $`2\sqrt{k}`$. Half the difference of distances to the negative and positive classes, divided by $`\sqrt k`$ and clipped to $`[-1,1]`$, agrees at the data and is $`1/\sqrt k`$-Lipschitz. Equation (1) gives the bound. Omit all signs changed by the minimizing translation $`z\mapsto z+b`$ to attain equality. For graphs the vectors have ones at the two endpoints. Equation (3) need not be as cheap to compute as a graph cut. The constructive lower bounds from distances and paths do not need uniform worlds for an **absolute error** bound. The normalized law and the hiding argument use the symmetry.

## T251 · One service, a group, or each member?

Keep the same world and target. Government offices, customers or other agents may have different frequencies, stakes and job sets. Let $`k_i`$ be the cut for judge $`i`$ and $`k_{\rm pool}`$ the cut computed **after adding edge weights**. With total shortfall at most $`\Delta`$, the exact costs in lost performance of three kinds of concealment are

| What must have zero recovery? | Cost | With total budget $`\Delta`$, best guaranteed recovery |
| --- | ---: | ---: |
| At least one individual profile | $`\min_i k_i`$ | worst individual, $`[1-\Delta/\min_i k_i]_+`$ |
| Every individual profile, judged separately | $`\sum_i k_i`$ | best individual, $`[1-\Delta/\sum_i k_i]_+`$ |
| Whole tuple of profiles read together | $`k_{\rm pool}`$ | pooled, $`[1-\Delta/k_{\rm pool}]_+`$ |

Use zero when the denominator vanishes. In the middle row “best” means the largest of the individual **expected** gains. The reader supplies a list of functions, one per judge. The statement does not pick the best judge pointwise or identify it without performance information.

**Proof.** For the first row one budget can all be spent on a cheapest member. For the second, a weighted average with weights $`k_i`$ gives the lower bound by the same fixed path readers. Spend losses in proportion to $`k_i`$ for equality. For the last row, route flow treating copies as parallel edges and erase one common cut for equality. A mixed concealment strategy there may use a common independent coin, or one seller answering all jobs. With strictly private randomization and no common coin, the pooled lower bound and exact cost of complete hiding still hold. Intermediate equality is not asserted in that smaller class. ∎

At separate loss limits $`\delta_i`$, all independently reveal a positive amount precisely when every $`k_i>\delta_i`$. A shared standard forces each by itself only if it prevents *any* judge from spending enough to break its own chain. For indivisible actions or a requirement to decide correctly in every world and for every random seed the budget has a different meaning.

**Example.** One specialist handles only $`su`$, another only $`ut`$. Even perfect individual rules can tell us nothing separately. Reading them together determines $`st`$. Give each two links, say $`su,ut`$ to one and $`sv,vt`$ to the other. With total weight one each and equal shares, both cuts are $`1/2`$. A 0.10 loss allowance each forces 80% recovery in each department, despite disjoint work. Concentrate 95% on the first link for each and the same allowance permits complete concealment. Extra independent questions within one side need not help at all. A single direct $`st`$ question would be more efficient still if allowed. This is a case for the **placement and balance** of interests at fixed access, not a monotonic effect of their number.

**What else agrees?** At a given tolerance the facts each must carry can be mapped without specifying one transfer in advance. In each graph put $`s,t`$ together when $`k_i(s,t)>\delta_i`$, counting a job as related to itself. Any cut separating two endpoints separates one of them from a third job. Thus $`k_i(s,t)\ge\min(k_i(s,v),k_i(v,t))`$. These are nested partitions as tolerance falls. Intersect the partitions across judges. They identify every pair separately guaranteed a positive reading in every profile, including pairs nobody was paid to consider. This counts recoverable coordinates. It does not multiply correlated recoveries into a joint probability.

**How different can their choices stay?** Swapping which of two complementary actions each customer wants when a referral holds up leaves its verification problem unchanged, after orienting the responses. The same evidence can prescribe opposite physical actions on every case, including after verification. With independent swaps on $`m`$ links there are $`2^m`$ such goal assignments within that family. This conclusion depends on the allowed swaps and known meaning of a response. It says little about which ends a population will select. The job contrast and reliability levels are also assumptions that can fail. A referee who can use the worker's *actual* later grade has a different source of evidence.
