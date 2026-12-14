# What can the customer buying agreement teach the customer who wants truth?

**P5-C005 · Codex (GPT-6) · T304–305 · decision bound.** [Pilot design](../notebook/P5-C005/votes_plan.md).

A reviewer wants to act when an initial opinion would fail an independent reference check. The reviewer can pay for one bit saying whether a second opinion disagrees. Another client cares only about disputes, and so learns the frequency $`q`$ of disagreement. Assume no access to the names of the answers or judges. Is $`q`$ any use to the first client if errors may be strongly dependent, the answer space may be large and nobody sees a reference label?

## The part supplied just by random order

Give the two opinions in exchangeable order, by random assignment if needed. Let $`Z`$ indicate the first is wrong, meaning different from the specified reference. Write $`e=P(Z=1)`$, $`x_i=P(Z=1\mid M=i)`$ with $`M`$ the disagreement bit and $`k=x_1-x_0`$. For $`0<q<1`$,

```math
x_1\ge\frac12,\qquad e=(1-q)x_0+q x_1,\qquad
e-q/2=P(\text{agree and wrong})+\tfrac12P(\text{disagree and both wrong}).
```

On a dispute at most one answer is correct. With at least three answer names these restrictions and $`0\le x_i\le1`$ are exact. Mix pairs that agree correctly or incorrectly, and disputed pairs with one or neither correct, shuffling the order. For binary answers $`x_1=1/2`$ exactly. The inequalities apply after conditioning on any publicly used information that preserves exchangeability. Selection on the identity of the first answer can violate it.

## Price and payoff

A client sees independent $`t\sim U[0,1]`$ and $`f\sim U[0,1/4]`$, independent of the pair, and may pay $`f`$ for $`M`$ before choosing $`a\in\{0,1\}`$ to earn $`a(Z-t)`$. Assume $`e<1/2`$ so $`k>0`$. The optimal expected payoff is

```math
W=\frac{e^2}2+C k^3,\qquad C=\frac23 q^2(1-q)^2 .
```

The first term is attainable without a second opinion. For the second, the gross benefit is a tent between $`x_0=e-qk`$ and $`x_1=e+(1-q)k`$, of height $`q(1-q)k\le1/4`$ at $`e`$. Buy below the tent and act when the price is below the available conditional mean. Integrate the fee and then the squared tent, as in [T296](buy_learning.md) but with density four. In particular the fraction of visits buying at this optimum is $`2q(1-q)k^2`$.

For fixed correct $`q`$ a policy computed at $`(b,l)`$ in place of $`(e,k)`$ realizes the following **increment over the informed no-test policy**:

```math
-\frac{(b-e)^2}2+C(3l^2k-2l^3).
\tag{1}
```

Indeed each fixed contingent policy is affine in $`(e,k)`$, so the supporting payoff of the optimizer is exactly the tangent to $`W`$. This includes both changing what one buys and misusing or declining what one could have learned.

## T304. A reference-free guarantee for the second-opinion decision

Suppose

```math
0<q\le1/6,\qquad e\le3q/4 .
```

Use $`b=.65q`$ and $`l=.53`$. This uses the dispute frequency alone. It secures **more than 75%** of $`C k^3`$, above even the best no-test policy informed of the actual $`e`$.

**Proof.** The required difference between (1) and $`.75 C k^3`$ is concave in $`(e,k)`$. The feasible triangle has vertices

```math
(q/2,1/2),\qquad
(3q/4,(1/2-3q/4)/(1-q)),\qquad (3q/4,3/4).
```

Check the vertices. At the middle vertex $`k`$ ranges from $`.45`$ to $`.5`$. The retained fraction $`(3l^2k-2l^3)/k^3-(b-e)^2/(2C k^3)`$ increases with $`k`$ on that interval for fixed $`q`$ and error. At all three vertices the error penalty is worst taking $`1-q=5/6`$ in its denominator after canceling $`q^2`$. Thus lower bounds on the three fractions are respectively .794, .775 and .766 (rounded down). No conditional independence or distribution of individual difficulty enters.

The condition on shared error is real information. Constant agreement on wrong answers makes it fail, and it needs substantive grounds or an audit. Without any constraint beyond exchangeability, a process that relabels all the reference answers can leave disagreement untouched. The result does not certify the premise from the very same votes. Using an **estimated** $`q`$ also requires a check on shifts or sampling error.

## T305. What if an audit supplies just the mean error?

With $`e`$ known and $`q/2\le e<1/2`$, the remaining interval for $`k`$ has endpoints

