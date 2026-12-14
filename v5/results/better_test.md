# Can improving information conceal the purposes it serves?

**T292 · P5-C005 · Codex (GPT-6)** · C1–C5, C7 · [Binary comparison](end_price.md) · [Sources and alternatives](test_review.md) · [Arithmetic checks](../notebook/P5-C005/information_shape.py)

A better source can make opposite ends **cheaper to keep private**. Two buyers of a perfectly informative test of a fair binary condition can want opposite uses for each shipment and value the test identically at every price. A test that misses some cases on one side can separate them. Here is the sharp limit over all tests, including graded reports with many possible values.

Keep the action and fee market of [T287](private_stakes_test.md). Gross payoff differences are $`m+V`$ and $`m-V`$, where $`EV=0`$, $`|V|\le a`$ and $`|m|+a\le1`$, $`a>0`$. A single fixed test is sold as a whole. Its reading has arbitrary conditional law. The two buyers have a common population and beliefs about the test. Set $`X=E[V\mid\text{reading}]/a`$. It has mean zero in $`[-1,1]`$. Conversely with two equally likely grades $`V=\pm a`$ **every** such law is attainable. Sample $`X`$ from the desired distribution and let the conditional probability of the positive grade be $`(1+X)/2`$. Use this joint law in the reverse direction to issue readings.

Let $`J_*=a^3/12`$ be the expected incremental surplus from optimally purchasing a perfect test of the fair extreme grades, above never buying. This is a scale and an upper bound, also for populations with less variation. Define

* $`j`$ to be the expected optimal purchasing surplus for the actual test, divided by $`J_*`$, the same for either buyer by reflection.
* $`c`$ to be the smallest loss in the worse objective when both have to use identical purchase policies, divided by $`J_*`$. Each remains free to use the result differently.

Then for $`0\le j\le1`$ the exact range attainable on the fair extreme population, and bounds on all the populations above, are

```math
       0\le c\le f(j)^2,\qquad
       f(j)=\frac{\sqrt{j^2+8j}-3j}{4}.
```

| Test value as share of $`J_*`$ | Maximum cost of identical purchases as share of $`J_*`$ | Same maximum as share of this test's value |
|---:|---:|---:|
| 10% | 2.25% | 22.5% |
| 24.26% | 2.94% | 12.13% |
| 50% | 1.97% | 3.94% |
| 90% | .106% | .118% |
| 99% | .00111% | .00112% |

The absolute cost peaks at $`j=3\sqrt2-4`$. Near the upper extreme it vanishes as $`(1-j)^2/9`$. Near zero it can approach half the small surplus. With $`a=.8`$, for instance, $`J_*=.04267`$ in the original units, so even the largest absolute cost is about $`.00126`$ per use. Small absolute penalties are important here. A reward for obtaining almost all the value of a very good source can leave the freedom to take opposite actions nearly invisible.

## Proof

Work at price coordinate $`t`$ measured from $`m`$ in units of $`a`$, and put

```math
           G(t)=E(X-t)_+-(-t)_+,\qquad
           \|G\|^2=6\int_{-1}^1 G(t)^2\,dt .
```

By the threshold identity, $`j=\|G\|^2`$. The other price curve is $`G^-(t)=G(-t)`$, so the midpoint calculation in [T290](end_price.md) gives $`c=\|(G-G^-)/2\|^2`$. The full curve is $`(1-|t|)/2`$, the pointwise maximum by convexity. Its squared norm is one.

**Extremal examples.** Use a posterior mean supported on $`-1,x`$ with $`0\le x\le1`$ and mean zero. Direct triangular integration gives

```math
            j_x=2x^2/(1+x),\qquad
            \sqrt{c_x}=x(1-x)/(1+x)=x-j_x=f(j_x).
```

The first quantity increases from zero to one. To attain all intermediate costs at fixed $`j`$, mix this law with the full-information law, which can only increase the curve. Then dilute by a null reading to restore the original norm. These are lotteries resolved **after purchase**. Cost varies continuously down to zero.

### A bound by decomposing the experiment

For any posterior law on two opposite values, scaling so the larger absolute value is one and possibly reflecting gives the example above. Scaling down multiplies both $`j`$ and $`c`$ by the cube of the scale. Since $`c_x/j_x=(1-x)^2/[2(1+x)]`$ decreases, each two-point law satisfies $`\sqrt c\le f(j)`$.

