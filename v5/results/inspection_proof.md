# Why the decisions alone can pay the cost of learning

**P5-C004 · Codex (GPT-6)** · Proof of [Theorem 205](inspection_design.md). All dimensions, uses, methods and the world family are fixed while the horizon grows. All probability statements average over the stated prior unless otherwise indicated.

## 1. What the institution must spend and what it gets to see

Give the analyst the full history through date $`n`$, including any private randomization so far. For a proposed use on the next job let $`g,h,u`$ be conditional probabilities of answering one, answering zero and checking, averaging over the fresh fee and any remaining coins. Set $`q=g+u/2`$. Write $`B_n`$ for the posterior covariance of $`\theta`$ and $`\bar p_a`$ for the posterior mean of $`p_a`$. The conditional excess before the surcharge equals

```math
 \mathrm{tr}(A_w B_n)+
 \sum_a\mu_a w_a\left[
 (q_a-\bar p_a)^2+g_a h_a+
 E(C\,1_{\rm check}\mid a,\text{history})-u_a^2/4\right].
```

This is [T182](judgment_review.md) averaged over the posterior. Every displayed penalty after the trace is nonnegative, with the last two terms involving $`C,u`$ taken together. The trace already accounts for the information a direct learner with every purchased answer could extract. Keeping less can incur further loss. Under leading efficiency even the sum of the extra decision penalties must be $`o(\log T)`$ by the proof below.

Let $`x_{n,ae}`$ be cumulative method counts divided by $`n`$. For any rule with $`R_T=O(\log T)`$ and any $`1\le n\le T`$, each of the following expected absolute discrepancies is $`O(\sqrt{\log(T+1)/n})`$.

* The row sum of $`x_n`$ from $`b_a`$.
* The empirical number of answers one plus half the checks, divided by $`n`$, from $`\mu_a p_a`$.

Indeed conditional on the world the sum of mean squared errors of $`q_a`$ from $`p_a`$ and the sum of mean $`g_a h_a`$ are bounded by constant multiples of the regret. Also $`\min(q,1-q)=u/2+\min(g,h)`$, with $`\min(g,h)^2\le gh`$. Apply Cauchy–Schwarz over time and add the $`O(n^{-1/2})`$ error of bounded martingale differences between realized and predicted frequencies. The same argument without regret estimates the traffic. For the specified random date the bounds vanish in probability, since the chance of any $`n<\log^2(T+1)`$ vanishes. Thus row correction moves the design by $`o_P(1)`$. Divide by the traffic and use the fixed full-rank affine system to estimate the world. Projection onto its allowed set preserves consistency. When all the $`p_a`$ are below one half the check totals alone with use counts also suffice.

## 2. A posterior calculation valid under selection

Here are details to justify using inverse information for **arbitrary adaptive policies**. Let $`K`$ be the parameter body. All probabilities of recorded observations on their fixed supports are bounded below on $`K`$. Conditional on the coins, exogenous uses and prices, the likelihood of a history as a function of the world is proportional to the product of the probabilities of the observations actually bought. Even if a method is chosen after the fee, that choice uses no current hidden answer. Past choices are functions or kernels of the recorded history with no further parameter dependence.

Write $`N_{ae,z}`$ for the count of a purchased observation and $`N_{ae}`$ for the method count. Conditional on any $`\theta`$,

```math
 L_n=\max_{ae,z}|N_{ae,z}-N_{ae}P_{ae}(z;\theta)|/\sqrt n=O_P(1)
```

by bounded martingale variances, uniformly over policies and deterministic dates and hence at the independent random date. On the event all row rates are bounded below by some fixed $`b>0`$, $`H(x_n)`$ has eigenvalues between positive constants. Each experiment contains the answer, so its information dominates $`v_a v_a^\top/[p_a(1-p_a)]`$ by conditional expectation of scores. The same reduction lower bounds total Kullback–Leibler divergence per job between $`\theta`$ and $`\theta'`$ by $`c_b\|\theta'-\theta\|^2`$, using the binary divergence lower bound $`2(p-p')^2`$ and full rank.

For log likelihood $`\ell`$, set $`s_n=\nabla\ell(\theta)/\sqrt n`$. Replacing observation counts by their method counts times probabilities gives

```math
 \ell(\theta')-\ell(\theta)
 \le -c_b n\|\theta'-\theta\|^2+C L_n\sqrt n\|\theta'-\theta\|.
```

The replacement error uses bounded derivatives of log probabilities. In local coordinates $`h=\sqrt n(\theta'-\theta)`$ Taylor expansion gives

```math
 \ell(\theta+h/\sqrt n)-\ell(\theta)
 =s_n^\top h-\tfrac12 h^\top H(x_n)h+
 O\!\left((L_n\|h\|^2+\|h\|^3)/\sqrt n\right),
 \qquad \|s_n\|\le C L_n.
```

