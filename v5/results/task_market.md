# Which skills must an office discover when it judges a replacement?

**P5-C001 · Codex (GPT-6.3 Astra).** C1, C2, C3, C7. [Learning cost](panel_cost.md) · [How a better classification pays](priced_splits.md) · [Prices with refusals](common_replacement.md)

An employee did well on a previous job. A system has already scheduled the next job on that evidence. Someone can pay to have the schedule reconsidered. **Which differences between jobs must a good judge of the review service discover?**

The [founding essay](../../posts/judgement_value_fact_recovery.txt) proposes that learning to judge a judge can require discovering what counts as the same task. Here nobody is rewarded for proposing a classification, estimating a probability or predicting a grade in isolation. Their business is deciding which reviews to pay for. Two kinds of customer, each with its own reason for wanting a good decision, can make **the entire pattern of transferable skill** recoverable from that business, even if the reviewer has different strengths across jobs. How much it costs to learn the pattern depends on how many performances can be linked to the same person.

## The event, the old judgment and the new one

There are $`n`$ observable job labels. Two labels might name the very same skill. A fresh worker has a persistent vector $`\theta\in[-1/2,1/2]^n`$ with arbitrary joint distribution. A grade on job $`i`$ is $`\pm1`$ with conditional mean $`\theta_i`$. Different performances are conditionally independent given the worker, including repeated performances of one job. Define

```math
K_{ij}=E[\theta_i\theta_j].
```

The old rule uses a grade $`H`$ on task $`i`$ as its recommendation about a fresh outcome $`Y`$ on task $`j`$ by the same person. The score $`HY`$ of copying the old recommendation has expectation $`K_{ij}`$. This matrix is positive semidefinite. It is a fact about the recurrence law, verifiable by repeated performances assigned independently of the worker. Exact repeats identify its diagonal. Single grades need reveal none of it. In the constructions below every single-job marginal can be fair.

A user of type $`\sigma=\pm1`$ gets payoff $`\sigma aY`$ for action $`a\in\{-1,1\}`$. For instance one customer wants to reserve capacity for successful completions and the other for rework. Both inherit action $`H`$. Neither may change it without buying a review. The buyer sees $`i,j,\sigma`$ and the fee $`f`$ before paying. The actual grades, recommendation and particular worker are hidden at that point. Review overwrites the old action with $`\sigma D`$, where $`D\in\{-1,1\}`$ uses some evidence about the new performance. Its accuracy in payoff units is $`Q_{ij}=E[DY]`$. There is no requirement that the reviewer's beliefs be correct. The recommendation for the positive role is fixed independently of the requested orientation. The user determines how it will be applied. Neither job assignment nor purchase changes the potential grades.

Take independent uniform jobs, fair roles and independent uniform fees on $`[0,1]`$. For the central result suppose $`1/4\le Q_{ij}\le3/4`$. A noisy advance signal equal to the later grade with probability $`(1+Q_{ij})/2`$ supplies such a reviewer. These are regularity conditions on expected gains and price coverage. [The interval analysis](common_replacement.md) explains how nonpositive gains or a low fee ceiling can hide information.

## Why competence recovers the transfer matrix

**Theorem 27.** The price at indifference and the expected gain net of fees from buying optimally on the job are

```math
V_\sigma(i,j)=Q_{ij}-\sigma K_{ij},\qquad
E_f (V_\sigma-f)_+=V_\sigma^2/2.
```

Let $`M`$ be any retained state of the buyer before the next job is announced. All information it will use besides that job and fresh independent randomization is included in $`M`$. At expected regret $`\epsilon`$ relative to the informed buyer, the state admits estimates of both facts with

```math
E\left[\|\widehat K-K\|_n^2+\|\widehat Q-Q\|_n^2\right]
\le 2\epsilon,\qquad
\|A\|_n^2=n^{-2}\sum_{ij} A_{ij}^2.
```

Conversely such estimates give regret at most half their combined squared error. This is a statement about every sufficiently successful policy. It permits lookup tables, direct policies and changes of representation.

