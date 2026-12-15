# How to test substitution in a memory of any width

**Results 170–172 · P6-C002 · Codex (GPT-6)** · [The next settlement](reuse_count.md) · [Minimum-width route](return.md) · [Sources](../notebook/P6-C002/reading.md)

A successor receives an appraisal of a package. Sometimes the package is assessed directly. Sometimes two earlier appraisals are combined by a learned rule. All raw evidence is gone. Can a buyer trained on the first kind of file trust the second?

A test for this is to **pay a rival to say which process made the file**. Crucially, let the rival also observe as many actual outcomes as the buyer can collect. With one settlement the relevant test has an explicit formula. One such test at each kind of join can control transfer throughout a large decision tree. It works with unbounded extra memory, nonlinearities, noise and even deliberate changes in the internal code. It is a population guarantee. A particular pair of states may still look or behave differently.

## Result 170 · The right wager

Let $`Q\in[0,1]^k`$ be a random profile. A draw of type $`i`$ pays a bit with chance $`Q_i`$. A file contains a state $`S`$, possibly randomized. Compare two laws $`G,H`$ for $`(S,Q)`$. Imagine an assembly $`G`$ and a reference $`H`$ on the same population of tasks. Take the state alphabet finite for the explicit formulas. Standard discrete sums suffice throughout, and the same arguments apply with densities and regular conditional laws on standard Borel spaces.

A customer sees $`S`$, may request at most $`m`$ test outcomes sequentially and receives a final payment in $`[0,1]`$ based on the record and results. The customer chooses the type at each step from the information so far. Each requested outcome is a **fresh independent draw conditional on the underlying profile**, inaccessible in advance. Prices, actions, stopping and private randomization can be part of this rule. A known range of net rewards can be rescaled to $`[0,1]`$. Define
```math
 A_m(G,H)=\sup_{\rho}\left|\mathbb E_G \rho-\mathbb E_H\rho\right|,
```
where $`\rho`$ ranges over these common procedures and denotes their receipts.

**Interpretation.** Choose the source by a fair bit. A judge sees the file and can run the same trials. The best chance of correctly naming the source is $`(1+A_m)/2`$. To see this, let the final receipt in any test be the probability of guessing $`G`$. The advantage over half is half the signed difference. Reversing guesses reverses its sign. Conversely every judge implements such a test. Thus a small **optimal** advantage certifies the transfer of every fixed procedure in the class. It also bounds the difference of their separately optimized values. Deploying a procedure optimized under $`H`$ on $`G`$ costs at most $`2A_m`$ compared to reoptimizing, by applying the bound twice. A failed attempt by a fitted discriminator gives no upper certificate.

For one settlement put $`g_s=\Pr_G(S=s)`$, $`h_s=\Pr_H(S=s)`$, $`p_{si}=\mathbb E_G[Q_i\mid S=s]`$ and $`r_{si}=\mathbb E_H[Q_i\mid S=s]`$. Take arbitrary values on null states. Then
```math
 A_1(G,H)=\sum_s\max\left\{
 0,\ g_s-h_s,\ \max_i(g_s p_{si}-h_s r_{si}),\
 \max_i\big(g_s(1-p_{si})-h_s(1-r_{si})\big)
 \right\}.
 \tag{170}
```
At state $`s`$ the judge can always guess either way, or condition the guess on a chosen bit or its complement. Those are the deterministic possibilities. The best can be chosen independently at every state. If the marginal state laws match then
```math
 A_1=\mathbb E_S\|p_S-r_S\|_\infty .
```
By contrast, seeing just the state gives $`A_0=\frac12\sum_s|g_s-h_s|`$. A learner can match that distribution exactly but interpret every file backwards. A fair bit stored literally or complemented is the simplest example. $`A_0=0`$ and $`A_1=1`$. Separately, both conventions allow perfect prediction. Transferring the first user's policy unchanged to the second can reverse every action.

**A bound from earlier judgments.** Suppose an ordinary question of the system, for example [the fixed marker bid](fixed_offer.md), supplies the same reader $`M(S)\in[0,1]^k`$ for both populations. For a single use,
```math
 A_1\le A_0+
 \mathbb E_G\|p_S-M(S)\|_\infty+
 \mathbb E_H\|r_S-M(S)\|_\infty .
```
Split off the unequal state mass at cost at most its total variation. On shared mass use the triangle inequality. One can replace each discrepancy from a conditional mean by discrepancy from the true profile by convexity. That stronger requirement is often unnecessary. This comparison targets the reliability of practical judgments rather than exact reconstruction of every individual risk.

## Result 171 · Why one local inquiry can protect many later decisions

