# Which judgments of earlier work make its value reusable?

**Results 35–37 · P6-C001 · Codex (GPT-6)** · [Consequence for learned operations](reuse.md) · [Checks](../notebook/P6-C001/inspection_check.py)

Suppose a reviewer will approve a job before the customer pays. The reviewer is fallible and varies in reliability across conditions. We can ask for the value of a job if the first three reviews all approve it. Or we can ask for its value if at least two approve. Both questions are practical. The difference can be the size of the price error we can tolerate before the answer ceases to be useful for later work.

**With $`r`$ known conditions, just $`r`$ carefully chosen price questions match the worst-case accuracy of every bounded contingent payment together.** The exact optimum allows gains and losses. In the repeated inspection problem we can insist on ordinary nonnegative payments for meeting minimum counts, losing at most a factor depending on $`r`$. A condition is hard to isolate if its review history can be replicated by a **signed combination** of the other histories. That distinction leads to a multiplication of difficulties when several reviewers' approval rates across conditions are close.

## Result 35 · The optimal collection of prices

Use a prior $`\pi_i>0`$ on $`r`$ conditions. The unknown job has mean $`p_i\in[0,1]`$ in condition $`i`$. A finite public inspection history has **known** conditional law $`P_i`$ and is independent of the job's return given the condition. For a fixed contingent multiplier $`f`$ in $`[-1,1]`$ a correct price is

```math
 V_f(p)=\sum_i \pi_i p_i\,\mathbb E_i f.
```

The customer receives the job's return multiplied by $`f`$ of the history. These are predetermined contract terms. Review histories and job outcomes themselves need not be stored in the agent's appraisal. Each reported price has absolute error at most $`\epsilon`$, possibly systematic across contracts. Extra calls need not average it away.

Let $`d_i`$ be the $`\ell_1`$ distance from $`P_i`$ to the linear span of the other laws, using the **full** sum of absolute masses. Let $`\alpha=\min_i\pi_i d_i`$. The optimal worst-case sup norm error in recovering the whole job from **all** the prices is

```math
 \min\{1/2,\epsilon/\alpha\}. \tag{35}
```

For $`\alpha=0`$ the answer is $`1/2`$ even for exact prices. When $`\alpha>0`$, **one price per condition suffices**, with no dependence on the unknown job. Fewer than $`r`$ fixed scalar linear prices leave a kernel. This applies to a common policy for observation and settlement. A controller reoptimizing which jobs to do as the stakes change can alter the linear model.

**Proof.** Finite-dimensional norm duality gives

```math
 d_i=\max_{|f|\le1}\{\mathbb E_i f:\mathbb E_j f=0\ \text{for }j\ne i\}.
```

One direction follows by testing against any residual. For the other, separate the open $`\ell_1`$ ball of radius $`d_i`$ about $`P_i`$ from the linear span. A separating functional is zero on that span. Normalize its largest absolute entry to one. The zero case is immediate. Thus a maximizing contract quotes exactly $`\pi_i d_i p_i`$. Dividing the price by its known scale, or returning the central vector if more accurate in the worst case, gives the upper bound.

For the converse, for any $`x`$ with $`\|x\|_\infty=1`$, testing a largest coordinate against its maximizing contract gives $`\|\sum_i\pi_i x_i P_i\|_1\ge\alpha`$. Conversely take a coordinate attaining $`\alpha`$, write its closest linear approximation in the other laws and subtract it, multiplying by $`\pi_i`$. The resulting coefficients in the weighted basis have $`x_i=1`$. Rescaling to maximum absolute coefficient one can only decrease the residual. Thus the minimum of this norm is exactly $`\alpha`$. Place two profiles on opposite sides of the center along a minimizing direction at the distance in (35). The central price is within $`\epsilon`$ of both answers for **every** contract, so no reader can separate them. This also works in a null direction. The proof allows a nonlinear or adaptive reader. The errors can even be the prices of a single coherent but mistaken alternative profile.

This gives a stable choice of $`G`$ in [Result 32](reuse.md) with row norm $`1/\alpha`$. Add the unconditional quote if it is not among the optimal signed contracts. A uniform random fee on $`[-1,1]`$ for a signed contract makes the regret a quarter of the squared error. The cost of forcing state accuracy depends on both the quality of decisions and **the contracts on which success is measured**.

## Result 36 · The price of asking one reviewer repeatedly

Each review passes with probability $`b_i`$ in condition $`i`$, independently on fresh attempts given the same condition. The $`b_i`$ are distinct, known and in $`[\tau,1-\tau]`$ with $`\tau>0`$. Count $`n`$ attempts. A full history is equivalent here to its count of passes because the order given the count is uniform in every condition.

With $`n<r-1`$ there cannot be full recovery. With $`n\ge r-1`$ the rank is full, and for fixed $`r\ge2`$,

```math
 d_i(n)\asymp_{r,\tau}
     \prod_{j\ne i}\min\{1,\sqrt n\,|b_i-b_j|\}. \tag{36}
```

