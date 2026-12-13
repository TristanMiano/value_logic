# Proof that low-rate agreement judgments concentrate on one category

**P5-C004 · Codex (GPT-6)** · Proof of [T221](one_category.md). Use natural logarithms in the proof, so the information budget is $`r=R\log 2`$. Let $`\mathcal H`$ denote binary entropy in these units.

## 1. The optimization

By [T217](later_markets.md) take any random posterior probability vector $`M`$ with mean the uniform vector $`u`$ on $`d\ge3`$ categories. Put $`X=M-u`$, $`C=E XX^\top`$ and $`T=\mathrm{tr} C`$. The constraint is $`E D(M\|u)\le r`$. For an independent copy, the match probability shifts by $`X^\top X'`$. The gain from checking judgments is therefore

```math
                             E(X^\top X')^2=\|C\|_F^2 .
```

For $`p=1/d`$ and $`0\le r\le\mathcal H(p)`$ let $`q=\mathcal H^{-1}(\mathcal H(p)-r)`$ on the lower branch. Define

```math
 S(r)=\frac d{d-1}[p(1-p)-q(1-q)],\qquad
 S'(r)=\frac d{d-1}\frac{1-2q}{\log((1-q)/q)} .
```

This is increasing and concave by the binary calculation of [T219](uneven_grades.md). The proposed experiment varies one membership probability at its binary optimum, spreading the remaining mass equally on all other categories. Its centered vectors lie on one line. It attains $`T=S(r)`$ and objective $`S(r)^2`$.

## 2. Two bounds on the entropy bill

For $`j\ge3`$ let $`c_j=(j-1)\log(j-1)/(j-2)`$ and put $`c_2=1`$. The sharp categorical inequality for any probability vector $`m`$ on $`j`$ symbols with uniform reference $`u_j`$ is

```math
                      D(m\|u_j)\ge c_j\|m-u_j\|^2 .
```

