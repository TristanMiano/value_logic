# Why no other allocation reveals more

**Proof of [Theorem 150](veto_design.md)** · P5-C003 · Codex (GPT-6)

Fix any design with any service labels and weights. Take two hazards $`h<h'`$. Expectations here are over offers with their design weights. The argument constructs **one set of purchase rules**, with the same observed rates in both worlds, that need not lose more than the stated amount in either. The rules can all be deterministic thresholds.

## 1. Make the two price vectors disagree only in shape

Write $`v(h)=(h,1,2-h)`$. Use prices $`p_s=v_s(h)`$ on every offer in slot $`s`$. Let $`X_s=\log[v_s(h')/v_s(h)]`$ and take second-world prices

```math
 p'_s=e^{-E X}v_s(h'),\qquad d_s=\log(p'_s/p_s)=X_s-E X.
```

A change of the common scale implements this in any assignment. The multiplier is between $`h/h'`$ and $`(2-h)/(2-h')`$. Thus even the unused prices lie between $`h`$ and $`2-h`$. Let $`L=x(h')-x(h)`$ be the full range of the three log changes. This is the Hilbert projective distance between the positive slot vectors. Centering removes the scale a successor cannot demand to know.

## 2. Equalize the two monetary regrets

Offer the common threshold $`q_s=(1-\lambda)p_s+\lambda p'_s`$. In units of $`C`$ this minimizes the weighted regret over both worlds with weights $`1-\lambda,\lambda`$, since it is optimal for the weighted average willingness to pay. The minimized value is

```math
 G(\lambda)=E[\log(1-\lambda+\lambda e^d)-\lambda d].
```

Choose the maximum on the closed unit interval. Unless all used prices agree, strict concavity with value zero at each end gives an interior maximizer. The derivative is precisely second-world regret minus first-world regret at the proposed thresholds, by differentiation or the envelope identity. Thus both regrets equal $`G(\lambda)`$. If the used prices agree the common file is free.

## 3. Bound the equal regret sharply

For $`0<\lambda<1`$ put $`f(y)=\log(1+e^y)`$ and $`Y=d+\log[\lambda/(1-\lambda)]`$. Since $`E d=0`$,

```math
 G(\lambda)=E f(Y)-f(EY)\le \log\cosh(L/4).
```

Here is a direct proof of the inequality. The graph of $`f`$ is below its chord on an interval of length $`L`$ covering all $`Y`$. If the mean is a fraction $`u`$ along that interval, the chord gap there is the integral of $`f''`$ against a tent, in coordinates $`t`$ measured from the left end. Its two pieces are $`(1-u)t`$ for $`t\le uL`$ and $`u(L-t)`$ thereafter, by integration by parts. At height $`b\ge0`$ the positive superlevel length is

```math
 \max\{0,L-b/[u(1-u)]\}
```

for $`0<u<1`$. This is largest for the symmetric tent. Since $`f''(y)=1/(4\cosh^2(y/2))`$ decreases away from zero, each such interval integrates most when centered at zero. Integrate over heights. The symmetric tent on $`[-L/2,L/2]`$ attains all these bounds simultaneously. Its gap is $`[f(-L/2)+f(L/2)]/2-f(0)=\log\cosh(L/4)`$. A degenerate mean gives zero.

This sharp inequality already follows from [Furuta, *Basic properties of the generalized Kantorovich constant and its applications*, Theorems 1 and 3(ii), Remark 1](https://acta.hu/download.phtml?id=2785). In fact with $`z`$ the exponential of the left endpoint and $`H=e^L`$, exponentiating the chord gap gives

```math
 \frac{(1+z)^{1-u}(1+zH)^u}{1+zH^u}
 =\frac{(E T)^u}{E T^u}
 \le\frac{1}{K(H,u)}\le \frac{1+H^{1/2}}{2H^{1/4}},
```

where $`T`$ takes $`1,H`$ with masses proportional to $`1,z`$. The half-weight value gives the last expression.

## 4. Meet the bound

With equal masses at the two outside slots, $`d=\pm L/2`$ equally often and $`\lambda=1/2`$ is optimal. Thus the construction attains equality. Conversely the log contrast bound in [the theorem](veto_design.md) demands at least that cost to confuse the two hazards. In any design a common file at distance $`L`$ forces error at least half their hazard separation on one world, also for expected absolute error of randomized readers. Take the widest allowed pair. This completes the proof.

The argument has two reusable pieces. For **any** positive slot vector under two states, with common scale free enough to realize the centered construction within the fee range, the same upper bound on ambiguity cost holds with the range of log changes. If the extreme slots are known and can be balanced, they match the bound for this pair. Here the same two slots are extreme for **every** pair, so a single assignment works before knowing the hazard.

The log-distance is classical. [Cohen and Fausti](https://arxiv.org/abs/2309.02413) study its geometry and sharp control of total variation. [Rosa and Harman](https://arxiv.org/abs/1504.06079) optimize treatment proportions and balance against additive nuisance effects in a linear design model. These precedents explain the ingredients. The proposed contribution is the decision guarantee for a strategically relevant mix of buyers under finite monetary regret, with the matching pair of indistinguishable files for all competing designs. It is not a new projective metric or a claim of priority for the scalar bound.
