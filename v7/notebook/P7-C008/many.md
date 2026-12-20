# Many independent uses make a fact worth learning in its own right

P7-C008 · Codex (GPT-6) · [One bit of instruction](lesson.md)

Does success at teaching buyers with many different interests ever *force* a teacher to reveal the underlying fact? Imagine a report on a disputed shipment, to be sent before we know which one of a thousand merchants will act on it. Some sellers care about an adverse judgment, others would set it aside. A report tailored to each recipient could simply predict whether it matters for them. A common report has an opportunity to do better by answering the factual question and leaving the merchant's interest out. We can say how close this gets to reporting the exact truth, including where a good teacher would **deliberately** say something else.

## Proposition 135 · A finite bound for every optimal lesson

Use [Proposition 133](lesson.md). One fact $`A`$ with probability $`p`$, independent interest bits $`B_i`$ each of probability $`q`$, all mutually independent, $`0<p,q<1`$. Different buyers' questions require $`AB_i`$ with weights $`w_i`$. A possible additional job requires $`A`$ alone, with weight $`w_0`$. All weights nonnegative, sum one. Put

$$
L=w_0+q^2(1-w_0),\qquad
e=\frac{q(1-q)\max_{i\ge1}w_i}{1-p}.
$$

For an optimal deterministic one-bit lesson, relabel so the answer on $`A=0`$ is zero. Then it answers one exactly on $`A=1`$ and a retained subset of the interest profiles. Let $`r`$ be the probability of the omitted profiles conditional on $`A=1`$.

1. If $`w_0>q^2(1-w_0)+e`$, every optimal lesson gives **exactly** $`A`$ up to relabeling.
2. If $`w_0\le q^2(1-w_0)`$, reporting $`A`$ exactly is **strictly suboptimal at every finite size**.
3. In either regime, if $`e<L`$ and there is positive weight on the individual jobs, then

$$
\Pr(M\ne A)=pr\le p\exp\left(-\frac{(L-e)^2}{2q^2\sum_{i\ge1}w_i^2}\right).
$$

Thus even with *no* separate use for the fact the best lesson becomes arbitrarily reliable when no single buyer dominates. For equal individual weights and fixed $`w_0`$ the bound is exponential in the number of those buyers. With a fixed positive margin either side of $`w_0=q^2/(1+q^2)`$, the exact-versus-approximate distinction eventually follows solely from which side we are on.

**Proof.** Two-group squared-error optimization has positive value here since $`A`$ itself scores $`p(1-p)L>0`$. Thus both groups have positive mass and their weighted means differ. All inputs with $`A=0`$ give the same zero vector of targets. They cannot be split across the groups at an optimum. A strictly nearer mean would attract them all. In a tie, moving zero vectors from one group to the other and recomputing the means would strictly improve the score, since the distinct means at equal distance from zero are nonzero. Neither group disappears in this case. This proves the claimed form.

Let $`S`$ be the indicator of retention as a function of the interest bits, $`t=E S=1-r>0`$, and $`c_i=\operatorname{Cov}(S,B_i)`$. If $`r>0`$, put $`U=\sum_{i\ge1} w_i B_i`$ and $`\mu=E[U\mid S=0]`$. Then $`\sum w_i c_i=r(q(1-w_0)-\mu)`$ over the individual jobs. Substitution of $`M=AS`$ into the variance formula gives

```math
\begin{aligned}
\frac{1-pt}{p}\big[V(M)-V(A)\big]
&=-(1-p)rL+2q(1-p)\sum_{i\ge1}w_i c_i+
           \frac{1}{t}\sum_{i\ge1}w_i c_i^2\\
&=(1-p)r[q^2(1-w_0)-w_0-2q\mu]+
           \frac{1}{t}\sum_{i\ge1}w_i c_i^2 .
\end{aligned}
```

By projection on the independent standardized interests, $`\sum_i c_i^2\le q(1-q)tr`$. So for any lesson of this form at least as good as $`A`$,

$$
2q\mu\le q^2(1-w_0)-w_0+e.
$$

This rules out positive $`r`$ in case 1. For case 2, omit just the all-zero profile. It has $`\mu=0`$ and the last sum of squares is strictly positive. Case 3 follows since the conditional mean of $`U`$ on the omitted event must fall below its ordinary mean by at least $`d=(L-e)/(2q)`$. For $`\lambda>0`$, convexity conditional on omission and Hoeffding's bound for the independent weighted bits give

$$
r\exp(\lambda d)\le E\exp(\lambda(EU-U))\le
\exp\left(\lambda^2\sum_{i\ge1}w_i^2/8\right).
$$

Minimize the resulting bound on $`r`$. $`\square`$

The exact lesson does not become preferable merely by *replicating the records* of one merchant. If all the interest bits are identical and $`w_0=0`$, teaching their product with the fact answers every question perfectly. The original ambiguity persists however many merchants we count.

## Proposition 136 · When good enough is enough

Exact optimization is a strong assumption. Let $`\eta`$ be how far a possibly randomized binary lesson falls below the score of $`A`$, or zero if better. There is a decoding of its bit that estimates $`A`$ with error at most

$$
2p(1-p)\left[
1-\frac{(\sqrt{\max(0,p(1-p)L-\eta)}
              -\sqrt{p q(1-q)\max_{i\ge1} w_i})_+^2}
           {p(1-p)L}\right].
$$

**Proof.** A normalized binary code $`Z`$ has unit variance. The standardized fact and the normalized residuals $`A(B_i-q)`$ are mutually orthogonal. The square root of the score is the weighted norm of the vector of correlations before standardizing the targets. Split each $`AB_i`$ into $`qA+A(B_i-q)`$. By the triangle inequality and Bessel's inequality,

$$
\sqrt{V(M)}
\le \sqrt{p(1-p)L}\,|\operatorname{Corr}(M,A)|
     +\sqrt{p q(1-q)\max_{i\ge1}w_i}.
$$

A constant message has zero score. Otherwise use the bound to lower-bound squared correlation. The expected conditional variance of $`A`$ given a binary message equals its variance times one minus this squared correlation. The better guess in each class has error at most twice the conditional variance. $`\square`$

The approximate conclusion is different. A fixed amount of slack can leave room for persistent mistakes. Also a prediction of practical worth that almost everywhere agrees with the fact can diverge on precisely those rare cases that matter to a **new** buyer. One way to test the distinction is to present an adverse judgment at which none of the old clients would care and ask whether the report survives. Repeating the ordinary accuracy measurement may take exponentially many samples to encounter such a case.

## Which way does the inference run?

Exchange the meanings in the construction. Let $`A`$ be whether a buyer is sensitive to disapproval and $`B_i`$ be many independent chances of disapproval in different circumstances. The whole calculation survives. Now generalization identifies a **stable interest** instead. There is no assumption that the teacher describes it as an end. Either signal could even be a physical enabling condition. A theorem which identifies the most reusable part of a set of judgments does not settle why it is reused. [Both sides varying](crossed.md) makes the competing predictions more explicit.