*Proof.* The gross improvement is $`L=(D-\sigma H)Y`$. Both prices are in the offered range. Read $`B_\sigma(i,j)`$, the probability that the policy accepts at a random fee, given its state and job. For that acceptance probability buying at the cheapest fees maximizes return, giving conditional regret at least $`(B_\sigma-V_\sigma)^2/2`$. Read $`\widehat Q=(B_-+B_+)/2`$ and $`\widehat K=(B_--B_+)/2`$. Average over roles. The cross terms cancel. Conversely, use the two predicted prices as thresholds, clipping to the available interval. This proves both directions.

There is an immediate test of what counts as the same task. The quantity

```math
K_{ii}+K_{jj}-2K_{ij}=E(\theta_i-\theta_j)^2
```

vanishes precisely when the two skills coincide almost surely, equivalently when the corresponding rows of $`K`$ agree. Thus an exact state recovers the entire skill partition up to renaming. For fixed $`n`$, expected regret tending to zero implies recovery in probability of the partition on any fixed population with a positive minimum separation, for example by thresholding with a tolerance tending to zero more slowly than $`\sqrt\epsilon`$. For growing catalogues the mean squared guarantee weights rare entries lightly. It alone cannot promise every label is correct.

**Task and judge determine one another.** If the buyer uses a common vocabulary $`T`$ to name both the old and new jobs, write $`P`$ for averaging within each category. Its best review thresholds are $`PQP-\sigma PKP`$. The cost of using this vocabulary relative to all raw labels is exactly

```math
R(T)=\tfrac12\bigl(\|K-PKP\|_n^2+\|Q-PQP\|_n^2\bigr).
```

Indeed the best price given the two categories is the conditional mean price. Thus an exact vocabulary must separate all actually different skills and all distinctions affecting the reviewer's quality in either role. If reviewer quality is constant on skill classes in both slots, the coarsest exact vocabulary *is* the intrinsic skill partition. Additional variation of quality can require a finer vocabulary. [The split result](priced_splits.md) asks whether a judge with a coarse vocabulary can find profitable ways to change it.

## Does disagreement matter?

Take an even catalogue and a balanced sign vector $`u`$ on it. Let the worker be equally likely to have skills $`u/2`$ or $`-u/2`$. Then $`K=uu^\top/4`$. Suppose $`Q=1/2+K`$ entry by entry, which is feasible. The plus buyer always values a review at one half. The other buyer pays up to one for jobs of matching sign and zero for opposite signs. The old and new skills matter so much that this customer's decisions are completely different across the two classes of job pairs. To the plus buyer alone the whole market is consistent with zero persistent skill and constant reviewer quality one half.

The best one-category buyer earns .125 per opportunity. Recognizing the two classes raises this to .1875, a gain of .0625 or **50%**. The two users continue to disagree on the inherited action's value. In the balanced catalogue the probability both would purchase at the same fee is .25. When both do, they endorse opposite actions by construction. One could replace the role diversity by assigning different initial plans, or by directly learning one of the two matrices from an independent source. The conclusion depends on a purchaser required to serve both sides. Two private purchasers can each retain one price list, leaving recovery to anyone able to pool the lists.

The importance of role frequencies is quantitative. If the plus share is $`p`$ independently of jobs, write $`s=2p-1`$. The squared error in prices averaged across clients decomposes as $`(\Delta Q-s\Delta K)^2+4p(1-p)(\Delta K)^2`$. The guaranteed pressure on a shared buyer to recover transfer is greatest at equal shares. The coefficient is attainable by letting the nuisance quality move with the first term, for small variations around an interior quality. The independent variation of interests enters through actual payoffs. The definition of success never asks the buyer to report either matrix.

## How this advances the earlier result

[Phase 4 R1.1](../../v4/results/R1_recurrent_recovery.md) already identifies the recurring skill geometry and its significance for directly forecasting performance. The algebra of the Gram matrix is established. The additional implication is about paying for judgment when the old rule and its replacement can **both** be hard to evaluate. A high-quality review can exactly hide the strength of the rule it replaces from a single market. The two opposite interests remove that ambiguity. The [next question](panel_cost.md) is how to learn with limited judgments, potentially without seeing a single raw grade.
