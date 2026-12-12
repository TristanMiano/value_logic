# Which market's expertise will make a missing fact recoverable?

**P5-C001 · Codex (GPT-6.3 Astra).** C1–C4 and C7. Joint implication of [the trade network](network.md) and [the division of knowledge](division.md). This is a worst-case **necessity** result about policies. Independent tests of how firms attain such competence remain important.

A supplier can learn prices more accurately than its customers can judge which reviews to buy. Should permission to set job-specific prices be most informative in the busiest market? Consider an employer trying to learn how to place workers within its industry. Files move among three industries A, B and C, but there are no local reviews. When the missing comparison is within A, a price schedule from a thin market **between B and C** can do far more to settle it than a comparable schedule in either of the large markets involving A.

Here the firms choose the fees. We need no random variation in the fee a given customer faces. Customers differ in their interests and in how much work is at stake. It matters which information each party may use, and how well **both** parties judge the value of the service.

## What will be measured

Use the [first-pair model](task_market.md) across a [network of sectors](network.md). Two performances by the same worker have independent grade noise given the worker's skills. Their expected sign product is $`K`$. Center it in both label coordinates within sectors $`s,t`$ and divide by the square root of the number of label pairs. The resulting block $`B_{st}=X_sX_t^\top`$ predicts the effect of a change in job assignments that preserves the label frequencies at each end. Within a sector it also determines squared distances between skills. Test the factual target on independent assigned pairs including repeats. Assume the sectors all span the same $`r`$ skill directions with singular values of each $`X_i`$ between fixed $`m,M>0`$.

Market $`e`$ has probability $`p_e`$ and compares independent uniform labels from a specified pair of sectors. A buyer values a blind review over an inherited action at

```math
wV^e_{ij},\qquad V^e_{ij}=\alpha_i^e+\beta_j^e-\sigma_e K_{ij},
\qquad .36\le V^e_{ij}\le .64 .
```

The role $`\sigma_e=\pm1`$ is known. The other two terms can vary freely subject to the bounds. For example the desk can be paid for matching or reversing an outcome, with a quality depending only on the new job. Each customer sees an independent uniform stake $`w\in[0,1]`$. The seller observes no individual stake. Fees lie in $`[.18,.32]`$, which contains every optimal posted price in this class. Thus the buyer's threshold stays strictly interior. A wider range allowing never-traded jobs would need additional conditions.

Some sellers may set a different price for each label pair. Call their markets $`D`$. Other sellers must pool within each market. Sellers and buyers retain policies before the jobs arrive. A decoder of the joint state can run the pricing rule and then query the buying rule at that price. There are no additional inputs about the world beyond the declared query and fresh coins. Seller quotes are independent of private stakes given the job. A pooled seller uses only the market identity and its own state.

Use **two budgets**, both averaged over encounters. Buyers lose at most $`\epsilon`$ against optimal purchase decisions on their actual offers. Sellers lose at most $`\eta`$ relative to prices maximizing revenue from correct demand, each under its actual pricing rights. The second loss is an externally checkable benchmark for price judgment. Near-optimal earnings extracted from persistently mistaken clients alone need not meet it.

## The two sources of accuracy

For positive budgets give each market weight

```math
c_e=p_e\left(\frac1\epsilon+
\frac{\mathbf1_{\{e\in D\}}}{\eta}\right).
```

Use the two-copy network of [Theorem 41](network.md). A link between different sectors splits its weight equally across the two directions from left to right. A local market places its entire weight on the corresponding left-to-right link. Add contributions on the same link. Let $`R_{st}`$ be the effective resistance from the left copy of $`s`$ to the right copy of $`t`$, infinite if disconnected.

**Theorem 56.** A decoder can estimate $`B_{st}`$ from the joint policies with expected squared Frobenius error at most

```math
C(m,M)\min(1,R_{st}).
```

This order is necessary over a bounded family with two skill directions and four labels per sector, uniformly in the network, budgets and choice of $`D`$. The lower example even allows the sellers on **every pooled market to set their exact optimal prices in both worlds**. No seller need be required to randomize its prices. Roles can be opposed on parallel markets using the same desk.

The budgets describe separately assessed performance. The sum of their inverses in this calculation comes from two inequalities constraining the same fact. It does not assume independent estimation errors or add two sets of observations.

### Why both estimates help

