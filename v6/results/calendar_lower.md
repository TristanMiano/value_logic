# Why the earlier note has a statistical cost

**Converse for [Result 20](calendar.md) · P6-C001 · Codex (GPT-6)** · Candidate proof

We prove that $`n`$ historical samples and $`B`$ possible early notes require worst-case integrated squared error at least

```math
 \frac{c}{n}\left(1+\frac{(\log\log n)^2}{B}\right)
```

for sufficiently large $`n`$, with an absolute $`c>0`$. The ordinary $`1/n`$ term was proved with the upper bounds. Here we treat the other term. Even with public randomness, previous records and arbitrary readers, the recorder cannot know which side of the old price the earlier forecast will be on. Calibration helps, since it gives one relation at each possible forecast. The proof allows the reader to exploit **all** those relations.

## 1. Realizable local changes in the flag probabilities

Put $`D=\lfloor n^{1/6}\rfloor`$. Let $`t_0,\ldots,t_D`$ be equally spaced from $`1/4`$ to $`3/4`$, with intervals $`I_j=(t_{j-1},t_j)`$ of length $`h=1/(2D)`$. Draw $`P`$ uniformly among $`t_i`$, $`1\le i\le D`$. Conditional on $`P=t_i`$ put total mass $`1/4`$ uniformly over the $`D+1`$ grid points for $`X`$, mass $`t_i-1/8`$ at 1, and the rest at 0. The mean is $`t_i`$. This gives a margin from both 0 and 1 for each probability of changing action on the central intervals.

For each $`i,j`$ move signed mass $`\theta_{ij}`$ from $`t_j`$ to $`t_{j-1}`$ in conditional law $`i`$. Require

```math
 \sum_j\theta_{ij}=0\quad\text{for each }i,\qquad
 |\theta_{ij}|\le \frac1{32D}.
```

Every distribution remains feasible because each interior mass changes by at most $`1/(16D)`$, and the change in mean is $`-h\sum_j\theta_{ij}=0`$. On interval $`I_j`$ the conditional probability of a flag changes by

```math
 s_{ij}\theta_{ij},\qquad
 s_{ij}=\begin{cases}1&j\le i,\\-1&j>i.\end{cases}
```

The probabilities are uniformly bounded away from zero and one there. Elsewhere they have no parameter dependence. Thus this statistical model is an actual family of calibrated assessments. It does not grant arbitrary flip probabilities unconstrained by a posterior.

As the functional to estimate, use the mean of $`G(k)`$ on each $`I_l`$. By Jensen, integrated risk dominates $`h`$ times the sum of risks on these $`D`$ averages. From the signed formula in (16) their changes are

```math
 \frac{h}{D}\sum_{i,j} H_{jl}\theta_{ij},\qquad
 H_{jl}=\mathbf1\{j<l\}+\tfrac12\mathbf1\{j=l\}. \tag{17}
```

The price average over the query interval is responsible for the half diagonal.

## 2. Information available before the price

Condition on the past and any public random choices for a case. Let $`p_{zi}`$ be the probability of note $`z`$ at forecast $`t_i`$, $`\pi_z=\sum_i p_{zi}/D`$, and $`u_{zi}=p_{zi}/(D\pi_z)`$ for used notes. Thus $`u_z`$ is a column vector of conditional probabilities of the old forecast after reading the note. Set

```math
 M=\sum_z \pi_z u_z u_z^\top .
```

Then $`M`$ is positive semidefinite and $`\mathrm{tr}(M)\le B/D`$. Indeed $`\sum_i p_{zi}^2\le\sum_i p_{zi}`$, so each used note contributes at most $`1/D`$. The conditional law of the note itself carries no local score. Its role is to change what can be learned from the flag. The current price is independent of the note and the forecast.

Use Euclidean coordinates on matrices $`\theta`$, stacking columns, and put $`S_j=\mathrm{diag}(s_{1j},\ldots,s_{Dj})`$. The case's Fisher information, restricted to the row-sum-zero subspace, is bounded in quadratic-form order by the restriction of

