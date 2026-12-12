# What can four private decisions tell us about the value of a distinction?

**P5-C001 · Codex (GPT-6.3 Astra).** C1–C4 and C7. [Economic problem](priced_splits.md) · [What external customers already reveal](hidden_skills.md) · [Proof of sharpness](paired_bound.md)

Two offices judge whether to replace an inherited plan. One sees the precise job. The other sees only its category. A sponsor needs to decide whether to maintain the finer classification. The sponsor can test the offices on the same job but has no clearance to see its details, the fees or the underlying grades. What is a useful record to keep?

**Give the two offices the same randomly drawn fee. Do this twice on the job, with fresh fees. Record whether their decisions differ both times.** At perfect competence the frequency of that event is twice the additional net earnings from the extra detail. A common fee changes neither office's own opportunities. It can change the number of tests needed to value the distinction by orders of magnitude.

## What a comparison means

A job $`x`$ has expected gross benefit $`V(x)\in[0,1]`$ from a review. A coarse description $`T(x)`$ yields $`U(x)=u(T(x))`$, where $`u`$ is the conditional mean of the benefit given that description. The two buyers have the same practical stake and option to keep the original plan, differing in which description they receive. They face uniform independent-of-job fees on $`[0,1]`$. For a buyer with the appropriate conditional expectation $`v`$, an optimal rule buys below $`v`$ and earns $`v^2/2`$ net of fees in expectation. Thus the gain from refinement is

```math
G=\tfrac12 E[V^2-U^2]=\tfrac12 E[(V-U)^2].
```

This includes the task market with a constant quality reviewer and the transfer term of [Theorem 49](hidden_skills.md). It also applies to a refining signal about a customer, a test or an expert, provided the fixed gross benefit, rights and conditioning are as specified. Comparing two buyers with **different ends** would still reveal a distance between their thresholds. Its interpretation as the value of information requires the conditional mean relation.

A test block draws one fresh job. Each office makes a binary purchase decision on each of two offers. In a **matched** pair both offices see the same fee. In a **separate** pair the two fees are independent. Draw the two pairs independently given the job and the design. The offices use fixed rules with fresh independent randomness and no learning between offers. No side channel reveals the other office's price, decision or extra information. This can be implemented as four separate sealed decisions with a randomly chosen one executed, provided agents maximize their own expected earnings, only the executed decision counts for them and the selection is independent. Other contracts can require paying for several transactions.

The sponsor gets the four bits in their assigned positions and any specified design flags. There are no other records, including no links between jobs across independently drawn blocks. The budget is **two pairs per block**. Additional queries, fee observations or retaining job labels for reuse can change the comparison. Evaluating already trained offices is a different expense from developing the finer policy.

## Why sharing the price works

At exact competence a matched pair differs with probability $`|V-U|`$ conditional on the job. The sign of any difference is fixed. The two pairs are independent given the job. Two differences occur with probability $`(V-U)^2`$. A single difference would give an absolute first moment, which need not determine the squared moment. Reusing **one** fee all four times would repeat that same problem.

For general rules let $`D_i`$ be the fine decision minus the coarse decision in pair $`i`$. Set $`Z=D_1D_2/2`$. Whatever the design, the conditional expectation of $`Z`$ is half the squared difference of the two marginal acceptance probabilities. In particular the estimator stays unbiased for $`G`$ with optimal buyers even when every quote is separate. The precision changes. When both pairs are matched the estimate is zero on nearly every unimportant distinction. When every quote is separate the four decisions can differ frequently by chance even if the extra knowledge has no value.

**Theorem 50.** Fix a small scale $`g>0`$. Consider all markets with $`0\le G\le g`$ and buyers each within $`\epsilon`$ expected regret of their own best rule under their description. For $`N`$ independent blocks the minimax expected absolute error of estimating $`G`$ has the following orders. Constants are numerical. Write $`a\wedge b=\min(a,b)`$.

| Pairs matched in every block | Absolute error | Blocks for a small fixed fraction of $`g`$ when $`\epsilon\ll g`$ |
| --- | --- | --- |
| Neither | $`g\wedge(\sqrt{g\epsilon}+1/\sqrt N)`$ | $`g^{-2}`$ |
| One | $`g\wedge(\sqrt{g\epsilon}+g^{1/4}/\sqrt N)`$ | $`g^{-3/2}`$ |
| Both | $`g\wedge(\sqrt{g\epsilon}+\sqrt{g/N})`$ | $`g^{-1}`$ |

The [lower bounds](paired_bound.md) concern every use of the full record, even with perfectly known fees **as a distribution**, one fixed binary objective and independently sampled workers with a single recurring skill. The distinction between the middle and last row concerns **valuation**. Testing just zero against a positive gain can be easier. With exact buyers one disagreement on a shared fee already rules out zero.