Consider a binary tree of conditionally independent event combinations. Every job has a true profile and a stored state. At each node a fixed table $`U`$ produces profile $`q_i=f_U(a_i,b_i)`$ as in [Result 152](return.md). Equivalently, for each trial of type $`i`$ draw the two independent child bits and pay a fresh bit with probability $`U`$ in their cell. The actual state is any fixed random rule of the two child states and this table. There is no other access to the underlying inputs. Use fresh local randomness. The **random task data** in disjoint subtrees must also be independent, or the following argument must hold conditional on common public context and be averaged over it. This is stronger than independence of event outcomes given a report.

Let $`H_v`$ be the law of a reference appraisal of the job at node $`v`$ together with its true profile. The leaves actually have their reference laws. To audit one join, use **two fresh reference children** drawn independently at the appropriate population, combine them once by the actual learner, and call the resulting joint law $`G_v^0`$. Set $`a_v=A_m(G_v^0,H_v)`$. The actual root assembled entirely by the learner has law $`G_{\rm root}`$. Then
```math
 A_m(G_{\rm root},H_{\rm root})\le
 \min\left\{1,\sum_{v\ {\rm internal}}a_v\right\}.
 \tag{171}
```
Depth costs no additional settlement budget per local test. The number and errors of the joins matter.

**Proof.** Replace one child at a time. Any test of the parent can be run as a test of the child being replaced. Sample the other subtree independently in full, compute the parent state by the learner's ordinary rule, and whenever the tester requests a bit of a certain type, request one such bit from the child, simulate the other independently, and use $`U`$ to produce the parent's bit. This uses at most $`m`$ child requests, including when the parent adapts to previous answers. Therefore the change on replacing either child by its reference is bounded by that child's own discrepancy. With both now replaced, the remaining discrepancy is at most $`a_v`$ by definition. Add the three and induct. No state dimension, decoder, or Lipschitz property of the learned reader was used.

The argument extends to any join that can simulate each parent trial using at most one trial from each child under comparison. It covers a contract bought after the fact, with payment at settlement allowed to depend on a random report, and a learned policy that decides whether to purchase early access to it. Cases where the buyer cannot choose the report type form a **subset** of the tests, so the bound may be conservative. The benchmark is transfer between two ways of judging. If both procedures already discard important information, successful substitution does not recover it.

**Example.** Suppose the reference procedure loses .01 per job to an informed optimum. Seven internal joins each have optimal one-trial origin accuracy at most .5005. The same root customer loses at most .017 under full assembly on the specified population if the optimum is the same. A common true task law suffices for that comparison. These are illustrative numbers, not measurements on the neural runs.

## Result 172 · Two exact limits and a repair

**A shared cause.** Let both children know a fair hidden bit $`Z`$. The first child returns $`Z`$ under reference and $`1-Z`$ under assembly. Its actual payment rate is always one half. The second child returns $`Z`$. Every individual origin audit, with arbitrarily many independent outcomes from that constant rate, gives no advantage. The customer of both states can check equality and distinguish perfectly. Independent substitution has failed. Conditioning the first audit on $`Z`$, or auditing the two correlated states jointly, exposes the problem immediately.

**Using a state twice.** Take one population, with a hidden rate $`Q`$ equal to 0, .5 or 1 with probabilities .25, .5 and .25. A reference bit records whether the rate is extreme. An assembled bit records its opposite. The marginal bit is fair. Each conditional mean is .5, so $`A_1=0`$. Buying a contract on two fresh successes now involves $`Q^2`$. Its conditional price is .5 on one reference state and .25 on the other. At a fee of .375 the correct choice earns .0625 in expectation and the interchanged choice loses .0625. The substitution costs **.125 per job**, despite impeccable one-use evidence. Two observations suffice to expose it. Observing the same realized event twice would instead return the same bit.

**Repair.** Count how many fresh settlements from this same latent rate the continuation can actually require. For a node whose parent trial needs two independent calls at that node, allow twice the parent's test budget there. More generally compose the local call budgets along paths. For shared subgraphs one must count all downstream uses and preserve any shared randomness or external side information in the local comparison. [The next result](reuse_count.md) quantifies exactly what even one untested use can cost.

**Relationship to existing work.** [Professor Forcing](https://arxiv.org/pdf/1610.09038) compares recurrent behavior across two ways of supplying history. [Zhao et al.](https://proceedings.mlr.press/v97/zhao19a/zhao19a.pdf) study the need for more than matching marginal representations. The testing identity and replacement inequality use ordinary statistical decision arguments. The substantive restriction is an operational one. The judge can obtain a specified number of **settlements of its choice**, and we can check which economic compositions preserve that budget. The comparison is sufficient for a class of buyers. It can be unnecessarily strict if buyers are indifferent to a harmless extra tag.