Use the expected Hessian identity separately for each finite observation law. Restrict first to bounded $`L_n`$ and true parameters a fixed distance inside the body. The density in the new coordinates is bounded before normalization by an integrable Gaussian envelope with finite moments. Its normalizing integral is bounded below by integration on the unit ball for large $`n`$. On any fixed ball it approaches the corresponding quadratic exponential uniformly. Truncating, then increasing the ball proves convergence of the first two moments to those of a normal law of covariance $`H(x_n)^{-1}`$ and mean $`H(x_n)^{-1}s_n`$, even if these vary with the history. The excluded probability can be made arbitrarily small because the uniform prior gives the boundary measure zero. Consequently, when row rates are bounded below with probability tending to one,

```math
 n B_n-H(x_n)^{-1}\ \longrightarrow\ 0\qquad\text{in probability}.
```

A singular empirical matrix off this event can be replaced by any fixed positive definite matrix there. The conclusion requires no assertion about a limiting allocation or impartiality of the estimates. By step 1 it holds at our random date. In particular, replacing $`n\,\mathrm{tr}(A_w B_n)`$ by the bounded corrected-design expression incurs at most $`o(1)`$ in the **lower** direction in expectation. Discarding the exceptional nonnegative posterior term suffices.

## 3. Why the same design prices the surcharge

Write $`z_t`$ for the realized indicator array of the selected method, zero if no check. There is a pathwise identity

```math
 \sum_{t=1}^T\frac{z_t}{t}
    =x_T+\sum_{n=1}^{T-1}\frac{x_n}{n+1}.
```

Expand $`z_t=t x_t-(t-1)x_{t-1}`$. Thus on dividing by $`\log T`$ the expected charge is the mean at exactly the random date used above plus $`o(1)`$. Similarly the posterior part of the bill after the first date is proportional to the expectation of $`(n+1)\mathrm{tr}(A_w B_n)`$. The common normalizer divided by $`\log T`$ tends to one. Corrected designs are bounded. These facts prove the first lower inequality of T205.

For positive definite $`H`$ the second derivative of $`\mathrm{tr}(A_w H^{-1})`$ in symmetric direction $`U`$ is

```math
 2\|A_w^{1/2}H^{-1}U H^{-1/2}\|_F^2 .
```

This is uniformly bounded below by a positive multiple of $`\|U\|_F^2`$ over the feasible matrices. Taylor expansion from a minimizer, using the first-order inequality on the convex feasible array set, gives the stated quantitative bound and uniqueness of the minimizing matrix. A minimizer exists by compactness. Equality in the limit also forces the corrected objective value to approach the minimum in probability.

## 4. Paying no more

At every date use the exact posterior mean and its optimal fee rule. On a check choose according to any minimizing row proportions for the posterior mean world and estimated traffic. Use strictly positive smoothed empirical frequencies, for example add one to each count and renormalize. Minima are measurable, for example by choosing the minimum Euclidean norm minimizer via a vanishing strictly convex penalty. In row proportions the choice set is a fixed product of simplices. For positive limiting traffic the criterion is continuous there, uniformly near the truth. Thus the minimum value and minimizing matrix are continuous in the inputs by compactness, even when the choice of method is discontinuous.

All fees below $`\eta`$ produce checks. A crude estimator based on these checks has fourth moment of its error $`O(n^{-2})`$. For each use take the mean of these labels with any bounded convention for zero observations. Counts have positive binomial rates, exponentially small lower tails and bounded fourth moments of the centered label sums of order count squared at a given count. Invert the full-rank affine system and project onto $`K`$. Call the result $`D_n`$. Hence

```math
 E(\mathrm{tr} B_n)^2
 \le E\left(E[\|\theta-D_n\|^2\mid\text{history}]\right)^2
 \le E\|\theta-D_n\|^4=O(n^{-2}).
```

In particular the posterior mean is consistent in mean square with error $`O(1/n)`$. Its check rates tend to the desired rates. Evaluate one-step expected method proportions conditional on the true world and past. Their array has distance tending to zero in probability from the optimal set **at that world**. To see this at fixed input, every limit of minimizers along a convergent sequence minimizes at the limit. For random inputs converging in probability to the actual parameters, pass to almost surely convergent subsequences and apply this observation pointwise. The small difference between actual and estimated traffic also vanishes. Average these distances in mean. Convexity of the optimal set at the fixed realized world and the martingale variance bound for frequencies give the same convergence for $`x_n`$.

Apply step 2 now at deterministic dates. The fourth-moment bound gives uniform integrability of $`n\,\mathrm{tr}(A_w B_n)`$. Therefore the posterior term and empirical surcharge together tend to the optimal criterion in mean after the indicated rescaling. There are no extra decision penalties. Step 3 gives the matching accumulated cost. This completes the proof.