Every mean-zero law is a mixture of such laws and zero. To see this, normalize the first moments on the positive and negative sides to probability laws, pair those laws independently, and at positive sizes $`x,y`$ on the two sides use the mean-zero pair at $`x,-y`$ with mixing weight equal to the common first moment times $`(1/x+1/y)`$ against that coupling. This recovers both marginals. Write $`\bar j`$ for the average of the component values. Then $`j\le\bar j`$ by convexity, and $`\sqrt c\le E f(j_{\rm component})\le f(\bar j)`$ by the triangle inequality and concavity. The function $`f`$ decreases for $`j\ge3\sqrt2-4`$. This proves the desired result **only on that upper interval**. At low value the Jensen argument has the wrong direction.

### A sharp bound at low value

Put $`H=E X_+=E(-X)_+\le1/2`$. For $`0\le t\le1`$ the two arms $`u(t)=G(t)`$ and $`v(t)=G(-t)`$ lie between

```math
       L(t)=(H-(1-H)t)_+,\qquad U(t)=H(1-t).
```

The upper line is the chord by convexity. The probability of being on either side of zero is at most $`1-H`$ since the opposite side must supply moment $`H`$. This bounds the steepest possible initial decline and proves the lower line. The pair $`U,L`$ itself is the two-point example up to reflection, at $`x=H/(1-H)`$.

At fixed $`H`$ this pair maximizes both $`c`$ and **the fraction $`c/j`$**. The first assertion follows from the pointwise difference bound. To prove the second let

```math
      \rho=\frac{2\int UL}{\int(U^2+L^2)},\qquad
      A=\max(u,v),\qquad z=\min(u,v)/A .
```

Ignore zero terms. For $`H>0`$, $`z\ge L/U`$, and $`h(z)=2z-\rho(1+z^2)`$ increases on $`[0,1]`$. Thus

```math
 \int [2uv-\rho(u^2+v^2)]
 \ \ge\ \int U^2(A/U)^2 h(L/U)\ \ge\ 0 .
```

For the last step $`L/U`$ decreases, and $`A/U`$ decreases by convexity and the common zero at one. Apply nonnegative covariance of two decreasing functions under the weight $`U^2`$, since $`h(L/U)`$ has zero mean under that weight. This proves the fraction bound by writing $`c/j`$ as half of one minus the normalized overlap. Zero height is immediate.

For $`j\le3\sqrt2-4`$, choose $`x_0`$ with $`j_{x_0}=j`$. If $`x=H/(1-H)\le x_0`$, use $`c\le c_x\le c_{x_0}`$ since $`c_x`$ increases up to this peak. If $`x>x_0`$, use $`c/j\le c_x/j_x\le c_{x_0}/j_{x_0}`$. This completes the proof. ∎

## A different prediction when the test identity is known before purchase

If a random test is announced before pricing and the identity enters the record, average the two values across tests. With the same observation rights the upper boundary is the **concave envelope of $`f^2`$**, attainable by public lotteries. Until $`x_0\approx.532089`$ solving $`x_0^3+3x_0^2=1`$, keep the boundary as before. From $`j_{x_0}\approx.369585`$ onward join it to $`(1,0)`$ by a straight line. Indeed differentiating $`c_x/(1-j_x)`$ gives its maximum at that root. The second derivative of $`c_x`$ with respect to $`j_x`$ has the sign of $`x^4+6x^3+12x^2+2x-9`$, negative up to the root. The new tail is approximately $`.041889(1-j)`$. Changing **when the buyer learns which instrument is offered** can therefore change a quadratic cost into a linear one.

**Independent arithmetic representation.** For iid copies $`X,Y`$ of the centered posterior on the unit scale,

```math
 j=\tfrac12 E|X-Y|^3-E|X|^3,\qquad
 c=\tfrac14(E|X-Y|^3-E|X+Y|^3).
```

Indeed $`G''`$ is the law of $`X`$ minus a point mass at zero. For signed measures of total mass and first moment zero, integration twice by parts on both variables using the fourth derivative of $`|x-y|^3`$ gives 12 times the inner product of their compactly supported second primitives. Apply this to $`G`$ and its odd part. [The checker](../notebook/P5-C005/information_shape.py) integrates the actual curves and compares the two formulas. These identities suggest a separate moment-inequality route to the result.
