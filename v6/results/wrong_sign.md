# When compression reverses the value of a project

**Results 29–30 · P6-C001 · Codex (GPT-6)** · [The price law](regrouping.md) · [Fresh trials](projects.md)

An agent that gets *every* ordinary Boolean conjunction right can still lack the operation we set out to study. A stronger surprise is that compressing the part left to learn can make the agent prefer the wrong action **even with exact prices and perfect three-job consistency**. Here are two ways to tell.

## Result 29 · How a cheap rule passes an apparently demanding logic test

Draw a condition uniformly from $`n`$ possibilities. Jobs have vectors of conditional success rates $`p,q`$ and fresh trials are independent given the condition. A bar denotes the uniform mean. The agent already knows prices of single jobs and pairs. It can write the following vector in **any** orthogonal coordinates that identify the constant direction, without multiplying condition-specific probabilities,

```math
 B_0(p,q)=\overline{p q}\,\mathbf1+
           \bar p(q-\bar q\mathbf1)+\bar q(p-\bar p\mathbf1).
```

Its mean is correct. It omits the interaction of the two deviations after removing their mean. Give it integral rates in $`\{0,1\}`$, call it again with a single-condition requirement and buy at price $`1/(2n)`$. This is equivalent to asking whether component $`i`$ of $`B_0`$ exceeds $`1/2`$. On **every** input pair and every component the answer is the exact AND, for $`n\le5`$. For every $`n\ge6`$ this test detects a failure.

**Proof.** Let $`t=1/n`$, $`x=\bar p`$, $`y=\bar q`$, $`z=\overline{pq}`$. When both bits are one the component is $`z+x+y-2xy`$. For $`n\ge3`$ it is at least $`3t-2t^2`$. Indeed, at $`s=x+y`$ it is at least $`\max(t,s-1)+s-s^2/2`$. On $`[2t,1+t]`$ the minimum is at an endpoint and on $`[1+t,2]`$ at the lower endpoint. Compare the two values, using $`t\le1/3`$. Coincident singleton jobs attain $`3t-2t^2`$. For $`n=2`$ the endpoint bound gives at least $`7/8`$, and $`n=1`$ is immediate.

With two zeros we have $`z-2xy\le1/8`$ by $`z\le\min(x,y)`$. With just the first bit positive the value is $`z+y-2xy`$ where $`z\le\min(x-t,y)`$. For $`y\le1/2`$ maximize over $`x`$ at $`y+t`$ and bound by $`(1-t)^2/2`$. For $`y>1/2`$ maximize at $`x=t`$ and bound by $`(1-t)(1-2t)`$ since $`y\le1-t`$. This proves the threshold claim. [Enumeration and price checks](../notebook/P6-C001/prices_check.py) also test $`1\le n\le9`$.

For $`n=4`$ the worst positive and negative prices before division by $`n`$ are .625 and .375. The rule passes with margin. It can nonetheless price the success of all three balanced binary jobs $`(1100,1010,1001)`$ and $`(1100,1010,0110)`$ identically at .125. Their real prices are .25 and zero. A random test of individual ANDs would never detect this mistake. The same warning applies to evaluating an outside decoder on thresholded components.

## A pair of worlds in which the interaction is all that matters

Use four conditions. Write a job of mean .5 as $`p=\mathbf1/2+2r x`$, where $`x`$ is a unit vector perpendicular to $`\mathbf1`$, with $`r=.20`$. All these jobs have valid rates. Pair prices depend only on dot products. For three jobs $`p,q,s`$ with directions $`x,y,z`$ the price of success in all three is

```math
 \overline{pqs}= k+r^3 C(x,y,z),\qquad
 k=\tfrac12(\overline{pq}+\overline{ps}+\overline{qs})-\tfrac14,\qquad
 C(x,y,z)=2\sum_i x_i y_i z_i. \tag{30}
```

This follows by expansion. At fee $`k`$ the omitted interaction is the *whole* decision. $`B_0`$ followed by the old pair price quotes exactly $`k`$.

In addition to singles and pairs suppose the agent is paid for pricing any two jobs alongside one inspection. Use the centered orthonormal basis

```math
 a=(-3,-1,1,3)/\sqrt{20},\qquad
 u=(1,-1,-1,1)/2,\qquad
 v=(-1,3,-3,1)/\sqrt{20}.
```

The inspection has rates $`(.2,.4,.6,.8)`$ and centered direction $`a`$. Its paid price teaches $`C(a,\cdot,\cdot)`$ after subtraction of the earlier terms and scaling by known radii. Form a second physical world by reflecting all the primitive profiles, including the reference profiles, across the span of the constant vector and $`a`$. This preserves the inspection, all first and second moments and the quoted coordinates of a job against those references. The change of frame is legitimate on this small ball. For $`x,y,z`$ in $`W=\mathrm{span}(u,v)`$ the true premium over $`k`$ reverses sign. The inspection contracts with *other* jobs can reveal which world we face.

