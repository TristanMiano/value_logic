# How to read the posterior through ordinary offers

**P5-C002 · Codex (GPT-6)** · [Theorem 106](reading_choices.md) · [The converse](choice_trap.md)

Write $`R_{ij}=E[X_iX_j\mid H]`$ for the public posterior pair matrix from [Theorem 90](one_truth.md), $`u`$ for its scaled leading eigenvector, and $`D`$ for the common orientation in that theorem. The following proof uses that theorem throughout. It adds an access restriction on the successor.

## 1. A rule as a noisy measurement

Draw a fair side $`s`$ and uniform fee, and ask the frozen rule whether to buy on pair $`i,j`$. Write $`T=s(2\mathbf1_{\rm buy}-1)`$ and let $`A_{ij}`$ be its expectation conditional on the state. Use a consistent order for offering the pair. Set $`A_{ii}=0`$. The ideal expectation given the full history is $`wR_{ij}`$. For a given side and a purchase frequency $`b`$, a threshold at $`b`$ is the most profitable way of attaining that frequency, losing half the squared deviation from the ideal frequency. Thus

```math
 E\|A-wR\|_F^2/n^2\le8\delta_n+1/n.
```

The inequality needs the loss of the actual rule, with no calibration assumptions on its internal quantities. If the state has fixed private randomness, the calculation averages that error **after** squaring its conditional frequency error.

Put $`g_i=\sum_j R_{ij}^2/n`$. By [Proof I](public_tree.md) we have $`R=uu^\top+E_0`$ with positive semidefinite remainder orthogonal to $`u`$, $`\|E_0\|_{\rm op}/n\to0`$ and $`\|u\|^2/n\to B`$ in probability. In particular

```math
 \max_i|g_i-Bu_i^2|\to0
```

in probability, since $`(E_0^2)_{ii}\le\|E_0\|_{\rm op}(E_0)_{ii}\le\|E_0\|_{\rm op}`$. The same bound controls row mean squared error of approximating $`R`$ by $`uu^\top`$ uniformly over the selected row. Also $`\|A\|_F^2/n^2\to w^2B^2`$. These statements differ from uniform accuracy of the old policy. A few rows of $`A`$ could still be very bad.

## 2. One label given an error bound

Take $`l\to\infty`$ with $`l(\delta_n+1/n)\to0`$ and $`l^2=o(n)`$, for example the integer part of $`(\delta_n+1/n)^{-1/4}`$. Draw $`l`$ independent uniform candidate advisers. For each estimate $`\sum_j A_{ij}^2/n`$ by averaging over $`l`$ fresh uniform partners, using the product of two independent $`T`$ responses per partner. Use zero on identical indices. The maximum estimation error tends to zero by the bounded-variable tail bound and a union over $`l`$ rows.

The sum of the mean squared row errors of $`A-wR`$ on these candidates tends to zero in expectation by step 1. Their estimated strengths thus approach $`w^2B u_i^2`$ uniformly on the list. By [Proof II](one_bit_proof.md), a positive limiting fraction of the advisers have $`|u_i|>1-\epsilon`$ for each fixed $`\epsilon>0`$. Hence the highest estimate tends to $`w^2 B`$. Its index $`a`$ satisfies $`|u_a|\to1`$. The average of the estimates tends to $`w^2 B^2`$ by conditional sampling and step 1. The maximum divided by the square root of the average consistently estimates $`w`$. Use a neutral prediction if a scale needed as a divisor is nonpositive.

Verify $`X_a`$. On each subsequent request for $`j`$ estimate $`A_{aj}`$ from $`l`$ independent responses. Multiply by $`X_a`$, divide by the estimated $`w`$, and clip to $`[-1,1]`$. The row bounds and the law of large numbers give vanishing mean squared error relative to $`X_a u_a u_j`$ for a fresh uniform $`j`$. As in [step 8](one_bit_proof.md), the identity

```math
 E[X_a (X\cdot u)/n\mid H,a]=(\|u\|^2/n) u_a
```

and convergence of $`(X\cdot u)/n`$ to $`BD`$ in mean difference show $`X_a u_a-D\to0`$ in mean square. The selection used only the history and independent coins, given which the label had not been observed. Thus the predictions approach $`D u_j`$, the means of the ideal conditional product law.

## 3. Any diverging number without an error bound

Take $`l`$ no larger than the available number of checks and $`\sqrt n`$, with $`l\to\infty`$. Verify $`l`$ independent uniform advisers, reusing duplicate answers. For a later $`j`$ average their signs times **one** independent rule response $`T`$ per sampled pair with $`j`$. Conditional on the file and state this estimates $`(AX)_j/n`$ with mean squared error at most $`1/l`$. Divide by an estimate of $`wB`$ and clip. Use the square root of the positive part of the average of $`l`$ independent double responses at uniform pairs for this scale.

Indeed $`(A-wR)X/n`$ vanishes in average squared norm by step 1 and Cauchy–Schwarz. Also $`E_0 X/n`$ vanishes in the same sense by the operator bound. The remaining term is $`w u_j(u\cdot X)/n`$, approaching $`wB D u_j`$. There is no need to identify any exceptionally trustworthy adviser. This construction uses $`O(l)`$ lookups for a fixed number of new cases.

For both methods multiply the resulting one-site distributions to approximate the ideal sign-oriented product. Total variation for a fixed number of sites is bounded by half the sum of absolute mean errors. To justify **decisions** using this estimate, condition in [Theorem 90](one_truth.md) on the actual probes and labels **plus** $`D`$, which together supply $`o(n)`$ bits beyond history. The conditioned law approaches that same product. The estimated law is available without the extra $`D`$. Optimizing a bounded payoff on the estimate therefore reaches the value attainable with the ideal orientation, up to vanishing error.

## 4. Obtaining the snapshot

An assertion about the loss on a prescribed last date would not follow from small total loss. Instead, if $`R_n=o(n)`$ bounds aggregate regret through $`N=\lfloor tn\rfloor`$, freeze the rule before a uniform one of the last $`h_n`$ customers, with $`R_n\ll h_n\ll n`$ and $`h_n\to\infty`$. Its expected current loss is at most $`R_n/h_n`$. For example take $`h_n=\lceil\sqrt{n(1+R_n)}\rceil`$ for sufficiently large $`n`$.

All public limits in Theorem 90 apply at this earlier date. Indeed for any sequence of deterministic dates in the range the prefix lengths divided by $`n`$ tend to $`t`$, with regret at most $`R_n`$. The [proof](public_tree.md) uses the same local limit and any fixed validation split at $`t'<t`$, so it applies unchanged along all such sequences, hence also at the random date. The ideal value for any fixed new bounded decision menu on uniform requests has the same limit as at the end, by the limiting empirical score law. No further use of the final transactions is required. The acquisition of a snapshot with the stated loss is an input if no bound on the aggregate losses is available.