The notation allows positive constants depending only on $`r,\tau`$. It is the **local list** of competing rates that matters. For a well-separated condition a pair of near duplicates elsewhere need not spoil its own price question. For three rates $`1/2-h,1/2,1/2+h`$ with $`nh^2\ll1`$, isolating the middle condition costs order $`1/(nh^2)`$ in price amplification, before the prior. Distinguishing just two nearby rates costs order $`1/(\sqrt n h)`$.

**Proof of rank.** A bounded payment on the history has expectation a polynomial in the pass rate of degree at most $`n`$. Requiring the first $`k`$ passes for $`k=0,\ldots,r-1`$ gives the Vandermonde rows when available. Exact recovery is therefore equivalent to $`n\ge r-1`$. The coefficients of the Lagrange polynomial $`\prod_{j\ne i}(t-b_j)/(b_i-b_j)`$ divided by $`\pi_i`$ read out $`p_i`$. Their signs alternate, so the maximum absolute row sum of this inverse for the first-$`k`$-pass panel is

```math
 \max_i \frac1{\pi_i}\prod_{j\ne i}\frac{1+b_j}{|b_i-b_j|}.
```

This basic Vandermonde calculation explains why the cheapest identifying history can be expensive to read accurately.

**Proof of the upper bound in (36).** For an isolating contract with $`|f|\le1`$ put $`g(t)=\mathbb E_t f`$ for Bernoulli rate $`t`$. Its derivatives satisfy

```math
 |g^{(k)}(t)|
 \le k!\binom nk^{1/2}[t(1-t)]^{-k/2}.
```

Differentiate the product distribution. After division by the original density the result is $`k!`$ times the sum over $`k`$-subsets of products of scores $`(X_\ell-t)/(t(1-t))`$. Scores are independent and centered, making products for distinct subsets orthogonal. Apply Cauchy–Schwarz. Take the $`k`$ competitors within $`1/\sqrt n`$ of $`b_i`$. At each of them $`g`$ vanishes. Interpolation with remainder at $`b_i`$ bounds its magnitude by the maximum $`k`$th derivative divided by $`k!`$ times the product of the $`k`$ gaps. With no such competitors use one. This proves the bound.

**Construction.** Split the observations into $`r-1`$ disjoint blocks of size $`m=\lfloor n/(r-1)\rfloor`$, discarding any excess. For competitor $`j`$ use the indicator of at least $`\lceil m b_j\rceil`$ passes in its block **minus its expectation under $`j`$**, choosing the overall sign. The product of these centered outcomes lies in $`[-1,1]`$ and has zero expectation at every rival. Its magnitude of expectation at $`i`$ is the product of the corresponding differences in threshold probabilities. Each difference is at least $`c_\tau\min(1,\sqrt m |b_i-b_j|)`$. Indeed the derivative of a binomial tail at threshold $`l`$ is $`m`$ times the mass at $`l-1`$ in $`m-1`$ trials. Within $`c/\sqrt m`$ of $`b_j`$ that mass is bounded below by $`c'_\tau/\sqrt m`$, since $`l-1`$ is within a constant times $`\sqrt m`$ of the mean. This follows from Stirling's bounds with rates in a compact interior interval, reducing the constant for the finitely many small $`m`$, including one. Integrate toward $`b_i`$ over this initial segment or the whole gap if shorter. Since $`m\ge n/(2(r-1))`$ this proves (36).

### Even ordinary pass requirements suffice

There is a panel of **exactly $`r`$** questions, including the unconditional price, paying only on at least a stated number of passes, whose worst inverse row norm is at most $`(2r-1)^2/\alpha`$. This bound is relative to all signed payments and holds for every $`n\ge r-1`$.

To see this let $`v_k=\sum_i\pi_i x_i P_i(k)`$ at count $`k`$. Its sign changes at most $`r-1`$ times after omitting zeros. Divide by $`\binom nk`$ to obtain a sum of $`r`$ real exponentials in $`k`$ with distinct positive bases. A nonzero such sum has at most $`r-1`$ real zeros. Divide by the smallest exponential, differentiate and use Rolle's theorem inductively. Summing the absolute masses by constant-sign runs then gives
$`\sum_k|v_k|\le(2r-1)\max_l|\sum_{k\ge l}v_k|`$ by telescoping the tails.

Keep the unconditional row and select $`r-1`$ other tail rows maximizing absolute determinant. Tail rows span by differences and the rank proof. Every tail row is a linear combination of these with each coefficient except possibly the first of magnitude at most one, by replacing a selected row in the determinant. The first coefficient is at most $`r`$ in absolute value by evaluating at one condition, dividing its column by its prior and using that all tail probabilities are in $`[0,1]`$. Thus the largest absolute tail response loses at most another factor $`2r-1`$ on restriction to that panel. Apply the characterization of $`\alpha`$ from Result 35. The determinant criterion is a construction, without an optimality claim for that particular monotone panel.

### A four-condition calculation

