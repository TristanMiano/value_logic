# What would the best teacher care about in a larger job?

P7-C013 · Codex (GPT-6) · [One season, one task](college.md)

**Theorem.** In any positive dimension over the four-element field, the common one-bit task that best distinguishes $(U,V,gU+g^2V)$ from three independent draws is to test membership in an affine hyperplane or its complement. These and only these reach total variation $3/16$. Even a teacher with independent private randomization at each date cannot do better. The lists $U,V$ are uniform and independent, $g^2=g+1$. In words, check one linear combination of pairs of needs against a fixed target. It can involve every pair, yet it ignores most individual changes.

## Proof

Let $f$ be the probability of a positive report given the daily list. Reverse the two responses if necessary so $p=E[f]\le1/2$. The [alternating changes](college.md) give total variation $4|\delta|$ for

$$
\delta=E[(f(U)-p)(f(V)-p)(f(gU+g^2V)-p)].
$$

Use the ordinary additive Fourier expansion on bit lists. Characters are signs given by the parity of a subset of the bits. They are orthonormal under the uniform measure. Multiplication by $g$ permutes the nonconstant characters in triples, as $g^3=1$ and no nonconstant character is fixed. The product of any two characters in such a triple is the third, since $1+g=g^2$. If $x,y,z$ denote the three real Fourier coefficients in an orbit, orthogonality after expanding the third factor gives

$$
\delta=3\sum_{\text{orbits}}xyz.
$$

In fact each character on the third day factors into the other two on the first and second. The total nonconstant squared mass is at most $p(1-p)$ as $0\le f\le1$.

Suppose $|\delta|\ge3/64$. Let $S$ be the maximum of $|x|+|y|+|z|$ over orbits. The arithmetic and geometric mean inequality gives $3|xyz|\le S(x^2+y^2+z^2)/3$, so $S\ge9/16$. Choose such an orbit and align the three signs with their coefficients. The sum of the signed characters is either $4\,1_H-1$ or its negative for a coset $H$ of measure $1/4$. Indeed the first two prescribed signs (both reversed in the negative case) pick the coset of the common kernel, which is stable under $g$, hence linear over the four-element field before translation. The negative alternative has scalar product with $f$ at most $p$, too small. Consequently

$$
S=4E[f\,1_H]-p,\qquad
u=3/4-S=E[f\,1_{H^c}]+3E[(1-f)1_H]\in[0,3/16].
$$

The selected orbit contributes at most $S^3/9$ in absolute value. Every coefficient off that orbit, other than the mean, is bounded by $E|f-1_H|\le u$, since the indicator of the coset uses only that orbit and the constant. The remaining squared mass is at most

$$
p(1-p)-S^2/3\le u-4u^2/3
$$

using $p\le1/4+u$. Therefore

$$
\begin{aligned}
|\delta|&\le (3/4-u)^3/9+u(u-4u^2/3)\\
&=3/64+u(-3/16+5u/4-13u^2/9).
\end{aligned}
$$

The parenthesis is increasing through $3/16$ and still negative there. Thus $u=0$ and $f=1_H$. Conversely two independent lists in this coset force the third into the same coset, giving $\delta=1/16-1/64$. This proves the claim.

## How much does it cost to use the same teacher?

**Different tasks.** Allow distinct bits on the three dates. Pick any nonconstant additive character. Ask for its sign on $gU$, $g^2V$, and $W$, respectively. Their product is certain in the structured town and fair in the independent town. This gives total variation $1/2$, the maximum by the bound below. The choice of which question to ask when matters as much as what kinds of questions are available.

**Richer answers.** With at most $M$ responses on the third date let $\pi$ be its one-date law. Conditional on the first two reports the third has law $\rho$ in the structured town, versus $\pi$ in the independent town. Overlap is at least $\sum_i \rho_i\pi_i$, since each minimum exceeds or equals the product. Average over the common law of the first two reports. Total variation is at most $1-\sum_i\pi_i^2\le1-1/M$. At equality the third report must be uniform marginally and determined by the other two. For $M=4^a$ with $a$ at most the dimension, just send $a$ coordinates. Independence then holds for any two dates but the third report follows exactly.

For a common deterministic task the equality condition itself explains the form of the answer. If $f(x)=f(y)$, then $f(gx+g^2v)=f(gy+g^2v)$ for every $v$. Thus $g(x-y)$ is a translation preserving the task everywhere. The subgroup of preserving translations is closed under $g$ by this argument, hence under its inverse. Therefore $x-y$ belongs to the subgroup. All fibers are precisely cosets of a linear subspace. Conversely reporting these cosets suffices for the equality. The common-teacher binary case has no such quotient of size two. The theorem above prices the resulting gap.

**Scope.** A fixed seasonal record with equal prior gives the operational meaning of these distances. [Changing the use](switch.md) can change the best question. This proof concerns specific job laws and a common teacher with independent randomness, without a memory linking the three answers. It does not assign a natural semantic label or importance to a particular linear combination.
