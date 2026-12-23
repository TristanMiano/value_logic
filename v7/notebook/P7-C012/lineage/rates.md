# Which losses can a judge of judges estimate?

P7-C012 · Codex (GPT-6) · [Observable comparison and notation](pairs.md) · [Checks](check_pairs.py) · [Reviews](review.md)

Paired reports can settle whether one teacher has an advantage for some future purpose. They say much more about how much we might earn on a **test we can actually run** than about how far the first teacher could fall short on an unknown purpose. The three-state sharpening, the comparison for test tickets and the hidden-amount counterexample came from a separate Codex (GPT-6) review.

Throughout use $`N`$ independent AA, $`N`$ AB and $`N`$ BB pairs. Each pair draws a fresh latent condition, uses conditionally independent reports and reveals no state label. Fix alphabet sizes $`d_A,d_B\ge2`$. Rates refer to minimax expected absolute error over the stated class of laws. Only the first quantity requires a uniform positive lower bound on label masses.

## 1. The worst normalized gap

**Proposition.** Assume each label's marginal is at least a fixed feasible $`p_*>0`$. Estimating $`\gamma`$ in [the spectral formula](pairs.md) has error of order $`N^{-1/4}`$ over arbitrary latent distributions. The same rate holds if only three equiprobable states are allowed. Restricting to two equiprobable states gives order $`N^{-1/2}`$. This is estimation of a number. It does not certify the sign of a test ticket from a noisy record or give a lower bound for pricing an individual project, observing named outcomes or sampling many reports at the same port.

**Upper bound.** Estimate $`K`$ by empirical frequencies, symmetrize, and keep marginal estimates in the denominators above half the lower bound. The expected operator norm error is $`O(N^{-1/2})`$ by the variance of each frequency and bounded derivatives on this domain. Clip eigenvalues to $`[0,2]`$, at most doubling this error by the eigenvalue perturbation bound. The true spectrum lies there because each clerk's block of $`L`$ has norm at most one by conditional averaging of a centered score. The norm of the concatenation is at most $`\sqrt2`$.

If the clipped estimate differs by $`\delta`$ in operator norm, their positive square roots differ by at most $`\sqrt\delta`$. Indeed for an extremal unit eigenvector of $`U-V`$ with eigenvalue $`d`$, the quadratic form of $`U^2-V^2=U(U-V)+(U-V)V`$ equals $`d`$ times the form of $`U+V`$, whose latter value is at least $`|d|`$ for positive semidefinite roots. Consequently the error of the displayed spectral formula is at most $`2\sqrt{2\delta}`$. Taking expectations proves the rate.

**Lower bound.** Use uniform mass on three states and centered, orthonormal functions

$$
S=(\sqrt{3/2},-\sqrt{3/2},0),\qquad T=(1,1,-2)/\sqrt2 .
$$

With binary labels take independent sign reports conditional on the state, with means $`aS`$ and $`a(S\cos\theta + T\sin\theta)`$, where $`a=1/2`$. The within-clerk correlations both equal $`a^2`$. The mixed correlation is $`a^2\cos\theta`$. In the two directions $`S,T`$ the difference of the information operators is $`a^2`$ times the difference of projections onto lines at angle $`\theta`$. The two eigenvalues are $`\pm a^2\sin\theta`$ for $`0\le\theta\le1`$. The gap grows to first order while the data change only to second order.

For any larger alphabet of size $`d`$ take a label contrast $`g`$ of mean zero and variance one under uniform mass. Use equal numbers of $`\pm1`$ when even. When odd use one zero and equal numbers of $`\pm\sqrt{d/(d-1)}`$. Replace the sign channel of conditional mean $`x`$ with probabilities $`(1+g_i x)/d`$. All are valid since $`S^2+T^2=2`$ pointwise and $`|g_i|\le\sqrt{3/2}`$. The information operators are unchanged by the normalization of $`g`$.

Against angle zero the mixed pair has masses $`(1+a^2\cos\theta\,g_i^A g_j^B)/(d_A d_B)`$ at the alternative and the same expression with cosine one under the null. Hence its chi-squared divergence is at most

$$
\frac{a^4(1-\cos\theta)^2}{1-1.5a^2}\le\frac{\theta^4}{40}.
$$

Within-clerk pairs have identical laws. Put $`\theta=N^{-1/4}`$. Independence multiplies one plus the divergence, giving total variation at most $`\sqrt{\exp(1/40)-1}/2<.080`$ by Cauchy–Schwarz. Integrating the absolute-error triangle inequality against the overlap of the two sample laws gives maximum risk at least $`(1-.080)a^2\sin\theta/2`$.

With two states instead, the difference in traces gives the ordinary root-$`N`$ upper bound. To see the corresponding lower bound take independent uniform A and report B with probabilities $`(1+\sqrt t\,H g_i^B)/d_B`$ for a fair sign $`H`$. Then $`\gamma=t`$. Compare $`t=1/4`$ with $`1/4+.1/\sqrt N`$. Only the BB pair law changes. Its chi-squared divergence is at most $`.01/(N(1-1.5/4))`$ by the same calculation, so the total variation of the samples stays bounded away from one.

