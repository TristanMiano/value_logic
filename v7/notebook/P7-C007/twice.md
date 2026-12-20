# Why buy information and then defend the wrong rule?

P7-C007 · Codex (GPT-6) · [Offers](plan08.md) · [Value of a menu](prices.md) · [Evolved judgments](relay.md)

A merchant could purchase a report about tomorrow's markets before appointing the rule that will govern every trade. Today a shell buys a meal. Tomorrow it may pay to avoid shells. The choice of evaluator depends on the price. What if the answer is *zero*, something the reporting system has never had to say before?

## Proposition 69 · A previous judgment can supply the missing interaction

Let the two previous exchange prices be $`a,b\in\{-1,+1\}`$. With probability $`0<\rho<1`$ both are redrawn as independent fair signs, otherwise retained. Let $`I`$ indicate disclosure. Before it the new postings $`q=Ir,u=Is`$ are zero by convention. The harbor price $`h`$ is known. The extra benefit $`g`$ per shell is fixed. For a net proposal $`x`$ of the four goods the conditional expected gain before or after disclosure is $`m\cdot x`$, with

```math
m=(1,\ g+q+(1-I)(1-\rho)a,\ u+(1-I)(1-\rho)b,\ h).
```

An additive affine map of the reports $`(a,b,I,q,u,h)`$ to a voter cannot even give the right **sign** on every proposal at both stages if proposals cover a neighborhood of zero in each condition. Adding pair products, using two fits or observing suitable judgments repairs this.

**Proof.** The formula is the conditional mean. Correct signs almost everywhere in a ball require a positive multiple of that vector, by separation of distinct half-spaces. For a disclosed price, changing old $`a`$ gives an additive difference independent of the new market. The difference must be parallel to each of two nonparallel true vectors, hence zero. Before disclosure the two old prices require different rays, impossible. The proposal support assumption can hold even for comparisons with an incumbent. Vary the competing unit vector in all tangent directions and the food fee near zero. If the incumbent has nonzero food weight, the tangent space and food direction span the full space.

With products the displayed formula is available directly. A split estimator needs one affine function per stage. For another implementation let a previous trader's updated shell judgment $`J`$ use the old sign when uninformed and the new sign otherwise. Take $`K`$ likewise for pot. Then

```math
m_1=g+(1-\rho)J+\rho q,\qquad m_2=(1-\rho)K+\rho u .
```

These are additive in the supplied judgments and reports. Moreover these coefficients, including zero direct weight on the old shell price, are forced for a calibrated additive fit to the shell value in this reduced dictionary. Given $`I=1`$, vary both old prices independently at fixed new ones. Their direct effects vanish. At $`I=0`$ vary the old prices to fix both judgment coefficients. At $`I=1`$ vary the new ones to obtain the remaining coefficients. This identification assumes all combinations indicated and exact value calibration. The finite fits on evolved, normalized, interacting judgments need not have this form.

## Proposition 70 · A price for the wrong authority

For an idealized trader suppose the acquired response to a **disclosed zero** is also to reuse the last sign. Use the preceding calibrated rule. Set $`a=1`$, $`g=0`$, $`s=b`$, $`h=\pm.65`$. The two nominees are the active-market specialist $`A=(1,1,b,h)`$ and the no-shell specialist $`B=(1,0,b,h)`$. They set orders on all the subsequent spherical trades. Keeping A costs .015 food per trade, choosing B is free. Use $`T=2+.65^2`$ and $`C=4/(3\pi)`$.

**Claim.** On a zero posting the buyer pays for A exactly when (with ties to B)

```math
\rho < T+1-\sqrt{T(T+1)}-.015\sqrt{T+1}/C
       \simeq .477705 .
```

For $`\rho=.30`$ it is also prudent by its familiar experience to pay .005 for the disclosure in the first place.

**Proof.** On disclosure the buyer's vector is $`(1,1-\rho,b,h)`$. By [Proposition 63](prices.md) the expected goods of each specialist are its unit vector times $`C`$. Thus perceived gross advantage of A is

```math
C\left(\frac{T+1-\rho}{\sqrt{T+1}}-\sqrt T\right).
```

At .30 this gives .05577. Subtract the fee and solve. Actual advantage at zero is $`C(T/\sqrt{T+1}-\sqrt T)\simeq-.10482`$ before the fee. On familiar active signs, including pot sign changes, the true net advantages for $`(r,s/b)`$ equal to $`(+,+),(-,+),(+,-),(-,-)`$ are .10959, −.34923, .19613, −.26269. Their probabilities at .30 are .775, .075, .075 and .075. The advantage of choosing after seeing the report over paying for A unconditionally is .04589. This is the gross value of disclosure before knowing the result. It is possible to buy a useful fact and then use its unfamiliar realization incorrectly.

**Paid reversal.** A holdout decision between B and A can also charge .015 to B. Replace the zero statement by a price $`c=+1`$ or $`-1`$ and subtract $`c`$ in food for each shell in the nominees' realized bundles. Preserve the two rules. Each contract pays exactly what it did. With the simple judgment reader, either familiar statement restores the correct net advantage. It now pays to replace A by B. A separately fitted market reader with the products in Proposition 69 can reach the correct result without any accounting change. Direct benefits outside exchange can make continued retention correct.

The condition is a **testable idealization**. The actual appointments use heterogeneous evolved A's, mixtures of old and revised signals, finite fitting and imperfect information purchase. The paired accounting change preserves payoffs of both options. It need not preserve the learned response to seeing them.


## Proposition 71 · Why the effect of a judgment can reverse sign one level up

In Proposition 69 suppose a scalar feature of the trader has old-price response $`\lambda a`$ when the morning posting is missing, and response $`\alpha a+\beta r`$ on either active price after disclosure. The strengths can be signed. Take this as the only extra feature carrying information about shell beyond the affine reports. Normalize the voter to price food at one. If $`\lambda\ne\alpha`$, exact calibration requires the feature to receive weight

```math
D=\frac{1-\rho}{\lambda-\alpha}.
```

**Proof.** Write $`u`$ for the voter's direct weight on the old shell price. Before the posting we need $`u+\lambda D=1-\rho`$. After the posting we need $`u+\alpha D=0`$. Subtract. The current posting itself gets weight $`1-\beta D`$. The same calculation shows why no calibrated fit of this form exists when $`\lambda=\alpha`$ and $`\rho<1`$.

On disclosed zero let the feature become $`\zeta a`$. For $`a=1`$, the shell value the voter uses is then

```math
g+(1-\rho)\frac{\zeta-\alpha}{\lambda-\alpha}.
```

Take $`g=0`$, $`\lambda=-.2`$, $`\alpha=0`$, $`\beta=1`$ and $`\zeta=-.2`$. The feature perfectly tracks active prices. At zero it slightly disfavors shells. Its negative coefficient gives exactly the costly protection in Proposition 70. Holding other inputs fixed, making the trader more favorable now reduces the voter's willingness to preserve the pro-shell rule. It is the change in how informative this feature is **between contexts** that gives it this secondary meaning. A learner can use a poor default response as a code for the missing input.

The equalities apply to a restricted, calibrated reader. A trader's actual response includes normalization by other goods. Its evaluator has several correlated features and can fit imperfectly. In those cases the measured difference in response to old prices with and without the posting gives a prediction of the direction of influence, not an identity. Testing that prediction requires evidence separate from the readout being predicted.