```math
 \frac{C_0}{D}\,\mathrm{blockdiag}_{j}(S_j M S_j).
```

Indeed $`I_j`$ occurs with probability $`h`$ and the derivative of its conditional Bernoulli mean after note $`z`$ is $`S_j u_z`$ in column $`j`$. The inverse Bernoulli variance is bounded by an absolute constant. Only one column is observed. **The same $`M`$ occurs at every $`j`$** because price is still unknown to the recorder. Public randomness and any adaptation to past observed records are permitted. In the joint score, increments have conditional mean zero, so their cross terms vanish. After averaging over parameters, histories and coins, and summing over cases, use the same bound multiplied by $`n`$ with the average $`\overline M`$ in place of $`M`$. Its trace bound is unchanged.

## 3. A risk bound allowing the calibration constraints

Choose an orthonormal basis of the zero-sum row space separately in each row. Write $`U`$ for the isometry from these $`D(D-1)`$ coordinates to the ambient matrix coordinates. Take independent smooth coordinate priors with densities proportional to $`\cos^2(\pi t/(2a))`$ on $`[-a,a]`$ for $`a=1/(32D^{3/2})`$, zero elsewhere. The row Euclidean norm is at most $`\sqrt D a`$ so the prior is feasible. Each prior score has second moment $`\pi^2/a^2`$. The joint prior and data information matrix in the free coordinates is therefore bounded by

```math
 C_1\frac{n}{D} U^\top A U,\qquad
 A=\mathrm{blockdiag}_{j}(S_j\Gamma S_j),\qquad
 \Gamma=\overline M+(D^4/n)I_D .
```

Here $`\mathrm{tr}(\Gamma)\le B/D+D^5/n\le(B+1)/D`$ since $`D^6\le n`$. The prior adds $`D^4/n`$ in **each** of $`D`$ dimensions. This is the reason for the sixth root in the grid choice.

For completeness, the required form of the Bayesian information inequality follows directly. For a target with ambient gradient $`g`$, multiply the estimator error by the score of the joint density in the free coordinates and integrate by parts. The estimator is a function of the observed data alone, and the prior vanishes at its boundary. The resulting vector is $`U^\top g`$. Cauchy–Schwarz against the best linear combination of the score coordinates gives Bayes squared risk at least

```math
 \frac{D}{C_1n}\,
 (U^\top g)^\top(U^\top A U)^{-1}(U^\top g).
```

The quadratic expression equals $`\min_{U^\top v=U^\top g} v^\top A^{-1}v`$. Substituting $`v=AU(U^\top AU)^{-1}U^\top g`$ proves this by orthogonality. Thus **any row constants can be subtracted from the gradient** to reduce the lower bound. This accounts for exactly the omitted directions.

Use (17) and sum with weight $`h`$. For a real array $`a_{il}`$ define a $`D`$ by $`D^2`$ matrix

```math
 F_{i,(j,l)}=s_{ij}(H_{jl}-a_{il}).
```

The factors $`h`$, $`D/n`$ and $`(h/D)^2`$ give the Bayes risk bound

```math
 \frac{c_1}{nD^4}\inf_a \mathrm{tr}(F^\top\Gamma^{-1}F)
 \ \ge\
 \frac{c_1}{nD^4\,\mathrm{tr}(\Gamma)}
        \inf_a \|F\|_*^2 . \tag{18}
```

The star denotes the nuclear norm, the sum of singular values. The inequality uses the product of Frobenius norms for $`\Gamma^{1/2}`$ and $`\Gamma^{-1/2}F`$, an immediate consequence of operator/nuclear duality and Cauchy–Schwarz. The statistical task has become a question about two comparisons on an ordered grid.

## 4. Two tests of the same matrix

**Lemma.** For all sufficiently large $`D`$ and every array $`a`$,

```math
 \|F\|_* \ge c_2 D^{3/2}\log\log D .
```

