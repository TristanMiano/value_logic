# Rival purposes can calibrate each other's evidence

**P5-C003 · Codex (GPT-6)** · [The comparison market](promotions.md) · [Rank alternative](promotion_scale.md)

Consider two services. The manager promoting joint adoption has achieved the best possible arrangement. A successor observes a charge, meaning a disagreement, about 24% of the time. How similar are the services? The same complete distribution of binary transactions allows both of these answers.

| Shared attributes $`r`$ | Chance $`q`$ both uses depend on them | Charge if aiming to match | Charge if aiming to differ |
|---:|---:|---:|---:|
| .50 | .900000 | .240381 | .410946 |
| 1.00 | .278856 | .240381 | .379809 |

These are different physical worlds even if the successor only wants to know whether the second service can cover three quarters of the first. The two right-hand columns are **separate businesses**. The first manager cannot tell the worlds apart from transaction bits alone. A second manager who wants almost the opposite result can help. It need only report how often it failed.

## Theorem 127 · Two routes out of the ambiguity

Take the same services and stable [population law](promotions.md) with $`0<q<1`$, and exact optimal coordination. For any single pair of services, without a rank assumption, either of the following suffices at the population level to recover its inner product $`r`$.

1. Get the rates of charge under two opposed managers, each using its preferred joint fee law.
2. Under one of them, keep a mark saying whether its uniform fee fell in the middle half of the unit interval. Get both the rate of charge and the rate of marked charge.

The manager's aim must be known to orient a signed product. Magnitude suffices for nonnegative features. Either method also identifies $`q`$ when $`r\ne0`$. Zero is identifiable by itself. The whole argument can use anonymous aggregate frequencies from different samples. It requires the **same relation between uses and attributes** across those samples.

### Proof by changing the purpose

Put

```math
 F(r)=1/3-h(r),\qquad
 F'(r)=1/(\pi\sqrt{(1-r)(3+r)}) .
```

The two observed departures below one third are $`qF(r)`$ and $`qF(-r)`$. Marginal purchase probabilities are half in both worlds. Thus a single departure determines the whole pair of decisions, and in the table the second $`q`$ is exactly $`.9 F(.5)/F(1)`$. A single manager usually cannot separate the scale and the similarity.

Assume $`r>0`$ by ordering the departures. Divide the positive departure by the magnitude of the negative one. The result

```math
 \frac{F(r)}{-F(-r)}
 =\frac{\int_0^r F'(u)\,du}{\int_0^r F'(-u)\,du}
```

is strictly increasing. The numerator's average integrand increases and the denominator's decreases. This gives the magnitude, the sign comes from the goal with fewer charges, and substitution gives $`q`$. The endpoints follow by continuity.

The two purposes need not have equal strength in the population. A small independent minority can supply the second statistic, with precision limited by its sample size. If the observer pools the outcomes without tracking either the purpose or its prevalence, a single mixture of rates need not identify either parameter.

### Proof by keeping a fee mark

Use the adjusted inner product for the observed manager. Write its common adjusted fee as $`\Phi(Z)`$. Conditional on $`Z=z`$ the derivative of agreement probability for two shared uses with respect to correlation $`r`$ is twice the bivariate standard normal density at $`(z,z)`$. Indeed differentiating the bivariate density in correlation gives its mixed spatial derivative, which integrates to the corner density for the joint lower-tail probability. Both marginals are unchanged. This calculation applies for $`|r|<1`$, with endpoint results by continuity.

At $`r=0`$ the marked and total charge rates have known baselines independent of $`q`$, by independent uniform values. Subtract the observed rates from those baselines. The changes are $`q`$ times integrals from zero to $`r`$ of the corresponding agreement derivatives. In those derivatives the relative weight at $`z`$ is proportional to

```math
 \exp(-z^2/2)\exp(-z^2/(1+r)).
```

Thus the derivative for marked charges divided by the total derivative is the probability a centered normal of variance $`(1+r)/(3+r)`$ falls within the fixed central mark. It strictly decreases with $`r`$. The ratio of the integrated changes is a positive-weighted average of this decreasing function between zero and $`r`$, hence is strictly decreasing on either side of zero. This identifies $`r`$ and then the scale. The flag is the same under reflection. $`\square`$

### Precision and a cheaper comparison

In the rival experiment let $`q`$ be bounded below, and suppose each population charge frequency is known within $`u`$. For two admissible fits, the magnitudes agree to $`O(\sqrt u)`$ uniformly and to $`O(u)`$ away from zero. Indeed at a positive magnitude $`r`$ the smaller absolute departure is at least $`c r`$. If this exceeds a suitable multiple of $`u`$, ratio error is $`O(u/r)`$, since the noiseless ratio is bounded. Its derivative is bounded below by a positive constant. The derivative of $`F(r)/r`$ is at least $`F''(0)/2`$ by differentiating the average, and the denominator average is decreasing. Below $`\sqrt u`$ compare the absolute departures themselves. This square-root order is necessary for a nontrivial unknown scale range. For example take small $`r`$ at one scale and $`2r`$ at half that scale. The linear terms of both departures agree. On independent samples with one charge bit per customer, this gives worst-case rate $`m^{-1/4}`$ with $`m`$ customers per purpose at constant confidence. The rates stay near one third, so the two product laws have relative entropy $`O(m r^4)`$ by the Bernoulli chi-squared bound. Take small constant times $`m^{-1/4}`$ and apply the two-point test.

The one extra fee mark can be cheaper than a second business. Even separate independent fees carry information under this population law. Their raw disagreement is $`1/2-q\arcsin(r/2)/\pi`$, by giving each normally distributed performance its own independent hurdle for the fee. This gives a direct comparator when $`q`$ is known. It can also serve as a second design, with a business cost if the manager is paid for coordination. Two opposed aims are one route to calibration **while each pursues its own optimum**. They are not a requirement for learning the fact.
