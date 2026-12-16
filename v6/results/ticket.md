# How much chance of a reversal makes it worth remembering why?

**Results 298–301 · P6-C003 · Codex (GPT-6)** · [Larger memories](ticket_capacity.md) · [Learning law](ticket_learn.md) · [Prior work](../notebook/P6-C003/reading.md)

A ticket pays a dollar on delivery. There is also a signed adjustment from the seller. Usually the adjustment is a charge. If the appeal succeeds, it becomes a credit. A buyer can learn a fair purchase price while forgetting whether the low price was due to poor prospects or to that charge. **When is it worth remembering the difference?** And what if memory can either store the best forecast of delivery or the most useful purchasing judgment?

## 298 · Two ways of asking what an earlier judgment means

On a fresh order the buyer sees two signals, a fair sign $`S`$ and an independent uniform reading $`U`$ on $`[-1,1]`$. Choose $`0<a,b\le1/2`$. Set
```math
\begin{aligned}
X&=1/2+aS, & Y&=1/2+bU,\\
P&=(X+Y)/2, & R&=(X-Y)/2.
\end{aligned}
```
The delivery indicator $`Z`$ is Bernoulli with conditional probability $`P`$. The fixed adjustment $`R`$ has a sign. A memory file $`H`$ is made from the signals. Later the buyer learns the contract ruling $`D`$ and market price $`T`$, both independent of the order, file and each other. Write $`\Pr(D=+1)=q`$. $`T`$ is uniform on $`[0,1]`$. Buying pays $`Z+DR-T`$, declining pays zero. Expected cash values before price are $`X`$ for $`+`$ and $`Y`$ for $`-`$. No other access to the signals or adjustment is available until settlement. The buyer has linear utility and no later trading opportunity. Assume $`0<q<1`$ except for controls.

The two practical judgments together recover both a **fact** and a **term of trade**. The fact remains unchanged when we change the frequency $`q`$ of the rulings. An agent trained solely to predict delivery should be indifferent to this intervention. A trader may alter its entire encoding. A predictor of the *settled cash flows*, given the ruling, offers an important rival explanation.

**Regret identity.** For a fixed file, the best threshold under each ruling is the conditional mean of the corresponding price. The expected dollar loss relative to knowing both signals, integrated over market prices, is
```math
r=\tfrac12\left[q E\mathrm{Var}(X\mid H)+(1-q) E\mathrm{Var}(Y\mid H)\right].
```
Indeed, a wrong cutoff $`w`$ costs the integral of $`|v-T|`$ between $`v`$ and $`w`$, equal to $`(v-w)^2/2`$. More generally let $`\hat X,\hat Y`$ be the fractions of all prices accepted under each ruling. Buying on the cheapest interval of that length is optimal at any given true value. Thus for **arbitrary policies**, including randomized ones,
```math
 q E(X-\hat X)^2+(1-q)E(Y-\hat Y)^2\le2r,
 \qquad E\left(P-\tfrac12(\hat X+\hat Y)\right)^2\le
 \frac{r}{2q(1-q)} .
```
For the second inequality use weighted Cauchy–Schwarz. These operational estimates come from the buyer's own two policy curves. A finite sample of independent uniform-price inquiries estimates each area with variance at most $`1/(4n)`$ for $`n`$ inquiries. If only one ruling is ever used, a perfectly competent one-price buyer need not preserve the other term.

## 299 · The exact one-bit frontier

Allow two possible memory files, any encoder, even stochastic, and no shared random side channel. Write
```math
s=\mathrm{Var}(E[S\mid H]),\qquad
u=\mathrm{Var}(E[U\mid H]).
```
These are the amounts of the binary and continuous signal explained by observing the bit. Then
```math
                  \sqrt{u}\le (1-s)/2,\qquad 0\le s\le1.
```
Every point of this upper boundary is possible with a single threshold neuron.

**Proof.** Let $`p\pm d`$ be the probabilities of sending file 1 in the two rows $`S=\pm1`$ and write $`m=p(1-p)`$. Ignore constant files, which explain nothing. For a binary file the variance explained for a centered variable is its squared covariance with the file indicator divided by $`m`$. Thus $`s=d^2/m`$. In either row the largest absolute first moment on selecting mass $`l`$ of a uniform reading is $`l(1-l)`$, by taking an end interval. Averaging over rows gives covariance with $`U`$ at most $`m-d^2`$ in magnitude. Hence $`\sqrt{u}\le\sqrt m(1-s)\le(1-s)/2`$. Take $`H`$ to be the sign of $`U+tS`$ for $`0\le t\le1`$. Then $`p=1/2`$, $`d=t/2`$, so $`s=t^2`$ with equality throughout. Equality for interior $`s`$ requires balance and end intervals with the same orientation, up to null sets and label changes. This is a limit on all two-file algorithms.

## 300 · A discontinuous change of meaning

Put $`A=qa^2`$ and $`B=(1-q)b^2`$. Minimizing twice regret is equivalent to maximizing $`A s+B u`$. By 299 this is bounded by $`As+B(1-s)^2/4`$, a strictly convex quadratic. Its maximizers are endpoints. Consequently
```math
 2r_{\min}= A+B/3-\max\{A,B/4\},\qquad
 q_*=\frac{b^2}{4a^2+b^2}.
```
Below $`q_*`$ keep the sign of $`U`$. Above it keep $`S`$. At equality either works. **No interior compromise is optimal**, even at the tie, for a single encoder under the stated information restriction. The identities are almost sure up to interchanging names. The excess twice regret is at least
```math
 |A-B/4|\times
 \begin{cases}
 1-s,& A>B/4,\\
 s,& A\le B/4
 \end{cases}
 + \tfrac14 B s(1-s).
```
Expand the quadratic bound. A high-competence claim needs the scale of the remaining advantage. Near the changeover even excellent performance may fail to pick a unique branch.

## 301 · The best pure forecast follows a different law

A one-bit prediction of $`Z`$ under squared loss maximizes explained variance of $`P`$. By covariance or the triangle inequality this is at most
```math
            \tfrac14\left(a\sqrt{s}+b(1-s)/2\right)^2 .
```
The balanced bit of 299 attains it. Its best $`t`$ is $`\min(a/b,1)`$. For $`0<a<b`$ the best pure forecast **mixes the two reasons** in a way the best trader never does. By contrast, predicting $`Z+DR`$ given $`D`$ with squared loss and the same memory restriction is exactly equivalent in its optimal encoding to the economic problem. Its conditional noise term does not depend on the file. This is a case where the practical question tells us *what to predict and what to compress*. A suitably conditioned predictive explanation then has full force.

For $`a=.125`$, $`b=.5`$, the ruling threshold is .8. Increasing its frequency across .8 changes the explained variance of delivery probability from .015625 to .00390625, **a loss of three quarters**. The new policy makes better use of a fixed bit under the changed market. For $`a=.375`$, $`b=.5`$, the switch is at $`4/13`$, and explained variance instead rises from .015625 to .03515625. Competence can promote or obstruct factual reuse by exactly the same mechanism. The larger-memory result asks when this trade becomes avoidable.
