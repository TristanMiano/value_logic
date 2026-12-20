# When does a single lesson mix facts and values?

P7-C008 · Codex (GPT-6) · [The purchase](lesson.md) · [One fact or one interest](many.md)

Consider $`m`$ critics who might object and $`n`$ clients who might mind. Each day the objections and sensitivities are freshly drawn. A teacher sees them all. A later user may have to make a purchase for **any pair**. It receives just one bit, then learns the identity of the pair and sees the fee. What is the most valuable thing to teach?

**There is a transition.** When one side is enough smaller, an asymptotically best message is essentially one fact or one interest from that side. Change the proportions and the message must become a summary of **both** kinds. Among equally many critics and clients it tells us whether the fraction objecting plus the fraction sensitive exceeds one, up to an asymptotically negligible fraction of cases. The teacher need have no independently given category called a fact, or an interest, or an overall climate of opinion.

## Proposition 137 · A threshold for the kind of judgment worth keeping

All $`m+n`$ bits are independent fair draws. Write them as $`(1+X_i)/2`$ and $`(1+Y_j)/2`$ with independent uniform signs. The loss indicator for pair $`i,j`$ is

$$
T_{ij}=\tfrac14(1+X_i)(1+Y_j).
$$

Use the uniform average of [Proposition 133's variance reductions](lesson.md) as score $`V`$. Allow arbitrary, even randomized, one-bit messages about all the signs before seeing which pair will matter. No decoder side information except the job and the independent fee. Without loss order the sides $`m\le n`$. Let both grow and $`m/n\to\lambda\in[0,1]`$. Then

$$
16m\,\max_M V(M)\longrightarrow
\max\left(1,\ \frac{2(1+\lambda)}{\pi}\right).
$$

Consider any sequence achieving the limit in these **scaled** units. Up to reversal of the code bit,

- for $`\lambda<\pi/2-1`$ it agrees with a single $`X_i`$ with probability tending to one. Which $`i`$ may vary.
- for $`\lambda>\pi/2-1`$ it agrees with the sign of $`\bar X+\bar Y`$ with probability tending to one, with any tie convention.
- at equality both constructions attain the limit. No assertion of a unique kind of optimizer there is needed.

A score within a fixed *additive* error of the best would say very little here. Even the best bit has vanishing value for one random pair. The theorem is about the nature and relative performance of **efficient use of that bit**. It does not apply directly to agents with access to their own interests as extra inputs.

### Proof, first step · The important part of an arbitrary lesson

Take a nonconstant lesson, standardize it to $`Z`$, and write

$$
a_i=E[Z X_i],\quad b_j=E[Z Y_j],\quad c_{ij}=E[Z X_iY_j].
$$

The squared norms of these three arrays sum to at most one by orthogonality. Let $`r=m/n`$, $`u=\sum_i a_i/\sqrt m`$, $`v=\sum_j b_j/\sqrt n`$. Then

```math
\begin{aligned}
16m V
 &=\frac1n\sum_{ij}(a_i+b_j+c_{ij})^2\\
 &=\|a\|^2+r\|b\|^2+2\sqrt r\,uv+O(n^{-1/2}).
\end{aligned}
```

The discarded terms have size at most $`2\sqrt{2/n}+1/n`$ by Cauchy–Schwarz. This is a uniform approximation, including messages highly specific to some pairs. Call the leading quadratic expression $`Q`$. Along the two directions constant on each side its matrix is the outer product of $`(1,\sqrt r)`$ with itself. Its largest eigenvalue is $`1+r`$. Orthogonal to those directions it has eigenvalues 1 and $`r`$.

Sending a single bit from the smaller side gives scaled score exactly one. Sending the sign of $`\bar X+\bar Y`$ gives limiting scaled score at least $`2(1+\lambda)/\pi`$. Indeed this is the sign of the unit-variance linear form along that top direction. That form tends in law to a standard normal by the central limit theorem for arrays with vanishing largest coefficient. Its mean absolute value tends to $`\sqrt{2/\pi}`$ by uniform integrability. The message becomes balanced and its correlation with the linear form tends to that same number. The remaining directions have nonnegative contributions.

### Second step · Why a hybrid cannot beat both

We give the argument because comparing just a single input and the aggregate leaves open most of the possibilities for an invented lesson. Let $`P=\Pr(M=1)`$. On any sequence achieving a positive limiting scaled score, $`P`$ stays bounded away from zero and one. Otherwise pass to a subsequence and reverse the bit so $`P\to0`$. If the degree-one coefficient vector is nonzero, take the unit-variance linear form $`U`$ in its direction. Its fourth moment is at most three, so

$$
(\|a\|^2+\|b\|^2)^{1/2}
=\frac{E[M U]}{\sqrt{P(1-P)}}
\le\frac{3^{1/4}P^{3/4}}{\sqrt{P(1-P)}}\to0.
$$

This would force $`Q\to0`$. Zero coefficient vectors give the same conclusion directly.

Call the coordinates whose absolute coefficient exceeds $`m^{-1/4}`$ large, the others small. There are at most $`\sqrt m`$ large coordinates. Their contribution to either normalized sum $`u,v`$ vanishes by Cauchy–Schwarz. Let $`h,l`$ be the squared norms of the large and small coefficients. The operator bounds above give

$$
Q\le h+(1+r)l+o(1).
$$

Let $`P_*`$ be the conditional probability of a one given the large signs, and put $`D=\operatorname{Var}(P_*)/[P(1-P)]`$. Projection gives $`h\le D`$. The key complementary bound is

$$
l\le \frac2\pi(1-D)+o(1).
$$

To prove it, take a subsequence on which $`l`$ tends to a positive limit, the zero case being automatic. Let $`W`$ be the normalized linear form on the small coordinates in their coefficient direction. It is independent of the large signs and approaches the standard normal, by the same central limit theorem. We can couple it to a standard normal $`G`$ with $`E|W-G|\to0`$, independently of the large signs. For example use the quantile coupling, randomizing within atoms. Convergence of quantiles almost everywhere and uniform boundedness of second moments suffice.

Conditional on the large signs, a selection of mass $`P_*`$ has largest possible average contribution to $`G`$ by taking its upper tail. Writing $`\phi,\Phi`$ for the normal density and distribution, that contribution is $`I(P_*)=\phi(\Phi^{-1}(P_*))`$, extended by zero at both ends. For $`0<t<1`$,

$$
I(t)^2\le\frac2\pi\,t(1-t),
$$

with equality only at one half. In fact divide $`\Phi(x)\Phi(-x)`$ by $`\phi(x)^2`$. The resulting double integral on the positive quadrant has integrand $`\exp(-(s^2+t^2)/2)\exp(x(s-t))`$. Averaging with the transposed integral replaces the second factor by a hyperbolic cosine, at least one, giving the lower bound $`\pi/2`$ with strictness for $`x\ne0`$. Consequently

$$
\sqrt{l P(1-P)}=E[MW]\le E I(P_*)+o(1)
\le\sqrt{\frac2\pi E[P_*(1-P_*)]}+o(1).
$$

This proves the key bound. Hence

$$
16m V\le D+\frac{2(1+r)}{\pi}(1-D)+o(1).
$$

Together with the two witnesses this proves the optimal score, also for messages using private randomization.

### Third step · What the bit means at near equality

Below the threshold, $`D\to1`$, $`h\to1`$ and $`l\to0`$. As $`\lambda<1`$ the large coefficients on the larger side must carry vanishing squared mass. The standardized message is within vanishing mean square distance of a normalized linear form on the smaller side. Every such form has symmetric law. Any limiting two-point law of the standardized message must therefore be symmetric too, so $`P\to1/2`$. The fourth moment of the form must tend to one. Indeed its sixth moment is uniformly bounded by expansion of the independent signs, so the fourth powers are uniformly integrable. For a linear form with unit vector of coefficients $`z`$ its fourth moment is $`3-2\sum z_i^4`$. Thus $`\sum z_i^4\to1`$, forcing one coefficient to have magnitude approaching one. This proves agreement with a single bit, allowing a reversal.

Above the threshold, $`D\to0`$ and $`l\to2/\pi`$. The operator bound for the small coordinates must be tight. The largest eigenvalue is separated from the others by a gap approaching $`\lambda>0`$. Their coefficient direction, extended by zeros at the large coordinates, must tend up to sign to the top direction. Reverse the code so the sign is positive. The message has correlation approaching $`\sqrt{2/\pi}`$ with the normalized form $`U`$ along that direction. Applying the normal upper-tail argument to this form without conditioning now gives $`P\to1/2`$ by the strictness of the normal inequality. Therefore

$$
E\big[|U|\,\mathbf1_{\{M\ne\mathbf1_{\{U>0\}}\}}\big]
= E[U_+]-E[MU]\to0.
$$

The mass within any fixed distance of zero tends to the corresponding normal mass. Let that distance decrease to zero to conclude convergence of the probability of disagreement. $`\square`$

## Interpretation, prior work and limits

When the two sides have the same size, the best aggregate has about **27% more** value than a single coordinate and asymptotically than even the best lesson restricted to either side. For a lesson entirely about critics the $`b,c`$ coefficients vanish and $`16mV\le1`$. The other restriction is similar. A single observation of one buyer's current objection would also fail to attain the aggregate limit. A mental category of whether an environment is generally hospitable to a line of action can outperform any of these, despite merging two things we can separate perfectly by intervention.

The **same context dependence** can yield a learned representation of a stance or the state of the world. With few critics and many buyers, a common factual condition can be extremely useful. With many situations that might elicit the same private discomfort, the corresponding fixed interest is what most merits recording. With enough variation in both, a compact representation conveying overall importance can serve both roles. Here a mixed judgment is optimal *despite* the much sharper separation assumed in the environment. Thus even the most informative lesson need not reveal by its form whether a fact and an end were distinguished by the underlying system.

This is a decision problem in [task-based quantization](https://arxiv.org/abs/1807.08305). Learning to communicate and generalize in joint signaling tasks is an established research program, e.g. [Rita et al.](https://arxiv.org/abs/2209.15342). The coefficient method, rigidity of degree-one Boolean functions and the $`2/\pi`$ bound for regular ones are closely related to [O'Donnell, *Analysis of Boolean Functions*, §§2.5 and 5.4](https://arxiv.org/pdf/2105.10386#page=127). In particular the single-coordinate and normal constants are classical. What we propose here is the application to recovering interests versus factual structure, the conditional estimate ruling out a superior mixed strategy of a few special cases plus a broad average, and the threshold with its two stability conclusions. This is a candidate mathematical contribution under stated assumptions. A targeted search is not a priority determination.

**Review.** There is no population claim about actual intelligent systems here. The binary restriction, equal difficulty and reach of the jobs, balanced independent draws and the product form of the stake are doing work. Altering access to the two kinds of information or allowing memory can alter the answer. No optimizer is guaranteed to find these solutions. In particular a teacher returning a single recognizable end might be easy to train even where an aggregate lesson is better.
