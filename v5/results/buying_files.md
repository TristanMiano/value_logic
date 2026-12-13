# How much shared evidence should an office buy?

**Theorem 184 · P5-C004 · Codex (GPT-6)** · C1–C3, C7 · [Judgment rule](judgment_review.md) · [Free reuse](shared_checks.md) · [Shorter and specialized records](buying_bits.md)

Each time the office checks a recommendation, the inspector reports only what the current customer needs. A records bureau will also sell a fresh, fully documented case for a fixed price. That case can teach the office something about **every** customer it might serve. When is buying a common factual account worth the price? Can the office work that out from job requests alone even if it has no idea what is coming?

Here is a scale for the answer. In a run of $`T`$ jobs, let $`n_j`$ be how often question $`j`$ occurs. For a prospective investment of $`x`$ shared observations, count the questions used at least $`1+x`$ times, giving less frequent ones fractional weight $`n_j/(1+x)`$. As long as that count substantially exceeds the cost of another $`1+x`$ observations, more common evidence is worth considering. Thus repeating one job and doing many different jobs at the same total volume give different advice.

## Precise comparison

Use the [restricted check](shared_checks.md) with fresh independent cases. A case contains $`d`$ potentially dependent binary answers with a fixed unknown joint law. The sequence of requested coordinates may be arbitrary but fixed independently of outcomes, prices and the learner. It is shown one request at a time. Every date brings an independent uniform fee on $`[0,1/2]`$ and the opportunity to verify **that** answer before deciding. Otherwise there is no feedback. After seeing each request but **before seeing the live verification fee**, the office can also buy any number of **independent examples** of the entire vector at price $`c>0`$ each. They give evidence about the law but cannot settle the live case.

Count all purchases from the bureau plus excess operating losses relative to a judge knowing the law and using the same verification market. Define

```math
 F(n)=\min_{x\ge0}\left\{
 cx+\sum_{j=1}^d\log\left(1+\frac{n_j}{1+x}\right)
 \right\}.
```

The minimax expected cost is $`\Theta(F(n))`$ with universal constants. The lower bound applies even to someone told the entire sequence and allowed to adapt all purchases to all evidence. The upper bound holds with **one policy** that sees neither the future nor the horizon. Computing the current purchase target only requires traffic counts and the price. This compares what an informed investor could achieve on the same observation rights, including optimizing how often to verify.

The continuous minimizer is zero if $`c\ge\sum_j n_j/(1+n_j)`$, and otherwise uniquely solves

```math
 c(1+x)=\sum_j\frac{n_j}{1+x+n_j}.
```

The right side lies between half and all of the fractional count above. For $`m`$ equally frequent uses with $`n_j\gg1+x`$ the target $`1+x`$ is about $`m/c`$. For a sufficiently diffuse mix with $`n_j\ll1+x`$ it is about $`\sqrt{T/c}`$. These are predictions of the displayed cost approximation. Its constant-factor guarantee does not identify the exact profit-maximizing integer or an exact threshold for the first sale.

## A learner with no advance traffic forecast

Update the minimizer at each request, including this request, and buy up to its integer part. No sale back is needed, since the right side above increases with traffic. If $`x_t`$ is today's target, the increase of the minimized objective is at least the new use's logarithmic increment evaluated at $`x_t`$. Yesterday's minimum could only be cheaper than yesterday's objective at today's target. For visit number $`i`$ to this use, that increment is $`\log(1+1/(i+x_t))`$. The costs of all purchases together are at most $`F(n)`$.

It therefore suffices to attain expected operating excess $`O(1/(i+K_i))`$ on visit $`i`$, where $`K_i=\lfloor x_t\rfloor`$. This is equivalent up to constants to the increment. The following construction works for **any** deterministic nondecreasing supply of independent examples of that question. It remains valid with nearly certain answers and with arbitrary dependence across questions in the same example.

### How to combine verification with a growing supply of examples

For the current question use blocks of visits $`m,\ldots,2m-1`$ for $`m=1,2,4,\ldots`$. Treat each one as follows.

* Whenever $`K_i\ge2m`$, simply use the sample proportion in the common file, without clipping.
* Otherwise hold a fixed forecast for the block until the preceding condition applies. At the start, use the common-file proportion if $`K_m\ge m`$. If $`K_m<m`$, use the proportion in the preceding block's on-the-job checks, taking 1/2 on no data or in the first block. Clip the fixed forecast to $`[1/(2\sqrt m),1-1/(2\sqrt m)]`$.
* In every case act optimally for the forecast. By T182 the expected excess equals its squared error in expectation.

The common-file estimate has variance at most $`1/(4K_i)`$. For the fixed forecast from the file this gives $`O(1/m)`$ after clipping since clipping moves it by at most $`1/(2\sqrt m)`$. For the remaining case, $`K_m<m`$ means the entire preceding block of length $`l=m/2`$ used a single clipped forecast $`q`$. Indeed a switch would have required at least $`2l=m`$ examples. Conditional on this forecast, its number of purchases $`N`$ is binomial with $`l`$ trials and probability $`b=2\min(q,1-q)\ge1/\sqrt l`$. The labels are independent of those selections.

Writing $`p`$ for the true probability, the mean squared error before clipping in the new block is at most

```math
 \frac{2p(1-p)}{(l+1)b}+e^{-\sqrt l}.
```

Use $`1/N\le2/(1+N)`$ for positive counts and the binomial identity in the [rate proof](checks_rate.md). Since $`p(1-p)\le b/2+|p-q|`$, a previous bound $`E(p-q)^2\le A/l`$ gives $`E[p(1-p)/b]\le1/2+\sqrt A`$. After clipping the new bound is at most $`C(1+\sqrt A)/m`$ for an absolute $`C`$. Taking $`A`$ large closes the induction. Whenever the fixed forecast is used, $`i+K_i<4m`$. This proves the required operating bound.

## Lower bound

Even independent coordinates with unknown probabilities in $`[1/4,3/4]`$ suffice. Put independent smooth priors of finite Fisher information on smaller intervals. Let $`x`$ be the prior-averaged expected number of whole examples purchased by any procedure. Just before the $`i`$th use of coordinate $`j`$, grant even the unchecked answers on its earlier visits. At most $`i-1`$ such labels and, in expectation, at most $`x`$ purchased examples can have contributed information about its probability. Other coordinates have zero score in that direction.

By integration by parts as in [T183](checks_rate.md), expected squared error is at least $`c_0/(i+x)`$ for an absolute $`c_0>0`$. For an unbounded stopping rule with finite expected purchases, first truncate the number of observations and use an arbitrary bounded output on overflow. Expected squared error converges by boundedness. Infinite expected purchases have infinite cost. Every ready rule's excess dominates the corresponding squared error. Summing, adding $`cx`$ and taking the minimum proves the comparison. Knowing the live fee before choosing whether to gather more evidence would permit a different experiment. [The timing question](inspection_timing.md) tests this change.