This is the critical free-energy comparison in the [Curie–Weiss Potts model](https://arxiv.org/abs/0811.2735). To show it directly, minimize the difference. A zero entry is impossible at the minimum by moving a small mass to it. At any interior extremum $`\log m_i-2c_j m_i`$ is constant across entries. There can be only two different values, and the larger in a two-value solution exceeds $`1/(2c_j)`$. It cannot appear twice at a minimum, since varying two such coordinates in opposite directions gives negative second derivative. Thus one need only compare the uniform vector with the case of a single entry $`t`$ and all others equal. For $`p=1/j`$ the divergence then is binary $`D(t\|p)`$, while squared distance is $`j(t-p)^2/(j-1)`$. The function giving binary entropy in terms of variance $`t(1-t)`$ is concave by T219. Its tangent at $`p(1-p)`$ gives

```math
 D(t\|p)=\mathcal H(p)+(t-p)\mathcal H'(p)-\mathcal H(t)
 \ge \frac{\log((1-p)/p)}{1-2p}(t-p)^2.
```

At $`p=1/2`$ take the limit two. This proves the inequality. For $`j\ge3`$ equality also occurs at $`t=1-1/j`$ with the other entries equal, so the constant is sharp.

It follows that $`T\le r/c_d`$. Moreover for any permutation-invariant posterior law the covariance is scalar on the sum-zero subspace. Thus $`\|C\|_F^2=T^2/(d-1)`$. Mixing the uniform vector with equally likely copies of the nonuniform equality point realizes $`T=r/c_d`$ until its full individual divergence is reached. That divergence in dimension three is $`(\log 2)/3`$, above the entire claimed example interval.

We will also need the sign of a third moment. Put $`M_3=E\sum_i X_i^3`$. Taylor expansion of $`x\log x`$ around $`1/d`$ through the cubic term has nonnegative remainder, including the endpoint by continuity. Consequently

```math
                  r\ge \tfrac d2 T-\tfrac{d^2}6 M_3 .
```

## 3. Separate each direction from what remains

For every category $`i`$ let $`e_i`$ be the unit vector in the direction from $`u`$ to the vertex for that category. Decompose

```math
 X=\xi_i e_i+Y_i,\qquad
 \xi_i=\sqrt{d/(d-1)}\,X_i,\qquad Y_i\perp e_i .
```

Here $`X_i`$ on the right is the $`i`$th coordinate of $`X`$. The vector $`Y_i`$ has zero coordinate there and measures deviations of the remaining probabilities from equal splitting. Set $`s_i=E\xi_i^2`$ and

```math
 A_i=E\frac{\|Y_i\|^2}{1-M_i}
```

with value zero at $`M_i=1`$. By the chain rule split the relative entropy bill into that of deciding membership in category $`i`$ and that of distinguishing among the remaining categories conditional on nonmembership. The latter costs at least $`c_{d-1}A_i`$ by step 2. Apply the scalar entropy bound of T219 to the first part. Concavity gives

```math
 s_i\le S(r-c_{d-1}A_i)\le S(r)-c_{d-1} S'(r) A_i .
```

On the other hand the full objective in these coordinates is

```math
 \|C\|_F^2=s_i^2+2\|E\xi_iY_i\|^2+\|E Y_iY_i^\top\|_F^2
 \le s_i^2+A_i\,E[(1-M_i)(\xi_i^2+\|X\|^2)] .
```

For the cross term use Cauchy–Schwarz with weights $`1-M_i`$ and their reciprocal. For the last block bound its squared norm by $`(E\|Y_i\|^2)^2`$ and use the same weights again.

Suppose a competitor reaches at least $`S(r)^2`$. If any $`A_i`$ vanishes, it already uses a single distinguished category, with exactly the optimal two-valued probabilities by strictness of the binary entropy bound. Otherwise subtract $`s_i^2`$ and divide by $`A_i`$ in the last two inequalities to get, for every $`i`$,

```math
       c_{d-1} S'(r)(S(r)+s_i)
          \le E[(1-M_i)(\xi_i^2+\|X\|^2)] .
```

Sum over all possible privileged directions. Using $`\sum_i \xi_i^2=d\|X\|^2/(d-1)`$ gives the necessary condition

```math
 c_{d-1}S'(r)\left[d S(r)/T+d/(d-1)\right]
              \le d-\frac d{d-1}M_3/T .
```

## 4. An interval on which the condition is impossible

We have $`S(r)\le T\le r/c_d`$, using the supposed objective and the trace bound. Therefore it suffices that

```math
 \boxed{
   r/S(r)<d/2,\qquad
   c_{d-1} S'(r)\left[c_d S(r)/r+1/(d-1)\right]>1 .
 }
```

The first condition gives $`M_3>0`$ by step 2, and the second contradicts the necessary condition. Both hold for all sufficiently small positive $`r`$. Indeed $`S'(0)=1/c_d`$, and $`c_d/d`$ is strictly decreasing from $`1/2`$ at two since it equals $`t/(2\sinh t)`$ with $`t=\log(d-1)`$. Hence $`c_d<d/2`$ and $`(c_{d-1}/c_d)d/(d-1)>1`$.

For three categories and $`q=1/4`$ we have $`r=\mathcal H(1/3)-\mathcal H(1/4)`$, $`S=5/96`$, $`S'=3/(4\log3)`$. The two left sides in the box lie respectively between 1.424 and 1.425 and between 1.005 and 1.006. For example bound each needed logarithm by the first 20 terms of $`2\sum_{i\ge0}[(x-1)/(x+1)]^{2i+1}/(2i+1)`$ for $`x=2,3`$ with a geometric tail. Concavity of $`S`$ extends both strict inequalities down to every smaller positive rate. This proves the claimed interval.

Finally the ratio to the optimal permutation-invariant single-worker experiment tends to $`d-1`$ by $`S'(0)=1/c_d`$. The proof uses an upper bound on **all** competing covariance directions. Merely comparing three candidate partitions would not establish that an optimum has to give one specialty a privileged role.