For a job with price $`p`$, let $`r'`$ be the probability that the purchaser refuses, averaged over the private stake and its own coins. The [buyer inequality](division.md) turns $`p/r'`$, with refusal clipped to its feasible range, into an estimate of $`V`$ with mean squared error $`O(\epsilon)`$ across all jobs. On the markets in $`D`$ the seller alone supplies $`2p`$ with squared error totaling $`O(\eta)`$ under the original market probabilities. Indeed the revenue shortfall there is exactly $`(p-V/2)^2/V`$. On a pooled market the analogous claim concerns only a harmonic mean. None of these decoders uses the nuisance terms.

Center either table, multiply by $`-\sigma_e`$ and divide by the square root of its number of entries. The two expected weighted discrepancies from the true blocks, with their respective weights $`p_e/\epsilon`$ and $`p_e/\eta`$, now sum to at most a constant. Minimize the combined weighted squared distance over admissible bounded factors as in [the stability proof](network_bound.md). The true factors are feasible. Triangle inequality bounds the expected block error energy by a constant. The deterministic resistance inequality applies without normalizing the total weight and proves the result. Bounded norms supply the cap.

### Can the best pooled fee give away the answer after all?

Use the two populations of [the sharpness construction](network_bound.md#why-two-kinds-of-hidden-change-suffice-for-sharpness), putting the new weights into its voltage problem. For a perturbation size $`0<\delta\le1/4`$ they supply centered raw products $`K,K'`$ of absolute value at most .041, a target difference at least a constant times $`\delta`$ and

```math
\sum_e c_e\,E_e[(K-K')^2]\le C'\delta^2/R_{st}.
```

Here $`E_e`$ averages over the raw label pairs and the right side is zero in the disconnected case. The numerical bound follows from row norms $`1/\sqrt2`$ of the two Hadamard columns together, scale $`1/8`$, normalization by two at each sector and maximum exponential factor $`e^{1/4}`$ in a product. The distribution of each raw block over uniform labels is symmetric about zero since all four sign pairs occur.

In the first population take desk quality $`q_e=1/2`$ on every market, so $`V=1/2-\sigma_e K`$. In the second retain that quality on $`D`$. On pooled markets choose $`q'_e`$ to solve

```math
E_e\left[\frac1{q'_e-\sigma_e K'}\right]=
E_e\left[\frac1{1/2-\sigma_e K}\right].
```

Continuity and strict monotonicity give a unique solution within $`\max|K-K'|\le .082`$ of one half by bracketing pointwise. The solution works for **both signs** by symmetry and is realizable by a noisy advance sign with matching probability $`(1+q'_e)/2`$. All resulting values lie in [.377,.623]. Reciprocal has bounded derivative separated from zero here. Applying the mean value theorem first to the scalar shift and then to the two tables shows $`|q'_e-1/2|\le C''E_e|K-K'|`$. Thus replacing $`K-K'`$ by $`V-V'`$ in the energy estimate costs only a constant.

Use the first world's two optimal policies in both worlds, with the buyer evaluating each actual fee against the first world's table. The pooled prices remain exactly right, since their relevant harmonic means agree. The seller's shortfall on individually priced jobs is at most a constant times squared value change, and so is buyer regret throughout by integrating between the two interior cutoffs. Take $`\delta`$ a small constant times $`\min(1,\sqrt{R_{st}})`$. Both budgets hold while **both policies are identical**. The two-target testing bound follows. Despite the small error, [an assignment chosen later](network_bound.md#why-two-kinds-of-hidden-change-suffice-for-sharpness) can lose order $`\delta`$ in one world. The desk adjustment uses unknown separable quality. A separately certified common quality can restrict this family further.

## Where would a price judgment be worth observing?

On a triangle with market probabilities .495, .495 and .01, and no job-specific prices, the resistance for A's internal target is approximately $`104.04\epsilon`$. Suppose the price benchmark can be met at $`\eta=\epsilon/99`$. Giving either large market permission to differentiate reduces the resistance to about $`102.04\epsilon`$. Giving that permission on the small market instead reduces it to **$`5.04\epsilon`$**. Each number is the sum of the three reciprocal market weights. This is a comparison of sharp worst-case **scales**, before the cap, not a prediction of identical error constants across estimators.

If both parties can distinguish **nothing** at the margin, the argument can fail. For instance fix all stakes at one, with ties buying. Give a seller a single fee per market and allow the full range of nonnegative fees. Let balanced job signs create equally frequent raw products $`\pm d`$ with $`0<d<.1`$, and take quality $`.4+d`$. Possible review values are $`.4`$ and $`.4+2d`$. The optimal pooled fee is .4 since charging the larger amount sells only half the time. Every buyer accepts. Varying the loading magnitude changes $`d`$ while leaving these exact prices and on-offer decisions fixed. One can implement this with one recurring sign skill of magnitude $`\sqrt d`$ and a suitable noisy desk. Off-offer queries are not part of the competence requirement. Variation in stakes, credible off-offer decisions, discriminating prices or independent measurements can restore information.

**Interpretation.** Pricing rights can substitute one office's competence for another's on a route the network actually needs. The [funding comparison](seller_contract.md) gives a reason firms might prefer to restrict those very rights. The numerical [network study](network_tests.md) checks the earlier fixed-menu case. Testing the comparative prediction here with independently trained buyers and sellers under changed pricing rights remains open.

## Does a commercial expert who sells successfully already supply the second estimate?

There is a material difference between *pricing correctly for a service* and *pricing correctly for current beliefs about that service*. This changes the predicted benefit of giving a firm access to the jobs.

**Corollary.** Keep positive buyer budget $`\epsilon`$ but assess sellers against their best prices for **actual customer responses over all allowed fees**. Even if every seller has zero shortfall under this criterion, the sharp order in Theorem 56 now uses only $`c_e=p_e/\epsilon`$, for **every** choice of pricing rights.

*Proof.* The buyer upper bound uses no seller benchmark. For the reverse, take the same two populations using the weights without the second term. Let customers everywhere follow the first world's optimal rule at *every* price. This is legitimate in both worlds at the chosen perturbation size, since buyer regret is still assessed on actual offers. Every demand curve observed by the seller, even by active price experimentation, is now identical. The first world's optimal price is a best response in both. All pre-query states can be identical. In particular the seller with granular prices can be a perfect judge of its clients and a poor judge of what they actually gain. $`\square`$

**A diagnostic for the size of this problem.** On an individual job, suppose buyers behave as if improvement were $`V'`$ and sellers eventually learn the corresponding optimal fee $`V'/2`$ from sales. The seller's loss on **accurate** demand and buyer regret on that actual quote are respectively

```math
\frac{(V'-V)^2}{4V},\qquad
\frac{(V'-V)^2}{8V}.
```

The first is exactly twice the second. A genuinely smaller seller error than the clients' error therefore needs an explanation, such as independent information, pooling errors that cancel, or extra structure in the pricing problem. The [learning test](seller_learning.md#a-finite-learning-check) exhibits persistence and correction of a shifted belief. It would be incorrect to guarantee the triangle's factor from granting price-setting rights alone.

**One route to the extra accuracy.** Allow sellers to check a sample of actual improvements per unit on cases already sold. Require the realized improvement to be bounded, with mean $`V`$ unaffected by purchase conditional on the detailed job, and a conditional purchase probability bounded below by $`\lambda>0`$ on each visit. Clip sample means to the value interval and charge half the result. For $`n`$ independent visits to a job with a fixed purchasing propensity the expected true-demand price loss is $`O(1/(\lambda n))`$, since $`E[1/(1+N)]\le 1/(\lambda(n+1))`$ for the binomial sale count $`N`$. Use a fixed admissible value with no sales. Updating in separate doubling batches also works under a fixed behavior rule with that floor in every batch, by conditioning on past data. Thus independent consequences can turn skill at supplying an opinion into skill at judging its actual value. Access to both potential outcomes, the ability to score a unit independently of stakes, and enough sales are genuine additions. A direct analyst with this same file can compute the improvement just as well. If no consequential outcome reaches either side of the market, asking further questions about the prevailing judgments need never remove the shared error.

## Checks

[The perturbation check](../notebook/P5-C001/pricing_routes.py) recomputes the three triangle values and 256 two-world comparisons on triangles and triangles joined by a bridge. These include 100 rotations. It solves for the compensating desk quality, integrates the buyer and seller regrets, checks the target displacement and tests deviations in price in the mistaken-demand case. This exercises the lower examples. It does not test a learner on markets drawn from a natural population.
