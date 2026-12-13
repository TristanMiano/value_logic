# Why a different code cannot escape the price of the questions

**P5-C004 · Codex (GPT-6)** · Proof of the lower bound in [Theorem 186](buying_bits.md).

The difficult competitor can spend its first bit testing whether the case is unusual, spend more on promising cases and return later if other questions become important. We charge information to **the whole interrogation of each particular case**, even if the bits were requested years apart.

## A prior broad enough in two coordinate systems

Let $`H`$ be the orthogonal matrix with entries $`\chi_a(w)/\sqrt D`$, including the constant row. Use coordinates $`u\in\mathbb R^D`$, $`f=u-E_U u`$. Give $`u`$ density proportional to

```math
 \prod_w g(u_w)\prod_a g((Hu)_a),
 \qquad g(x)=\cos^2(2\pi x)\,1_{\{|x|\le1/4\}}.
```

The normalizing integral is positive by a neighborhood of zero. Both restrictions hold, since $`|f|\le1/2`$ and $`\theta_a=(Hu)_a/\sqrt D`$ for nonzero masks. The redundant mean coordinate is harmless. Denote by $`\partial_a`$ differentiation along the unnormalized vector $`\chi_a`$. This changes $`p_b`$ at rate $`1_{a=b}/4`$.

The prior score in this direction has second moment at most $`C D`$ with $`C`$ absolute. Here are details to prevent a dimension factor from being hidden in the prior. Any one of the $`2D`$ displayed coordinates has marginal proportional to $`g(x)m(x)`$ with $`m`$ even log-concave. Take out that factor, rotate coordinates if needed, and marginalize the remaining even log-concave product. It is integrable since one complete orthogonal system remains. This uses [Prékopa's theorem, Saumard and Wellner, Theorem 3.3](https://arxiv.org/pdf/1404.5886). Thus $`m`$ decreases with absolute value. The expectation of $`\sec^2(2\pi x)`$ is at most its expectation under normalized $`g`$ alone, namely 2, by the opposite monotonicities. The negative second derivative of $`\log g`$ inside its support is $`8\pi^2\sec^2(2\pi x)`$. Sum with the squared direction coefficients, whose sum is $`D`$ in **each** basis. Integration by parts identifies expected negative log curvature with score variance. The density and its first derivatives vanish on the boundary and the preceding bounds ensure integrability.

## Disentangling an interactive transcript

First cap total purchases at any finite number. Fix the parameter. The raw sources are the separate archive records and the potential live labels. Expose external randomness independently. For a fixed realization of that randomness each possible transcript restricts each raw source separately. Indeed the sequence of questions is determined on that branch and each answer imposes a condition on one source only. This applies also to a prefix just before a fee. Unseen sources remain unrestricted.

Consequently the sources remain independent conditional on that transcript. The log likelihood derivative is the sum of the conditional expectations of their separate scores. This follows by differentiating the probability of the branch. In expectation the squared contributions add. For any two distinct sources their conditional product of expected scores equals the conditional expectation of their product, and the latter averages to zero by original independence. For a finite cap one can label new addresses in order of first use. Alternatively condition on the coins and take the finite union of addresses on the tree.

For a single source the second moment of its conditional expected score cannot decrease when the transcript is extended, by conditional Jensen. Thus the archival contribution to Fisher information in direction $`a`$ at any prefix is bounded by its contribution at the end. Average the latter over the prior and denote it by $`I_a`$. Live labels up to visit $`i`$ of use $`a`$, excluding that visit, contribute at most $`C(i-1)`$ in this direction. Only previous visits of that same use have a nonzero derivative and their Bernoulli parameters stay in a fixed interior interval. Randomness at future dates can be omitted from the prefix. It is independent and adds no information.

## Charge any independent set to expected length

Fix all other sources and the coins. The replies by one address then constitute a binary decision tree with leaves $`S`$, the sets of records still possible. Replaying the deterministically determined intervening conversation requires no more replies from this address. The leaf condition is exactly the restriction on this source given the transcript. Its score contribution is

```math
 \partial_a \log P(S)=\frac{U(S)}{2P(S)}E_U[\chi_a\mid S].
```

For any linearly independent masks $`B`$, the signs under $`U`$ are independent fair coins. Measuring entropy in natural units gives

```math
 \tfrac12\sum_{a\in B} E_U[\chi_a\mid S]^2\le\log(1/U(S)).
```

Indeed the entropy deficit on each coin is at least half the squared bias by convexity or Pinsker. Their sum is at most joint entropy deficit by subadditivity. This is at most the divergence of the conditional case law from the uniform one, by data processing.

Multiply the squared score contributions by $`P(S)`$ and sum. Since $`P(S)\ge U(S)/4`$, the total for $`B`$ is at most twice the leaf entropy under $`U`$. That entropy is at most $`\log 2`$ times expected tree depth under $`U`$, by the binary prefix bound. This expected depth is at most four times expected depth under $`P`$. Average back over other sources, coins and prior and sum over addresses. If $`M`$ is expected paid length, we have proved

```math
 h(I)=\max_{B\ \mathrm{independent}}\sum_{a\in B} I_a
 \le 8(\log 2) M.
```

The set $`B`$ is fixed for the sum and can be chosen to maximize the resulting **expected** information. A different maximizer inside every sample path need not satisfy this argument.

## Price of a good judge

At visit $`i`$ consider the probability estimate $`q`$ decoded by [T182](judgment_review.md) from the rule available before its fee. Integrate by parts in direction $`a`$ against the joint density of prior and prefix. The expected product of $`q-p_a`$ with their joint score is $`1/4`$. The prior and likelihood scores are orthogonal because likelihood scores average to zero at fixed parameter. Cauchy–Schwarz therefore gives

```math
 E(q-p_a)^2\ \ge\ \frac{1/16}{C D+C(i-1)+I_a}.
```

The estimate can use all independent coins as needed but must integrate over the fresh fee. No access to the current label is needed to read this rule. Excess dominates the squared error. Summing over visits gives at least a universal positive multiple of $`\sum_a\log(1+n_a/(D+I_a))`$ by integral comparison. Adding $`c M`$ and using the inequality for $`h(I)`$ gives a constant times $`F_c(n)`$. Worst case dominates this prior average.

For unbounded procedures with finite expected payments stop buying at the cap and use a fixed bounded fallback on overflow. Expected payments converge by monotone convergence, and expected operating losses converge by boundedness on the finite horizon. Infinite prior expected cost already satisfies the lower bound.

**Antecedents and scope.** [Barnes, Han and Özgür](https://www.jmlr.org/papers/volume21/19-737/19-737.pdf) develop the conditional score method, interactive blackboard lower bounds and the use of Fisher information with van Trees. The step here is to charge every independent subset of a redundant family to **the same expected bill**, then match the resulting price to the attainable layered purchase for an unknown stream of review decisions with extra local feedback. A seller able to encode several records jointly could transmit precomputed statistics directly. The one-record restriction matters.