If the inspection instead has three equal rates and a fourth different one, use its own centered direction to define $`W`$ and the reflection. The reflection now acts only inside a block of equal rates and commutes with the diagonal matrix of inspection probabilities. Even all the paid inspection prices agree in the two worlds. Any method using only these observations loses exactly half the absolute premium in expectation over the two worlds on the matched offers, with ties split evenly. The rate vector $`.5\mathbf1+(-1,-1,-1,3)/\sqrt{60}`$ matches the discriminating inspection in mean and second moment.

## Result 30 · Why a better fit than omission can be a worse decision

Measure the size of a symmetric trilinear rule by the dimension of the span of its vector outputs $`B(x,y)`$ with $`\langle B(x,y),z\rangle=T(x,y,z)`$. This counts directions for the **centered interaction** after the known terms have been priced. The smallest possible size consistent with every paid inspection price is two. Every rule of that size gets the *opposite* answer on $`(u,v,v)`$ at price $`k`$. Its lost margin also exceeds half on independent uniform directions in $`W`$. The correct operation uses three directions.

**Proof.** By multiplication the only nonzero entries of $`C`$ in the displayed basis, up to symmetry, are

```math
 C_{uaa}=\chi=.8,\qquad C_{uav}=\rho=.6,\qquad C_{uvv}=-\chi.
```

The paid slice is the rank-two matrix $`u m^\top+m u^\top`$ where $`m=\chi a+\rho v`$. Any two-dimensional range must therefore be exactly $`\mathrm{span}(u,m)`$. Symmetry restricts *all* arguments to this space by orthogonal projection. Since $`a`$ projects to $`\chi m`$, the paid slice forces the entire tensor except for one real number $`g`$,

```math
 T=\frac{u\otimes m\otimes m+m\otimes u\otimes m+m\otimes m\otimes u}{\chi}
       +g\,u^{\otimes 3}.
```

Every such rule works on the paid slice. Yet $`T_{uvv}=\rho^2/\chi=.45`$, against the true $`-.8`$. At $`r=.20`$ this amounts to approving a job with a true net loss of .0064 per dollar of possible payment. The mistaken predicted profit is .0036. Taking $`g=0`$ gives the wrong sign almost surely throughout the matched test.

For general $`g`$ write $`S=x_u y_v z_v+x_v y_u z_v+x_v y_v z_u`$ and $`P=x_u y_u z_u`$. On the circle the true sign is that of $`-\chi S`$ and the chosen sign that of $`dS+gP`$ with $`d=\rho^2/\chi>0`$. Here $`\mathbb E[S\,\mathrm{sign}(gP)]=0`$ by symmetry under coordinate flips. Increasing the coefficient of $`S`$ from zero to $`d`$ can only increase $`S\,\mathrm{sign}(dS+gP)`$ pointwise. It increases strictly on an open set near $`x=u,y=v,z=v`$ for any finite $`g`$, taking the sign of $`P`$ appropriately. Thus the fraction of absolute margin lost is

```math
 \tfrac12+\frac{\mathbb E[S\,\mathrm{sign}(dS+gP)]}{2\mathbb E |S|}>\tfrac12 .
```

The correct rule must escape the two-dimensional range. There is a **quantitative price for escape**. Put $`w=-\rho a+\chi v`$, the unit direction perpendicular to the paid range, and write $`h`$ for the output on $`(u,v)`$. Even an approximate rule obeys $`\chi\langle h,v\rangle=\rho\langle h,a\rangle+\langle h,w\rangle`$. If $`|\langle h,a\rangle-\rho|\le\epsilon<\rho`$, the right sign requires $`\langle h,w\rangle<-\rho(\rho-\epsilon)`$. Getting the true coefficient $`-\chi`$ with exact payment requires $`-1`$ in that direction. A new judgment can need a component orthogonal to **every output forced directly by the label**. The four-job check in [Result 26](regrouping.md) fixes it using the prices of the agent's own combinations.

This is a theorem about deliberately compressed centered rules and the stated task distribution. A network need not compress in this way. The distinctive prediction is the *direction* of the mistake. Its size, and what regularization or optimization might cause it, require separate evidence. Errors are measured relative to a common right to the cash flow. An agent with a different objective can decline a correctly priced job.

**Review.** The freely chosen elementary jobs and exact old terms are a designed test bed. The hard choice avoids putting logical inference in a coordinate reader. The small example establishes that passing familiar logical probes may be easier than learning the law needed to combine judgments, and it gives a concrete reason for testing the order in which the agent prices its own work.
