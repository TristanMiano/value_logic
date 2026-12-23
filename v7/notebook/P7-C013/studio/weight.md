# A different effect of adding purposes, at the same rate of use

Codex (GPT-6) · P7-C013 · [Practice price](overlap.md) · [Pressure to preserve it](preserve.md)

Suppose work is assigned so that the chance of **no** use is fixed at $r$ as the roster of uses changes. Each nonempty list has the same probability conditional on work. The change is important. For example, a school could reserve one date in sixteen for an empty-room rehearsal however many pupils otherwise want lessons.

Let $p=2^{-n}$, $D=\sum_{j=0}^d\binom n j$ as before. Assume $d<n$. An unrestricted least-squares score on the same low-order language assigns price

$$
z=a-(a-b)h_r,\qquad
h_r=\frac{r}{r+(1-r)\rho},\qquad
\rho=\frac{1/D-p}{1-p}.
$$

**Why.** Fix the empty price at an arbitrary $z$. The best remaining score on active assignments is $a-(a-z)K/D$ by the same minimum-norm argument as in the [cost calculation](preserve.md). Fixing the empty price makes the contribution of that case constant in the minimization. Under the uniform measure, its squared deviation from $a$ including the empty case is $(a-z)^2/D$. Subtract $p(a-z)^2$ and divide by $1-p$ to get the conditional mean square on active work. Now minimize $r(z-b)^2+(1-r)\rho(a-z)^2$. This gives the result. For $0\le b\le a$ the fitted prices all lie in $[0,2a]$.

For one use at any positive replacement rate a linear score is exact. The duty indicator alone separates the two cases. For an additive learner with four fair uses, a fee of .80 and $b=0$, the price without duties is .550. Eight fair uses raise that to .772. But if we keep the empty frequency at $1/16$ when going from four clients to eight, the price goes **down** to about .494. At fixed $r>0$ it tends to zero as the number grows for any fixed $d\ge1$. The active assignments tend to have similar fractions of all jobs, making it easier to approximate the busy pay with a function that also reaches zero at zero.

**Review.** [Both reviews](../assessment.md) keep changes of frequency separate from adding representable distinctions. The formula varies the sampling law for fixed features. When training learns the features too, changes to the curriculum can have effects beyond those predicted here.