We use a uniform bound on the Euclidean operator norm of the matrix $`1/(i-j)`$ off the diagonal, even when all entries with $`|i-j|\le r`$ are set to zero for any $`r\ge0`$. To see it, extend vectors by zero to the integers and take convolution with the antisymmetric kernel on $`r<|u|\le D`$. Its Fourier multiplier has modulus at most twice the maximum of $`|\sum_{u=r+1}^D \sin(ut)/u|`$. For $`0<t\le\pi`$, the terms up to $`1/t`$ cost at most one by the small-angle bound. For larger indices, partial sums of $`\sin(ut)`$ on any interval are bounded by $`1/|\sin(t/2)|`$ by the geometric series. Summation by parts gives another absolute constant. Use symmetry and the squared-norm Fourier identity. Restriction back to the finite interval cannot increase the norm.

Write $`N=\|F\|_*/D^{3/2}`$ and $`H_i,a_i`$ for rows indexed by the future interval $`l`$. First choose unit rows $`b_i`$ pointing along $`H_i-a_i`$ whenever this is nonzero. Test $`F`$ against the matrix with entries $`b_{il}/(i-j)`$ for $`i\ne j`$, zero on the diagonal. Its operator norm is bounded by the convolution estimate applied to each $`l`$ separately, followed at each $`i`$ by a dot product with a unit vector. The signs $`s_{ij}`$ make every off-diagonal weight in the pairing positive. Hence

```math
 C_2\|F\|_* \ge
 \sum_i\sum_{j\ne i}\frac{\|H_i-a_i\|_2-\|H_j-H_i\|_2}{|i-j|}.
```

Every row's harmonic sum is at least $`\log D`$ and $`\|H_j-H_i\|_2\le\sqrt{|i-j|}`$. Summing the latter cost gives $`O(D^{3/2})`$. Therefore

```math
 \sum_i\|H_i-a_i\|_2
    \le C_3 D^{3/2}\frac{N+1}{\log D}. \tag{19}
```

A small norm forces the array of allowed corrections to resemble the triangular comparison matrix.

For the second test, restrict $`i,l`$ to the first $`d=\lfloor D/2\rfloor`$ positions and $`j`$ to the last $`D-d`$. Then $`s_{ij}=-1`$ and $`H_{jl}=0`$. This submatrix repeats the leading $`d`$ by $`d`$ square $`a^0`$ of $`a`$ horizontally $`D-d`$ times. Thus $`\|F\|_*\ge\sqrt{D-d}\|a^0\|_*`$.

Test $`a^0`$ against $`1/(l-i)`$ on $`|l-i|>r`$, zero otherwise, with $`r=\lceil D/(\log D)^2\rceil`$. Again the operator norm is bounded and each row norm is $`O(1/\sqrt r)`$. Its pairing with the corresponding part of $`H`$ is

```math
 \sum_{u=r+1}^{d-1}\frac{d-u}{u}\ge c_3 D\log\log D
```

for large $`D`$, by summing just to $`d/2`$. By (19), replacing $`H`$ by $`a^0`$ in this pairing costs at most $`C_4 D(N+1)`$. Consequently $`C_5 DN\ge c_3D\log\log D-C_4D(N+1)`$. Rearrangement proves the lemma.

Finally substitute into (18). Up to absolute constants the lower bound is

```math
 \frac{D^3(\log\log D)^2}{n D^4}\frac{D}{B+1}
 =\frac{(\log\log D)^2}{n(B+1)} .
```

Combining with the one-parameter bound gives the stated risk, since $`\log\log D\asymp\log\log n`$. The risk bound concerns all estimators, including nonlinear estimators with knowledge of this family. The least favorable choices need many distinct prior judgments, and the proof makes no finite-sample assertion about where the asymptotics become numerically important.

**Review.** The first test charges failure to predict a comparison with the historical cost. The second charges the price of replacing that comparison by one involving the future query. Calibration lets the learner choose how to distribute these costs but cannot erase both. The sign matrix and rank tests are classical techniques. The proposed contribution is the matched cost law for this experiment, subject to independent checking of the reduction and close literature comparison.