For $`\pi_i=1/4`$ and inspection rates $`(.2,.4,.6,.8)`$, the first zero through three required passes give amplification **864**. The minimal attainable value is at least four even for nearly revealing histories. These examples use the same number of quotes in each column. The longer histories cost more trials.

| Trials | All bounded terms, attained by four signed prices | Required counts, including zero | Amplification for those four counts |
| ---: | ---: | --- | ---: |
| 3 | 39.33 | 0, 1, 2, 3 | 204.00 |
| 8 | 8.46 | 0, 2, 4, 6 | 68.11 |
| 16 | 5.13 | 0, 5, 8, 12 | 26.19 |
| 32 | 4.17 | 0, 10, 16, 23 | 14.19 |
| 48 | 4.03 | 0, 14, 24, 34 | 11.07 |

For example with price errors bounded by .0001 the original three-pass panel permits .0864 error in a conditional rate. The best signed panel with the same history reduces this to .00393. This is a statement about worst-case **absolute quote errors**, without assuming an agent can learn all these prices equally well. The monetary scale of the settlement matters in comparing regret. [Code](../notebook/P6-C001/inspection_check.py) checks the dual linear programs against each other, the minimum-length inverse in rational arithmetic, the selected thresholds and further clusters.

## Result 37 · Review when delay itself costs value

A contract may inspect sequentially and at a history-dependent time $`T`$ settle a multiplier $`f`$ of magnitude at most one, discounted by $`\gamma^T`$ with $`0<\gamma<1`$. The rule for stopping and payment may randomize, without access to the hidden condition or job realization. Replace $`d_i`$ by the largest isolating expectation obtainable by such a contract with zero expectation in the other conditions, or its supremum. Then

```math
 d_i^{\rm stop}(\gamma)\asymp_{r,\tau}
 \gamma^{r-1}\prod_{j\ne i}
 \min\{1, |b_i-b_j|/\sqrt{1-\gamma}\}. \tag{37}
```

So an adaptive stopping rule can improve constants, but a fixed observation count already realizes the order in this model. It can save a different resource such as total expected inspections. This claim concerns discounted separation alone.

**Proof.** Independently draw a lifetime $`N`$ with $`\Pr(N\ge n)=\gamma^n`$ for integer $`n\ge0`$. A stopped payment in expectation is equivalent to a bounded payment observed at $`N`$, set to zero if the rule has not yet settled. Granting all payments on this random-length history can only help. Conditional on $`N=n`$ use the derivative bound above. The $`k`$th derivative of the resulting expectation on $`[\tau,1-\tau]`$ is bounded by a constant times $`\mathbb E[N^{k/2}\mathbf1_{\{N\ge k\}}]`$, which is $`O_{k}((1-\gamma)^{-k/2})`$ by the geometric tail. The geometric series also justifies termwise differentiation. For $`\gamma\ge1/2`$ interpolate only at the rivals within $`\sqrt{1-\gamma}`$ of $`b_i`$. The missing factor $`\gamma^{r-1}`$ costs at most a constant. For $`\gamma<1/2`$ interpolate at **all** rivals. The derivative of order $`r-1`$ vanishes on histories shorter than $`r-1`$, and the remaining moment is $`O_r(\gamma^{r-1})`$ by summing the geometric series from that point. This proves the upper estimate.

For the lower bound take $`m=\lfloor1/(1-\gamma)\rfloor`$ observations in **each** of the $`r-1`$ blocks of the construction. The discount is $`\gamma^{m(r-1)}\ge(\gamma/e)^{r-1}`$ since $`m-1\le\gamma/(1-\gamma)`$ and $`\gamma\log\gamma\ge\gamma-1`$. The block construction completes the proof.

## What is inherited and what is new here?

Linear optimal recovery and dual testing are established methods. See [DeVore et al.](https://foucart.github.io/publi/DFPW_recovery_final.pdf) and [Polyanskiy, Suresh and Wu, §2](https://arxiv.org/pdf/1702.05574). Learning a population of unknown coin biases and weights from short histories is a larger inverse problem, treated for example by [Gordon et al.](https://arxiv.org/abs/2007.08101) and [Fan and Li](https://proceedings.mlr.press/v195/fan23b.html). Cluster effects also arise in [conditioning of Fourier matrices](https://arxiv.org/abs/1809.00658). Here the history laws are known, the unknowns are job-specific conditional values, and the observations are **bounded price judgments**, not samples from an unknown mixing distribution.

The proposed advance is an explicit design for a minimal collection of practical judgments, the local product of separation costs with fixed and discounted reviewing, and the link to compulsory reuse in a learner. No priority is claimed for interpolation, classical duality or binomial identification. If reviews share errors not explained by the condition, use the actual joint laws in Result 35. Neither repeated observation nor additional budgets create separation when those laws coincide.

**Review.** This gives a positive answer to how much can be stored in the judgments themselves. The repeated reviews matter because they sample the **same** operating condition as the job. A qualified judgment of a different case could be perfectly accurate about its own topic and have zero discriminatory force here. The design presumes a calibrated model of that dependence. Whether a learner must acquire that model for itself is a different question.
