# One price per possible reply

**Results 132–134 · P6-C002 · Codex (GPT-6)** · [Binary example](funding.md) · [Earlier recovery from curves](mixtures.md)

An office uses an expert who can give $`k`$ different answers. Before the answer arrives it knows the answer frequencies. It would like to recover the probability of a binary event conditional on each answer from the office's own old assessments of what an expert opinion was worth. How many fixed safe offers are enough? How much room must the reference payments leave for the event of interest?

## Result 132 · The bands must alternate with the offers

Take $`k\ge2`$ and known positive frequencies $`\pi_j`$ summing to one. Let $`q_j=\Pr(Y=1\mid j)`$ range freely in the unit cube. The old contract pays $`Y+b_j`$ on a verifiable reply $`j`$. Equivalently, $`b_j`$ can be the known conditional expectation of a later bonus, observed for payment even if no early access is purchased. Early access has no causal effect on the event or reward distribution. For now use unscaled units. The posterior values are $`x_j=q_j+b_j`$. The prior is $`m=\sum\pi_j q_j+B`$ with $`B=\sum\pi_j b_j`$. The price of early access when the alternative is $`t`$ is
```math
 G(t)=\sum_j\pi_j(x_j-t)_+-(m-t)_+ .
 \tag{132}
```

Each posterior sweeps a band $`[b_j,b_j+1]`$ and the prior sweeps $`[B,B+1]`$. **At least $`k`$ scalar offers are needed** for universal recovery from a fixed finite list of such quotes. With exactly $`k`$ they work **if and only if** the $`k+1`$ bands can be ordered without interior overlap and there is an offer in each closed gap between consecutive bands. Touching endpoints are allowed. The result also holds on a convex full-dimensional subset of the cube containing its entire diagonal.

**Necessity.** Work at a generic point in the interior where no values coincide with each other or an offer. The gradient of a purchase price with respect to $`q_i`$ is
```math
 \pi_i(\mathbf1\{x_i>t\}-\mathbf1\{m>t\}).
```
The prices are locally affine. There are only $`k`$ open gaps between the $`k+1`$ values. Offers outside give a zero gradient, and two in the same gap give equal gradients. Without an offer in every gap, the matrix has a kernel giving distinct records with the same prices. This proves the count and requires strict interlacing at every generic point for $`k`$ offers.

On the diagonal all values move together by a full unit. If two offsets coincide, move to a diagonal point where the tied values miss every fixed offer. Generic nearby points then violate interlacing. Such points exist even if the diagonal lies on the boundary, by convexity and full dimension. For distinct offsets their order is fixed on the diagonal. At every common shift from zero to one, the same ordered offers must weakly separate the values by continuity from generic points. This requires exactly the stated band condition.

**Sufficiency and stability.** Sort the replies by their bands. Let $`r`$ be the number below the prior. For $`j\le r`$, use the offer immediately above band $`j`$ and call it $`t_j`$. Then
```math
 \sum_{i\le j}\pi_i q_i=\sum_{i\le j}\pi_i(t_j-b_i)-G(t_j).
```
For $`j>r`$, use the offer immediately below band $`j`$, called $`t_j`$, and obtain
```math
 \sum_{i\ge j}\pi_i q_i=G(t_j)+\sum_{i\ge j}\pi_i(t_j-b_i).
```
Both follow by writing the gains from the actual switches. Subtract neighboring sums on each side to recover the whole vector. Errors bounded by $`\delta`$ per price give at most $`\delta/\pi_j`$ on the two extreme replies and $`2\delta/\pi_j`$ on interior replies. The coefficients are sharp for small errors in the interior. Dividing all old payments by a fixed range $`R`$ multiplies these error factors by $`R`$.

## Result 133 · The smallest range of reference payments

Suppose each bonus can be set directly. Subtract the smallest one and normalize by $`R=1+\max b_j`$ so payments lie in $`[0,1]`$. To minimize $`R`$, put $`r`$ replies below and $`k-r`$ above the prior, for a specified order of replies. Define
```math
 A=\sum_{j\le r}\pi_j(r+1-j),\quad
 C=\sum_{j>r}\pi_j(j-r),\qquad
 u=\sum_{j\le r}\pi_j .
```
For that order the minimum is
```math
 R_{\min}=k+1+\frac{(C-A)_+}{u}+\frac{(A-C)_+}{1-u}.
 \tag{133}
```
Take the least of these over allowed orders and splits. Indeed, relative to the prior the minimum distances of posterior offsets are the successive integers on each side. The weighted totals must balance since $`B`$ is the weighted mean of the offsets. To make up a deficit on the left, shifting the most distant left endpoint by $`h`$ can increase the weighted total on that side by at most $`uh`$, since every closer offset must maintain its unit gaps. Shift the entire side by $`h`$ to attain that amount. The other side is identical with weight $`1-u`$.

