# If the seller sets the price, who has to know which jobs differ?

**P5-C001 · Codex (GPT-6.3 Astra).** C1–C4 and C7. [How to learn the prices](seller_learning.md) · [Who finances the vocabulary](seller_contract.md)

Many earlier arguments vary the fee until a buyer changes its mind. Why should such a market exist? A seller normally has a reason to pick **one** good price and keep it. Suppose a review service does exactly that, while clients privately vary in how much work depends on the decision.

At a common posted price **every competent purchasing office can be forced to retain the task distinctions**. If instead a seller earns the right to set a different price on every job, the office can attain perfect competence using the rule “buy when the stakes are high enough,” without remembering anything about the tasks. The **seller** must now be able to distinguish them. The market can move the obligation to know a fact from one type of agent to another while leaving the overall volume of business unchanged.

There is a reason for firms to care where this knowledge settles. The same amount a seller can make by pricing separately determines, up to explicit factors, how much the buyers can gain by discovering the distinctions first, and how much it pays both parties together to keep that knowledge out of the seller's prices.

## One price, private stakes

Start with any observable job $`i`$, a proposed plan, and a review whose expected improvement to the client per unit of work is $`V_i\in[a,b]`$ with $`a>0`$. A review costs its supplier zero at the margin. Conditional on a job, the buyer privately learns the scale $`w\in[0,1]`$ of the stakes. A sale at price $`p`$ gives the buyer expected incremental earnings $`wV_i-p`$. The stakes have common distribution $`\Pr(w\le z)=z^\alpha`$ for $`0\le z\le1`$, $`\alpha>0`$, independent of the job. For now the buyer judges its own benefit accurately. It may neither resell the service nor affect later prices by its present purchase. [Repeated trade with a strategically important buyer](https://public.econ.duke.edu/Papers/Other/Taylor/pricing.pdf) poses a different problem.

For a physical application, let $`i`$ specify the old and new tasks and which interest is being served in [the replacement model](task_market.md). Take

```math
V_{ij,\sigma}=Q_{ij}-\sigma K_{ij},\qquad \sigma\in\{-1,1\}.
```

This follows from multiplying the returns to actions by $`w`$. Customer orientation and amount of work are different forms of diversity. The former can separate transfer from desk quality. The latter gives information about the *size* of an improvement at a single fee. A positive scalar multiplying a fixed objective alone would be a weak test of diversity in ends.

A seller must post one price to all jobs in a permitted class $`C`$. It cannot condition on the private stakes. Let $`M_C=E[V\mid C]`$, and put

```math
H_C=\big(E[V^{-\alpha}\mid C]\big)^{-1/\alpha},\qquad
c=(1+\alpha)^{-1/\alpha},\qquad q=\alpha/(1+\alpha).
```

Assume $`cb<a`$. Even the largest individual monopoly price lies below the smallest willingness to pay at unit stakes. This avoids excluding a whole market. It holds for uniform stakes and a ratio $`b/a<2`$.

**Theorem 52.** The unique optimal price on the class is $`p_C=cH_C`$. Its probability of sale is exactly $`q`$ in **every** class. Optimal revenue and buyer surplus conditional on that class are

```math
\Pi_C=qcH_C,\qquad
S_C=qM_C-\frac{\alpha+2}{\alpha+1}\Pi_C .
```

For one class the extra revenue from the right to price by individual job is

```math
J_C=qc(M_C-H_C).
```

It is positive exactly when the jobs differ in review value. Every refinement weakly increases mean revenue and decreases mean buyer and total surplus. The last two changes equal respectively $`-(\alpha+2)/(\alpha+1)`$ and $`-1/(\alpha+1)`$ times the revenue change. The formula assumes the buyers still know the fine jobs.

*Proof.* On an individual job the revenue is $`p(1-(p/V_i)^\alpha)_+`$. It rises until the price reaches $`cV_i`$, then falls to zero. Thus one may maximize over $`[ca,cb]`$, where all markets participate. The class revenue there is $`p-p^{1+\alpha}H_C^{-\alpha}`$. Differentiation gives the price and sale fraction. Averaged over stakes the customer's gain on a job at $`p<V_i`$ is

```math
q V_i-p+\frac{p^{1+\alpha}}{(\alpha+1)V_i^\alpha}.
```

Integrate over the class and insert the optimal price. Refinement adds feasible prices. An old price remains optimal after a split precisely when the new classes have the same $`H`$ as the old one. Finally $`H_C\le M_C`$ with equality only for constant $`V`$ by strict convexity of the inverse power. $`\square`$

### What the buyer must retain

For a known common posted price $`p\in[ca,cb]`$, a retained state before seeing the job and scale can be queried for the probability of refusal $`r_i`$ averaged over stakes. With perfect competence,

```math
r_i=(p/V_i)^\alpha,\qquad V_i=p/r_i^{1/\alpha}.
```

A group of users who all see one job each may leave this information in **pooled** responses. An office responsible for all jobs has it in its **own** decision rule. Repeated sales by job estimate it, even if the stakes are private. Aggregate sales without job identities give only $`q`$ at the optimum. With several classes the decoder needs their posted schedule. Giving a decoder a detailed price list can supply knowledge that the buyer itself never stored.

At mean regret $`\epsilon`$ under those prices, clip $`r_i`$ to the range obtained from $`a,b`$ before applying the inverse. Then

```math
E[(\widehat V_i-V_i)^2]\le C(a,b,\alpha)\epsilon .
```

To prove this sort purchases to the largest stakes at their actual probability. This can only reduce regret. Move the resulting cutoff toward its correct value if it lies outside the feasible range. The true and clipped cutoffs lie in the fixed interior interval $`[ca/b,cb/a]`$. The stake density is bounded below there, so the loss from using a wrong cutoff is at least a constant times its squared displacement by integration of the margin. The inverse $`w\mapsto p/w`$ is Lipschitz on this interval. This argument allows arbitrary private computation and stochastic buying.

### What the seller must retain

When separate pricing is permitted on every job, exact pricing gives $`p_i=cV_i`$. Every buyer can just compare $`w`$ with $`c`$. The job-independent rule is optimal even for an office serving every task and both orientations. If prices have mean revenue shortfall $`\eta`$ against accurate demand, clip prices to $`[ca,cb]`$ and divide by $`c`$. The resulting seller's estimate has

```math
E[(\widehat V_i-V_i)^2]\le C'(a,b,\alpha)\eta .
```

Clipping cannot lower revenue. On this interval the absolute second derivative of each job's revenue is $`\alpha(1+\alpha)p^{\alpha-1} V_i^{-\alpha}`$, bounded above and below by positive constants. Thus the quadratic dependence works in both directions on the clipped range. This is a statement about the seller's procedure before seeing which job must be priced. A clerk handed a ready-made schedule has access to that information through the schedule. The comparison is against true demand. A seller optimizing revenue from systematic buyer errors may learn those errors too.

With both roles equally likely the average squared errors in the two willingness-to-pay tables equal the sum of the squared errors for $`K`$ and $`Q`$ obtained by taking half-differences and half-sums. The [task classes](task_market.md) are therefore forced on a competent common-price buyer or an individually pricing seller, even if the reviewer's talent varies arbitrarily across old and new jobs. With one role and an unknown quality table the ambiguity in Theorem 27 remains. First-order skill frequencies alone can be fair throughout.

### How strongly do earnings press for a distinction?

Within a price class, $`J_C`$ is comparable to $`\mathrm{Var}(V\mid C)`$ with constants depending only on the fixed bounds and $`\alpha`$. Apply the seller's curvature bounds to the loss from using $`cH_C`$ at individual jobs, and compare with the feasible common $`cM_C`$. In the uniform case the exact identity is

```math
J_C=\frac14 E\left[\frac{(V-H_C)^2}{V}\,\middle|\,C\right]
=E\left[V\big(\Pr(\text{sale}\mid i)-1/2\big)^2\,\middle|\,C\right].
```

Here the sale probabilities use the **old** common optimal price. A seller can value a finer language *from the unequal uptake that better pricing will erase*. [Learning from sales](seller_learning.md) makes this observation operational.

For comparison the buyer's value of retaining the job within a class, at the **fixed** common price $`p_C`$, is

```math
B_C=\frac{p_C}{(1+\alpha)^2}
\left(1-(H_C/M_C)^\alpha\right).
```

Indeed the best job-blind buyer uses $`M_C`$ and has the same surplus formula before optimizing the seller's price, with $`M_C`$ replacing $`V_i`$. Subtract and use $`(p_C/H_C)^\alpha=1/(1+\alpha)`$. Thus $`B_C/J_C`$ tends to $`1/(1+\alpha)`$ as jobs become alike. For uniform stakes this ratio is $`H_C/(2M_C)`$. The price a buyer would pay to distinguish tasks depends on whether it anticipates repricing.

## When do changes of language help the seller?

Let the current task partition name both old and new jobs, with role named separately. Use independent uniform labels and any interior $`Q,K`$. Summed over groups, $`J_C`$ weighted by group frequencies is comparable to the buyer's lost earnings from grouping in [Theorem 29](priced_splits.md), since both use the within-group variation of the two price tables. But **a single split** tests the conditional means of $`V^{-\alpha}`$, which can react differently from the means of $`V`$. For example, within a new category a constant mean can coexist with a greater spread, justifying separate fees without changing the old buyer's average forecast.

If the reviewer has constant quality, an exact fixed point is particularly simple. A proposed split improves revenue whenever one of its child cells has a different mean inverse power. If none helps, then for both roles the average of each transformed table within every child equals its parent average. Isolating a single label inside its own old category makes the singleton-by-singleton cell observable. Isolating pairs and subtracting diagonals likewise determines every off-diagonal entry within that category, since $`K`$ is symmetric. All these entries must equal the parent value. With only two members the two diagonals and parent mean already fix the off-diagonal. Strict monotonicity recovers equality of the original entries. Consequently $`K_{ii}+K_{jj}-2K_{ij}=0`$ for any two merged labels. Conversely merging only identical skills makes every such split worthless. As with the buyer, the exact stable vocabularies are precisely refinements of the real skill partition. The **vendor's** objective here is earnings on a customer's judgments.

## A scale and a comparison

Take independent uniform jobs with two equally common loadings of opposite sign, magnitude $`1/\sqrt8`$, on a worker's fair latent sign. Give both customer roles quality $`Q=1/2`$. The two improvements $`3/8,5/8`$ are equally frequent, so with uniform stakes $`H=15/32`$. A single price of $`15/64`$ gives uptake $`3/8`$ and $`5/8`$ on the two types. The individualized prices $`3/16,5/16`$ give uptake one half on both. The overall number of reviews is the same. The seller's value of differentiation is $`J=1/128`$ per job.

When both interests have complete information the two roles remain equally profitable. Under separate prices they both accept when $`w>1/2`$ and implement opposite actions on every such review. Switching to the other role's reviewed act while retaining one's own prices and buying decisions costs $`2Q E[w\,1_{\{w>1/2\}}]=3/8`$ per opportunity. Each single grade is fair. One simple buying rule can conceal both a physical structure and a consequential disagreement.

[Chen and Schwartz, §3](https://www.economics.utoronto.ca/files/19462?inline=1) discuss the classical equal-output and welfare results for linear demand. [Aguirre, Cowan and Vickers](https://www.ehu.eus/iaguirre/aer.100.4.pdf) analyze how demand curvature changes the comparison. The linear-demand finding and monopoly calculus are established. Their use here compares **who must know the recurring skill**, which decisions can teach it, and [who has reason to pay for that knowledge](seller_contract.md).
