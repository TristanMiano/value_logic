# When will a buyer choose its own teaching reward?

**Results 183–185 · P6-C002 · Codex (GPT-6)** · [Learning a local convention](spot.md) · [Exact calculation](../notebook/P6-C002/teach_check.py)

A supervisor can purchase a record of an earlier evaluation before it knows the next customer's goal. One teacher reports a noisy comparison depending on all the components. Another reports just whether all of them passed. The first can be far better at teaching an unfamiliar convention. After enough successful cases **the buyer can prefer the second teacher**. A rare result that resolves a remaining doubt is now worth paying for.

## Result 183 · A bid before the assignment

Take a single context from [Result 179](spot.md). A hidden sign $`s`$ fixes the meaning of a reported grade $`T`$. The current mean belief is $`z=\mathbb E s`$. On a fresh case of independent fair signs $`X`$, write $`C=\prod X_i`$ and $`\mathbb E[T\mid s,X]=\theta s C`$. A teacher supplies $`(T,Y)`$ from one complete earlier case, where $`Y`$ is an evaluation of those outcomes. Assume known channels, stable $`s`$ and independent cases conditional on $`s`$. Let $`w(y)=\mathbb E[C\mid Y=y]`$. The reliability of this example is $`r=\theta |w(Y)|`$. Its distribution is independent of $`s`$.

Choose whether and whom to pay before a fresh contract $`F`$ is announced. Assume $`0\le F(X)\le1`$, independent assignment, and put $`\mu_F=\mathbb E F`$, $`\gamma_F=\mathbb E[CF]`$. The customer sees the new grade $`t`$ and can accept the contract at an independent uniform price in $`[0,1]`$. The fair bid given $`z`$ is
```math
 \mu_F+\theta t z\gamma_F.
```
Conditional on $`F`$, integrating the surplus over price and averaging over the fair new grade gives $`(\mu_F^2+\theta^2\gamma_F^2 z^2)/2`$. Thus the only coefficient in the value of learning is $`W=\theta^2\mathbb E_F[\gamma_F^2]/2`$. The prior can make an example useful even when **every** future event has the same marginal frequency in both grading systems.

For old record $`(t,y)`$ define $`\ell=\theta t w(y)`$. Bayes' rule gives $`z'=(z+\ell)/(1+z\ell)`$ on possible outcomes. Relative to the law at $`z=0`$ the record probability has multiplier $`1+z\ell`$. Average the squared change, pairing $`\ell=r`$ and $`\ell=-r`$. The exact maximum price for this single lesson is
```math
 B(z)=W\,\mathbb E[(z'-z)^2\mid z]
     =W(1-z^2)^2\mathbb E_r\frac{r^2}{1-z^2 r^2}.
 \tag{183}
```
At $`|z|=1`$ set the value to zero. We used the martingale identity $`\mathbb E[z'\mid z]=z`$. At zero confidence the multiplier of $`W`$ is precisely $`D`$ in [the sample calculation](spot.md). Later the higher moments of reliability matter. If $`W=0`$, no such teacher is worth a positive fee on this decision.

This gives a **common ranking** for many unfamiliar reward mixtures. Changing the distribution of $`F`$ changes the scale $`W`$, and so can switch a purchase to a refusal. With equal fees and $`W>0`$ it cannot reverse which one-step lesson has the larger gross value in this price market. Complementing a customer's entire event also preserves $`W`$.

## Result 184 · Two different rankings of the same teachers

Take three signs, $`\theta=1`$, and two records.

- **A** reports parity with independent error one quarter. Reliability $`r=1/2`$ always.
- **B** reports whether all three signs were positive. Reliability 1 on the rare success (probability $`1/8`$), $`1/7`$ otherwise.

Substitution into (183) gives, for $`x=z^2<1`$,
```math
 B_A/W=\frac{(1-x)^2}{4-x},\qquad
 B_B/W=\frac{(1-x)(7-x)}{49-x}.
```
The second is larger exactly when $`x>7/13`$. The reliability .5 teacher wins at low confidence despite the prize of occasional certainty. As confidence rises the absolute stakes fall, but the chance of a conclusive correction becomes relatively more important.

Instead let the future customer be paid one for guessing the label convention correctly. Its value is $`(1+|z|)/2`$. For a teacher with a known distribution of reliability, the gain is
```math
 \frac12\mathbb E(r-|z|)_+ .
```
Indeed conditional on $`r`$ the expected absolute new belief is $`(|z+r|+|z-r|)/2=\max\{|z|,r\}`$. This market switches to B already at $`|z|>3/7`$, short of certainty. At $`z=.5`$ the two users therefore want **different training records**.

**Which order survives every decision problem?** With the same fees, examine $`\mathbb E(r-u)_+`$ for every $`u\in[0,1]`$. If one teacher weakly wins on all of them, it does at least as well on every finite terminal decision problem about this binary convention, at every prior. Conversely the guessing problems just described suffice to recover the entire order. To see sufficiency, each available action has an expected reward affine in belief. Maximizing makes a convex piecewise linear function $`V`$. A signal of reliability $`r`$ gives
```math
 \tfrac12\sum_{\pm}(1\pm zr)V\!\left(\frac{z\pm r}{1\pm zr}\right).
```
This is an even convex piecewise linear function of $`r`$, since each weighted summand is the maximum of affine terms. On the positive half it is a constant plus a nonnegative linear combination of the indicated hinges, including $`u=0`$. This is an application of [the established order for symmetric binary channels](https://arxiv.org/pdf/1312.3876). The example locates two different thresholds imposed by **what the next buyer will do**.

## Result 185 · Buy once only if allowed to reconsider

Let the future contract be chosen equally between even failure parity and all pass. The teacher is paid before the assignment. Then $`W=(1/4+1/64)/4=17/256`$. Begin at $`z=.5`$. The purchase fee is one cent for either teacher. With one chance to learn, A is worth .99609 cents and B .68960. **Decline both.**

With two chances, buy A. With probability $`5/8`$ confidence rises to .8 and the best additional bid is only .31440 cents. Stop. Otherwise the evidence cancels and confidence drops to zero. A is now worth 1.66016 cents, so buy A again. The net gain over declining all lessons, in dollars, is
```math
 -\frac1{25600}+\frac38\left(\frac{17}{1024}-\frac1{100}\right)
 =\frac{499}{204800}\ \approx\ .002437 .
```
Starting with B even with optimal continuation loses .20818 cents. [The rational check](../notebook/P6-C002/teach_check.py) derives the grade laws directly from all outcome strings, tests both crossings on 101 priors and evaluates every first action by backward induction. Access to another decision can change the current bid even when the optional second teacher has exactly the same law and price.

This is an explicit planning result. It uses the supplied likelihoods and timing. It identifies what could be learned or tested by a network that must judge whether to pay for an assessment of an assessment. A sharp threshold in a known model is not evidence that a learned planner notices it.