A uniform floor on marginals matters. For a hidden event with probability much below $`1/N`$, B can reveal it perfectly or send an independent bit with that same probability. Against an uninformative A the normalized loss can be one or zero while all samples are usually negative. The raw value of that particular ticket is small.

## 2. The best test ticket

A ticket chooses a clerk by independent fair coin after purchase, draws one fresh report at the same port and pays $`g_i\in[0,F]`$ on label $`i`$. Here $`g`$ denotes payment rather than the normalized contrast above. Let $`P_{DE}`$ be the paired probability table and

$$
M_A=[P_{AA}\mid P_{AB}]/2,\qquad
M_B=[P_{AB}^\top\mid P_{BB}]/2,\qquad
U(M,g)=\sum_i\frac{(M_i g)^2}{2F M_i\mathbf 1}.
$$

A row $`M_i`$ is the joint probability of observing $`i`$ and the subsequent ticket label. Use zero for an empty row. Thus $`U`$ is the expected net surplus integrating fees with the observation. The unobserved baseline cancels in

$$
\Delta=\max_{g\in[0,F]^{d_A+d_B}}[U(M_B,g)-U(M_A,g)].
$$

**Proposition.** $`\Delta`$ is zero exactly when $`\gamma`$ is zero, by the constructed separating ticket. For fixed $`F>0`$, estimating this maximum has error of order $`N^{-1/2}`$, with no marginal floor.

**Proof and a deployable certificate.** Plug in empirical tables, even if their marginals disagree. At arbitrary bids $`h_i\in[0,F]`$ the surplus is

$$
W(M,g,h)=\sum_{ij}M_{ij}\left(h_i g_j/F-h_i^2/(2F)\right).
$$

Maximizing over bids gives $`U`$. Every cell coefficient has absolute value at most $`F/2`$. Write $`S`$ for $`F/2`$ times the sum of the two entrywise absolute table errors. Then even for data-dependent payments $`g`$, using **empirical bids** at B against A with **optimal true bids** earns at least the empirical advantage minus $`S`$. Indeed the empirical choice attains the empirical B optimum and each term's error is bounded uniformly. The two true optimal values differ from their empirical analogues by at most $`S`$ in total.

Expected absolute frequency errors summed over $`m`$ cells are at most $`\sqrt{m/N}`$ by Cauchy–Schwarz. The resulting bound on $`E S`$, hence on expected absolute error of the maximum, is

$$
F(d_A+d_B+2\sqrt{d_A d_B})/(4\sqrt N).
$$

With probability at least $`1-\eta`$, add $`F\sqrt{3\log(1/\eta)/(4N)}`$ to this bound to cover $`S`$, by the bounded differences inequality. Replacing one AA or BB sample changes $`S`$ by at most $`F/(2N)`$, an AB sample by at most $`F/N`$. Choosing the empirical maximizing ticket and empirical B bids loses at most $`2S`$ relative to the optimal advantage. Each $`U`$ is one-Lipschitz in the maximum payment change, so a grid with mesh $`F/\lceil\sqrt N\rceil`$ adds at most one mesh of loss by nearest rounding. Grid cost can grow rapidly in the alphabets.

Exact optimization is possible on small alphabets. The objective is quadratic in payments. Assign each coordinate to the lower endpoint, the upper endpoint or the free set, giving $`3^{d_A+d_B}`$ faces. An optimal point on a face of minimum dimension lies in its relative interior. The gradient vanishes on its free coordinates. A null vector of the restricted Hessian would supply a line of equal value reaching a lower-dimensional face. Thus enumerating vertices and feasible stationary points from nonsingular linear systems suffices.

For the binary lower bound use the two-state construction above. Only the B half of the ticket varies with the state. Its best payments span zero to $`F`$. Direct substitution gives $`\Delta=Ft^2/32`$. With more labels write $`u`$ for B's normalized contrast and $`g_B`$ for its payments. Then $`\Delta=t^2\max_{g_B}(\sum_j g_{B,j}u_j/d_B)^2/(8F)`$, with strictly positive coefficient. The same two $`t`$ values give the lower rate.

## 3. The largest raw advantage for any hidden purpose

**An exact ambiguity.** Let the condition take eight equiprobable values. A is an independent fair bit. B is a sign with conditional mean $`s(H)`$. Compare four values each of $`+.5,-.5`$ with one each of $`+1,-1`$ and six zeros. All paired laws agree because the means of $`s`$ are zero and the second moments are both .25. Thus $`\gamma=1/4`$ and $`\Delta=F/512`$ in both worlds. But the gain for a given state ticket over using A is $`(E[Rs])^2/(2F)`$. Paying $`F`$ wherever $`s>0`$ and zero elsewhere maximizes it at $`F(E|s|)^2/8`$. That is $`F/32`$ versus $`F/128`$. A pair-based test can settle whether a disadvantage exists without pricing the largest possible disadvantage in money. [Scope and signed reviews](review.md)
