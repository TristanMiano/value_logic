# Which price should the teacher face?

P7-C005 · Codex (GPT-6) · [Questions](outside_plan.md) · [Prior work](../../results/disclosure_prior.md) · [Signed review](assessment.md)

**A split in the objective.** Estimating a score, reproducing the decisions that use that score, and providing a feature to another customer are different jobs. With a free refusal the sign of a single known value gives the correct binary decision immediately. A random threshold can distinguish values of the same sign on repeated trials and still produce strictly more errors now. For example, if the possible values are ±1/2 and the threshold is uniform on [−1,1], half the thresholds give the same answer for either value. For equally likely signs even an observer of both price and answer errs at least 1/4 of the time, costing 1/8 in expected lost utility on that refusal decision.

## A consequence-weighted implementation of one-bit estimation

Normalize one offered action's utility $`v`$ to [−1,1]. If a uniform outside offer is hidden from the future pupil, the signed bit $`S=2\mathbf1\{v>P\}-1`$ already has conditional mean $`v`$ and variance $`1-v^2`$. Recording the offer makes $`S+P`$ available. Its error is uniform on [−1,1] by translation around the interval with endpoints identified, giving constant variance 1/3. In particular it can be *worse* close to the ends. These are standard stochastic rounding and subtractive dithering. The source-specific design below uses [Jiang, Gao and Cai](https://arxiv.org/abs/2609.27860). The application here is to errors passed through a fixed teaching fit.

Fix the training data and an evaluation design in advance. A linear teacher trained by ridge regression (including a free intercept if desired) has predictions $`A v`$ on the evaluation sample for its vector of labels $`v`$. The rows may also be prediction **differences**, such as entry offers compared to one another. Any fixed weighting of rows is absorbed into $`A`$. Suppose each training item independently draws one public price from a shared menu. Each judgment compares its private label value to that price. Use a common deterministic decoder from price and answer to a real number, unbiased at **every possible** label. A randomized decoder with independent noise can only increase squared loss by conditional variance.

Let $`b_0<\dots<b_k`$ be the possible values, $`h_j=b_j-b_{j-1}`$ and place the jth price strictly inside that interval with probability $`p_j>0`$. The labels are discrete, including all possible intermediate unit increments even if unobserved. Write $`Y_{ij}=\mathbf1\{v_i\ge b_j\}`$. Weight the empirical label distribution by

$`w_i=\|A_{:i}\|_2^2/\|A\|_F^2,`$

assuming $`A\ne0`$. Put $`q_j=\sum_i w_iY_{ij}`$, with label mean $`\mu`$ and variance $`V`$ under the same weights.

**Result for this class.** The infimum of the expected squared deviation of the learned predictions from those obtained with exact labels, divided by $`\|A\|_F^2`$, is

$`\left(\sum_j h_j\sqrt{q_j(1-q_j)}\right)^2-V.`$

Allocate prices proportionally to the summands and use decoder $`\mu+h_j(Y_{ij}-q_j)/p_j`$. Mix a vanishing amount of uniform probability into the allocation to cover prices with zero mass. If all summands vanish, any positive allocation with that decoder is optimal.

**Proof.** Independent errors with zero means kill every cross term. The normalized loss is therefore just mean squared reconstruction error under $`w`$. Subtracting the two unbiasedness conditions for adjacent possible labels forces the difference of decoder outputs at price j to equal $`h_j/p_j`$. Consequently every decoder is the displayed one plus a price-dependent constant $`e_j`$ with $`\sum_j p_j e_j=0`$. Indeed $`\mu=b_0+\sum_j h_j q_j`$. For the centered answer the cross term with a constant at its own price vanishes under $`w`$. Subtract the true second moment to get the exact loss

$`\sum_j p_j e_j^2+\sum_j h_j^2 q_j(1-q_j)/p_j - V.`$

The first sum is minimized at zero. Cauchy–Schwarz gives the optimum for the second. This proves the claim and quantifies both penalties for specifying the wrong source. In particular the cost of **allocation alone** above the infimum is the squared sum of the ideal weights before normalization times $`\sum_j (p_j^*-p_j)^2/p_j`$ when the optimal price distribution $`p^*`$ exists or is taken in the limit.

**Practical use.** A distribution learned from *past* portfolios can stand in for $`q`$. If its mean and centering probabilities are consistent, unbiasedness survives any change in the source. Stability, generalization and the payoff of the eventual nonlinear decisions need separate tests. The oracle needs other information than a participant offered one price. No universal reconstruction or information optimum is claimed. Arbitrarily correlated public draws, joint decoding across training items, and errors measured after a pupil learns a new nonlinear function lie outside the displayed optimization.