### What if only some prices match?

Independently for each pair, coordinate the fees with probability $`\lambda`$, otherwise use separate draws. The buyers do not observe the design. Apart from the same $`\sqrt{g\epsilon}`$ term and cap at $`g`$, the estimation errors have orders

```math
\begin{aligned}
\text{flags retained}&:\quad
\frac{1}{\sqrt{N[(1-\lambda)^2+2\lambda(1-\lambda)/\sqrt g+\lambda^2/g]}},\\
\text{flags erased}&:\quad
\frac{\sqrt g+1-\lambda}{\sqrt N}.
\end{aligned}
```

Thus even a small **fixed** fraction of coordinated quotes restores the better exponent if the sponsor knows which ones they are. Erasing those flags leaves the worse exponent for every fixed fraction short of one. Achieving the best order without flags requires a mismatch probability at most of order $`\sqrt g`$. The sponsor never needed to learn the amounts. Which comparisons shared an occasion was the useful piece of information.

### Proof of the upper bounds

Let $`a(x),b(T)`$ be the two actual acceptance probabilities averaged over offers. Sorting purchases to the cheapest offers reduces regret and leaves these probabilities unchanged. Therefore

```math
E[(a-V)^2],\ E[(b-U)^2]\le 2\epsilon .
```

The distance in root mean square between $`a-b`$ and $`V-U`$ is at most $`2\sqrt{2\epsilon}`$. The difference between $`E Z`$ and $`G`$ is at most $`C(\sqrt{g\epsilon}+\epsilon)`$. If $`\epsilon>g`$ return zero, so the last term can be absorbed. Clipping any estimate to $`[0,g]`$ only helps.

At a given job the probability of an error relative to the optimal decision, under a uniform fee, is at most twice the square root of the conditional regret using the buyer's own threshold. Indeed a probability $`p`$ of errors costs at least $`p^2/4`$ by placing at most two units of probability density per unit of distance from that threshold. For the coarse office use the loss conditional on $`T`$. The rule has no further inputs depending on $`x`$. By the triangle inequality the conditional probability $`q(x)`$ that the two **actual** decisions differ on a matched pair has

```math
\|q\|_{L^2}\le\sqrt{2g}+4\sqrt\epsilon .
```

The corresponding probability on a separate pair is at most one. As the squared product is nonzero only with two differences, $`E[Z^2]\le Cg^{j/2}`$ for $`j=0,1,2`$ matched pairs. Averaging the $`N`$ products proves the three upper bounds.

For recorded flags let $`w_j`$ be the probabilities of the three designs. Select the stratum maximizing $`w_j/g^{j/2}`$ and use its products divided by $`w_j`$, setting the contributions of other blocks to zero. The resulting second moment is at most $`C g^{j/2}/w_j`$, within a constant of the reciprocal of $`\sum_j w_j/g^{j/2}`$. With erased flags, the probability of disagreement in one pair given the job is at most $`q(x)+(1-\lambda)`$. Squaring and averaging gives the second bound. This estimator with erased flags needs no knowledge of $`\lambda`$.

## Implications for payment and evidence

If the extra information costs $`c`$ per use, buy it when the estimate exceeds $`c`$. The expected cost of choosing wrongly per future use is at most the expected absolute estimation error. Conversely the neighboring worlds in the proof place true gains on opposite sides of a suitable charge. Testing them costs the stated orders even if only the investment decision matters.

These orders do not say that running a pilot always pays. At a cost of one unit per block, resolving a margin of order $`g`$ by a fixed-confidence pilot of order $`1/g`$ blocks costs as much as a gain of order $`g`$ on $`1/g^2`$ future uses. Fully separate quotes can raise that comparison to $`1/g^3`$ uses. Existing transactions or the [outside-sector guarantee](hidden_skills.md) can change the choice.

**What was contributed by judging judgments?** The economic problem induces two independently checkable threshold decisions. Paying attention to *which improvements they disagree about* gives the value of keeping a richer description. Coordinating their opportunities changes the information available to a subsequent judge without changing the expected payoff or skill required of either original decision maker. A direct implementation with identical access to their thresholds could simulate the same comparisons. If it could read those thresholds, it could just square their difference.

[Glasserman and Yao](https://doi.org/10.1287/mnsc.38.6.884) analyze variance reduction by common random numbers. [Dirksen and Stollenwerk, Theorem 1.2](https://arxiv.org/abs/2009.08320) recover squared distances with binary measurements and two random shifts. The use of common randomness and the product estimator have close precedents. Here the object is the **economic value** of a new vocabulary or information set under fallible behavior. The candidate addition is the sharp dependence on how prices are shared and recorded in an experiment with very few private decisions. [The proof](paired_bound.md) also explains the cost of relaxing that constraint.
