# Proof of the pooled price and surplus laws

**P5-C004 · Codex (GPT-6)** · [Theorem 236 and examples](rare_files.md)

We need two different estimates. When a message contains extensive evidence about a particular cohort, a few extra readings separate the grades for the analysis. When the message barely changes the posterior at all, even one extra reading could be too expensive.

## 1. Small changes to a cohort

Let $`P`$ be any law on $`d`$ signs, with divergence $`D`$ in bits from uniform. Write $`W(P)`$ for the average over ordered distinct tuples of the squared prediction of the centered test. We first show that if $`0<D=o(d)`$,

```math
 \frac{d W(P)}D\ \le\
 2\ln 2\,\max\left\{\sum f_j^2,(\sum f_j)^2\right\}+o(1).
```

In particular every pure interaction of order at least two has vanishing ratio here.

**Pair bound.** Put $`B^2=\sum_{i<j}(E_P X_i X_j)^2`$. Then $`B=O(\sqrt D+D)`$. For completeness take coefficients $`a_{ij}`$ proportional to these moments with squared sum one when $`B>0`$. Put $`Q=\sum_{i<j}a_{ij}X_iX_j`$, so $`E_P Q=B`$. Under uniform signs and $`0\le z\le1/4`$,

```math
                       \ln E e^{zQ}\le4z^2 .
```