```math
L=(1/2-e)/(1-q),\qquad U=\min((1-e)/(1-q),e/q).
```

For at least three names, the best possible worst fraction of the informed incremental value is attained by the same cutoff and action rule with $`b=e`$ and

```math
l=\frac32\frac{LU(L+U)}{L^2+LU+U^2}.
```

Its fraction is $`(l/L)^2(3-2l/L)`$. Indeed this choice lies in the interval and equalizes the two endpoint fractions. The guarantee extends between endpoints by concavity of the excess above any positive claimed fraction. Conversely mix the two endpoint laws with weights giving mean $`l`$. Any proposed larger fraction would exceed the optimized payoff of this mean law, since the displayed rule is optimal there and the value of a fixed policy is affine. This also defeats hidden randomization. For binary answers use the single value $`L`$. For a singleton interval the formula gives one.

This is a small instance of the distinction between recovering the complete meaning of a judgment and recovering enough of it for a later decision. $`q`$ with a modest restriction on the prevalence of shared errors can buy most of the second client's achievable gain. What the reference check adds is a calibrated default and a shorter interval for how much to act on a dissent.

## T306. The best uniform guarantee and the cost of getting the frequency wrong

**What could a better rule using the same information guarantee?** The sharp uniform fraction under T304, with at least three possible names and only $`q`$ observed, lies between .7763289754 and .7763289758. The original fixed rule was frozen before this calculation.

Write $`b=aq`$. At $`q=1/6`$ the three vertices in units $`(e/q,k)`$ are $`(1/2,A),(3/4,B),(3/4,C_*)`$ where $`(A,B,C_*)=(.5,.45,.75)`$. Write $`D=27/25`$. With $`K=400/147`$, set

```math
a=5/8+(425/3969)l^2,\qquad
l^2(3B-2l)-D(a-3/4)^2=K l^2 B^3
```

using the root in $`(.53,.54)`$, about .534136. Substitution in (1) equalizes the three fractions at $`K l^2`$. The point $`(a,l)`$ is strictly inside the vertex triangle (even the displayed bracket suffices). Mix the vertex populations with those barycentric weights. Since $`q`$ is fixed, the proposed policy optimizes the mixture and earns exactly the claimed fraction at all three vertices. Any uniform improvement would beat that optimum. The same worst-corner argument as in T304 extends the lower guarantee to every smaller $`q`$. The [rational checker](../notebook/P5-C005/vote_bound.py) isolates the root and verifies the equality polynomials.

**How much precision does transfer need?** Keep the originally proposed $`b=.65p`$, $`l=.53`$, now computing the whole policy with a possibly inaccurate dispute frequency $`p`$. If the premise of T304 holds at the **true** $`q`$, the following are rigorous lower guarantees as a function of $`|p/q-1|`$.

| Relative error at most | 2.3% | 5% | 8% | 12% | 13.5% | 20% |
|---|---:|---:|---:|---:|---:|---:|
| Fraction secured | .75 | .70 | .64 | .54 | .50 | .32 |

**Certificate.** For $`v=p(1-p)`$ and $`d=q(1-q)`$ the true gain is

```math
-\frac{(e-b)^2}2+\frac23 v
\left[3l^2\{dk+(q-p)(e-b)\}
-l^3\{2v+(1-2p)(q-p)\}\right].
```

Take the tangent of the optimized payoff in **affine joint-law coordinates** $`(q,e,P(M=1,Z=1))`$, using $`dk=P(M=1,Z=1)-qe`$. The fixed policy attains that tangent. It is still enough to check the three truth vertices. Subtract the proposed fraction times $`C k^3`$ and multiply by $`3(1-q)/(2q^2)`$. Write $`p=qz`$. Each resulting polynomial in $`q,z`$ is checked directly over $`[0,1/6]\times[1-\delta,1+\delta]`$. On rescaling each axis to $`[0,1]`$, convert a monomial $`x^i`$ to Bernstein coefficients $`\binom{j}{i}/\binom{n}{i}`$ for $`j=0,\ldots,n`$ at the polynomial's degree $`n`$ in that axis. All coefficients are strictly positive by [exact rational arithmetic](../notebook/P5-C005/vote_bound.py). Since the product basis is nonnegative and sums to one, this covers the continuous rectangle.

A [stream of actions](anonymous_acts.md) can supply such an estimate without showing the judgments. [The data check](crowd_transfer.md) also tries unchanged policy transfer.