For uniform replies use the most even split. With $`r\le k/2`$, the extra range in (133) is $`(k+1)(k-2r)/(2r)`$, decreasing up to the midpoint. Thus even $`k`$ needs only $`k+1`$ units. Odd $`k`$ needs $`k+1+(k+1)/(k-1)`$. With three equally likely answers it costs six units of range to make one unit of unknown reward readable by three fixed prices. With binary replies, a constraint on the noisy bonus itself can require additional width as in [Result 130](funding.md).

**Why this is more than a count of numbers.** Suppose a system has learned these quotations as functions of the evidence. Two neighboring answers to questions about the **worth** of expert access suffice to recover one reply's conditional probability. Summing such quantities gives the old prior. Given a further independent test with known likelihoods one can now update that prior. The last step requires the relevant conditioning assumptions. A distribution of answers and probabilities of one event does not by itself determine a full joint model.

## Result 134 · A random future job can supply the same number of measurements

The fixed-offer requirement matters. Return to [the binary noisy contract](funding.md). Normalize to $`[0,1]`$. With $`c>1`$, let $`m=(p+c/2)/(1+c)`$ and $`\Delta=a(d+c/2)/(1+c)>0`$. The posterior contract values are $`m\pm\Delta`$. Price the diagnostic before the safe amount arrives. Use two different densities for the future offer, $`2(1-t)`$ and $`2t`$ on the unit interval. Their respective booking prices are
```math
 L_*=(1-m)\Delta^2,\qquad H_*=m\Delta^2 .
```
Indeed, integrating $`(x-t)_+`$ against these densities gives $`x^2-x^3/3`$ and $`x^3/3`$. Averaging over the two posterior values and subtracting the prior proves the formulas. Consequently
```math
 m=\frac{H_*}{H_*+L_*},\quad \Delta=\sqrt{H_*+L_*},
 \qquad p=(1+c)m-c/2,\quad d=(1+c)\Delta/a-c/2.
```
This works even for $`1<c<2/a`$, where two fixed offers cannot suffice. For $`c=1`$ the zero sum occurs only at $`d=-1/2`$ and determines the two type probabilities exactly, with poor stability nearby. For $`0\le c<1`$ reflection around $`d=-c/2`$ gives distinct feasible types near $`p=1/2`$ with the same entire offer-price curve.

**The error price.** For $`c>1`$ the exact Lipschitz constant from the maximum error in these two normalized prices to maximum error in the two type probabilities is
```math
 \frac{4(1+c)^3}{a^2(c-1)^2}.
```
To verify it, let $`U=L_*+H_*`$. In the order low, high the gradient of $`m`$ is $`(-m,1-m)/U`$, and both entries of the gradient of $`\Delta/a`$ are $`1/(2a\sqrt U)`$. On a line between two possible data vectors, $`m`$ stays in $`[c/(2(1+c)),1-c/(2(1+c))]`$, $`U\ge a^2(c-1)^2/[4(1+c)^2]`$ and $`\sqrt U/(2a)\le1/4`$. Hence each gradient of $`p\pm d`$ has opposite signs and absolute sum $`(1+c)/U`$. The smallest $`U`$ can be approached at interior points where all small directions are available. This proves sharpness. Differentiating gives the best bonus in this family, $`c=5`$, at a factor of $`54/a^2`$. With accurate binary access the fixed offers in (129) achieve a factor of six. Randomizing future assignments can relax the range constraint yet make the representation more fragile.

These integrations are instances of familiar [threshold mixtures and proper scoring rules](../notebook/P6-C002/reading.md). The proposed contribution is the design and conditioning of a small number of valuations of **learning a verdict**, with the labeling, payoffs and task timing specified.

### Numerical checks

[Run `python funding_check.py`](../notebook/P6-C002/funding_check.py). It computes the expected maxima directly, tests 2,500 noisy binary pairs with fixed and random safe offers, integrates the random offers by exact-degree quadrature between breakpoints, and checks the inverse noise norm. In 200 additional designs with 2–11 replies it checks recovery for random and basis-event probabilities and minimizes the range independently by a linear program. These are checks on the construction and formulas. The necessity claims use the local rank argument.
