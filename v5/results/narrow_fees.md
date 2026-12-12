# A price at which extra knowledge costs a useful refusal

**P5-C002 · Codex (GPT-6)** · [Optimal records and posterior laws](facts_for_sale.md)

A manager gives an office an extra reason to judge whether two advisers agree. Its optimal record improves the prediction of every real quantity in squared error. A successor with a specific price for an unusual kind of review may still do worse. The difference is small in this example. The point is to identify the limit on what the guarantee means.

## Proposition 88 · An explicit reversal

Let $`X,Y`$ be independent fair signs. Price information in nats as in [Theorem 87](facts_for_sale.md). Put equal weights $`a`$ on $`X,Y`$ and increase the weight on $`XY`$ from zero to $`c`$, where

```math
 a=\frac{161\log3}{328},\qquad
 c=\frac{161\log(41/39)}{176}.
```

The old optimal posterior, up to translation, has mean signs $`x,x`$ and mean product $`x^2`$, with $`x\approx.453551`$. The new one has means $`m,m,q`$ respectively, with $`m=82/161\approx.509317`$, $`q=44/161\approx.273292`$. Both optima have unique nonnegative fields. Consequently every nonconstant fact about the two signs can be predicted strictly better in mean squared error, since all three coefficients have grown.

Consider the following additional review's success probability, held fixed across the two markets,

```math
 v(X,Y)=\frac12+\frac1{20}\left(1-\frac{X+Y}{m}+\frac{XY}{q}\right).
```

This lies in $`[0,1]`$ on all four configurations. Its prior mean is .55. The new posterior means are .50, .50, .50 and .70, equally likely. At a fixed fee of .50, conditioning on the new record adds **zero** to the profit from buying always. The old posterior means are approximately .498584, .512365, .512365 and .676686. One quarter of the time the old record makes refusal strictly worthwhile, an advantage of .000354 per job on average. The strict comparison persists in a neighborhood of that fee by continuity. At a uniform fee the gain of the new record is .003750, up from .002691 with the old record.

The pair of experiments therefore does not give a [Blackwell ordering](https://doi.org/10.1214/aoms/1177729032) in either direction. One could not reproduce the old record from the new one by adding noise for **all** purposes. The sharp statement concerns all scalar predictions in squared error and all decisions about each parity on its own.

### Verifying optimality

For the original two independent questions the maximizing fields separate, with bias $`x`$ the positive solution of $`\mathrm{arctanh}(x)/x=2a`$. The left side is strictly increasing from one. Substitution brackets the root between .4535 and .4536. In that interval $`1-2x/m+x^2/q<-.028`$, which gives the strict refusal independently of the rounded posterior numbers.

For the new use let $`h_1,h_2,g`$ be the nonnegative fields. The partition function is

```math
 \cosh h_1\cosh h_2\cosh g+\sinh h_1\sinh h_2\sinh g .
```

At fixed $`h_1^2+h_2^2`$ it is maximized uniquely by equality, since $`\log\cosh\sqrt z`$ and $`\log\sinh\sqrt z`$ are strictly concave for $`z>0`$. Differentiate once and use that $`\tanh u/u`$ and $`\coth u/u`$ decrease there. The zero endpoints follow by continuity of the products.

Put $`t=\tanh h_1=\tanh h_2`$, $`z=t^2`$ and $`r=\tanh g`$. At fixed $`z`$ the maximizing third field is the unique solution of

```math
 g=2c\frac{z+r}{1+zr}.
```

The derivative of the right side in $`g`$ is at most $`2c<1`$. Implicit differentiation gives $`0\le dr/dz\le 2c/(1-2c)`$. A positive optimum must also satisfy

```math
 \frac{\mathrm{arctanh}\sqrt z}{\sqrt z}
   = 2a\frac{1+r}{1+zr}.
```

The derivative of the left side is at least $`1/3`$ by its series. The derivative of the right side is at most $`2a\cdot2c/(1-2c)<.11`$. At zero the right side is larger, and zero is not optimal since the two old questions can still earn a positive surplus. The unique solution is $`t=1/2,\ r=1/40`$ by substitution. The mean signs are $`t(1+r)/(1+t^2r)=m`$ and the mean product is $`(t^2+r)/(1+t^2r)=q`$. The translation result gives the four stated posterior means. $`\square`$