Indeed randomly color each index red or blue independently with equal probability and double the sum on crossing pairs. Its average over colors is $`Q`$. Use Jensen, then condition on a cut with crossing matrix $`A`$ of squared Frobenius norm at most one. In the exponential of the bilinear form, replace the signs on one side and then the other by independent standard Gaussians for an upper bound, since $`\cosh x\le e^{x^2/2}`$. Conditional Gaussian integration and diagonalization give $`\prod_i(1-4z^2 s_i^2)^{-1/2}`$ for singular values $`s_i`$ of $`A`$. Taking logs gives the bound. By the entropy inequality $`zB\le D\ln2+4z^2`$. Take $`z=\min(1/4,\sqrt D)`$, as in standard [quadratic form concentration](https://arxiv.org/abs/1306.2872).

**All higher products.** Fix the first $`l-2`$ positions of an $`l`$-fold product for $`l\ge2`$. Multiply every remaining red sign by the product of the fixed signs. This invertible map preserves divergence from uniform. For pairs crossing the cut, the pair moment of the transformed law is the required higher moment. Average the pair bound over cuts, then over the fixed positions. Thus the mean square for any such monomial is $`O_t((D+D^2)/d^2)=o(D/d)`$. The same holds for the sum of the finitely many higher terms.

For the linear part, let $`\mu_i=E_P X_i`$. Then $`\sum \mu_i^2\le 2\ln 2\,D`$ by entropy subadditivity and $`R(m)\ge m^2/(2\ln2)`$. Averaging the square of $`\sum_j f_j\mu_{I_j}`$ over tuples uses diagonal entries $`d^{-1}\sum_i\mu_i^2`$ and off-diagonal entries $`(d\bar\mu^2-d^{-1}\sum_i\mu_i^2)/(d-1)`$. This gives the displayed bound, including the higher terms by Cauchy–Schwarz. For $`D=0`$ the prediction is zero.

The coefficient $`2\ln 2\sum f_j^2`$ is bounded by $`K(0)`$ using equiprobable means $`\pm m`$ as $`m\downarrow0`$. The coherent coefficient $`2\ln 2\,(\sum f_j)^2`$ is bounded by $`K(\eta)`$ for each $`\eta>0`$ using the constant $`m`$. These are also upper bounds on the corresponding limits in the price formula as $`a(M)\downarrow0`$, with the maximum of the two allowed if the mean is free. Indeed the linear calculation uses independent draws now, and each higher term has squared norm $`O((E m^2)^2)`$.

## 2. Extensive evidence and exceptional types

For $`D\ge \xi d`$ with fixed $`\xi>0`$, apply the entropy chain rule of [T191](future_tests.md) to $`P`$ itself. Enlarge the message by reading a uniform number between zero and $`\lfloor\sqrt d\rfloor`$ of random signs with replacement. For each enlarged posterior let $`M`$ be the empirical law of its single-coordinate means. Then

```math
           W(P)\le E J(M)+o(1),\qquad d E a(M)\le D+O(\sqrt d).
```

Both errors are uniform in $`P`$. More information improves the squared prediction in expectation, the fresh tuple is approximately independent given this enlarged information on average, and allowing repetitions costs $`O_t(1/d)`$. The second bound is entropy subadditivity after the readings. For a product test, $`J(M)\le\rho_t a(M)`$ with no condition on $`M`$, proving the homogeneous inequality of T236 by steps 1 and 2, taking subsequences in $`D/d`$.

For general tests, take $`0<s<s'<1`$. Except on enlarged posteriors with $`b(M)>s'`$, the bound $`J(M)\le K(s')a(M)`$ holds. An exceptional posterior must assign at least a fixed positive probability to $`R(\bar X)>s`$, with $`\bar X`$ the empirical average of the underlying signs. Indeed its posterior mean has absolute value exceeding $`R^{-1}(s')`$, while on the ordinary event the absolute value is at most $`R^{-1}(s)<R^{-1}(s')`$. By boundedness of $`f`$ the price of the exception is at most a constant times $`P(R(\bar X)>s)`$.

Combining the two sizes of divergence, for any $`\zeta>0`$ and all sufficiently large $`d`$ we have simultaneously for all $`P`$

```math
 W(P)\le (K(s')+\zeta)D/d + C_{s,s',f}\,P(R(\bar X)>s).
```

To justify uniformity, first pick $`\xi`$ small using step 1, then absorb the uniform errors in step 2. With $`s'=1`$ the exceptional term can simply be dropped.

**Averaging over a pooled record.** Conditional on the public seed, the sum of posterior divergences in expectation across the independent cohorts is bounded by the mutual information of the whole file with the source, hence by its expected length. The average exceptional probability per cohort is at most $`(d+1)2^{-ds}`$ under uniform signs, by counting empirical types. Thus

```math
 \sum_i G_i\le (K(s')+\zeta)L/d+C_{s,s',f}\,n(d+1)2^{-ds}.
```

In the price ratio apply this separately for each seed. A nontrivial prefix tree has expected length at least one, and a trivial tree makes no gain. Thus for $`\gamma<s`$ the exception is negligible even relative to the bill. As $`s'\downarrow\gamma`$ the coefficients approach $`K(\gamma)`$ for positive $`\gamma`$ and $`K_+`$ at zero, by compactness and the small-rate calculation of step 1. For the opposite one-sided limit at positive $`\gamma`$, mix any admissible law of positive rate with an arbitrarily small mass at zero to reduce a positive mean cost strictly. This proves the price upper bounds. At price $`c>K(s')+\zeta`$ the same inequality bounds net benefit per cohort by the exceptional term divided by $`n`$, even for arbitrarily large pools. This proves the required upper bound on profit for every exponent below the crossing.

## 3. Making the sale

Take a law $`M`$ of positive rate with $`b(M)<\gamma`$. Approximate it by a finite law. Prescribe a table of frequencies of pairs of symbols $`(m,X)`$ with first marginal $`M`$ and conditional mean sign $`m`$. Round to a joint empirical type with denominator $`d`$. The sign type alone has probability $`2^{-d b(M)+o(d)}`$ in one cohort by binomial counting.

Choose the first cohort of that type among $`2^{d b(M)+o(d)}`$ candidates, taking a subexponential overhead sufficient to succeed with probability tending to one. Send its index or signal failure. Inside the chosen cohort, send the index of a list of $`m`$'s making the prescribed joint table with the signs. This requires at most $`d(a(M)-b(M))+o(d)`$ bits. Indeed for a fixed string of the sign type a uniform permutation of the $`m`$ list has the desired table with probability

```math
 \frac{\prod_x {N_x\choose (N_{x,m})_m}}
      {{d\choose (N_m)_m}}
       =2^{-d I(X;m)+o(d)},\qquad I(X;m)=a(M)-b(M)
```

up to vanishing error in the information from rounding. Use independent public permutations and another subexponential overhead to make failure negligible. Both indices and failure can be written in a fixed-length binary message. For the selected cohort predict by $`F`$ on the reported means. Averaged over the tuple, the improvement over prediction zero is twice the cross moment with the true test minus the predicted second moment. Both moments tend to $`J(M)`$ by sampling the joint table with replacement. Use prediction zero elsewhere. This attains the ratio. With $`b(M)=0`$ and a single available cohort instead, accept any typical sign type, send the type with $`O(\log d)`$ bits and adjust the table by vanishing proportions to match it. Equivalently use [T217](later_markets.md).

For a strict crossing, choose $`M`$ with $`J(M)>c a(M)`$ and mean cost just above the crossing but below $`\gamma`$. Partition the pool into disjoint blocks of the indicated candidate count, using one message per full block. This earns a positive amount **per block**, giving the required matching exponential rate per cohort.

**The extra direction at zero growth exponent.** When $`n\to\infty`$ one can also exploit unusually high class averages on the central limit scale. For fixed $`z>0`$ examine the first $`\lceil e^{z^2/2+z}\rceil`$ cohorts for one with $`\sqrt d\,\bar X\in[z,z+1]`$. Report the first such index or failure. As $`d\to\infty`$ then $`z\to\infty`$, the probability of success tends to one by the normal limit and its tail on this interval. Conditional on an eligible type every position has mean $`\bar X`$. The predicted linear test is $`(\sum f_j)\bar X`$ while higher monomials contribute $`O_z(1/d)`$ by sampling without replacement. Thus $`d`$ times the saving on success is at least $`(\sum f_j)^2 z^2-o_d(1)`$ for fixed $`z`$. The message costs $`z^2/(2\ln 2)+O(z+1)`$ bits. Taking the limits in order gives the coherent coefficient. This completes the proof.
