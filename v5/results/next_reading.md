# The price of the next reading

**P5-C005 · Codex (GPT-6) · T297–298 · analytic results.** [Market and minimax result](buy_learning.md) · [Forecast and finite test](review_crossover.md).

Use the same market, now with two possible rates $`0,h`$, $`0<h\le1/4`$, and prior probability $`w`$ of $`h`$. Assume positive known noise. We also allow a control replacing review jobs by a known independent fair event with the same stakes and prices. On a control visit one can buy the same marker but it has no immediate use. Let $`P`$ advance the posterior by **one paid reading**, ignoring waiting time. Write

```math
v=w(1-w),\quad A(w)=(1-w)W(0)+w W(h)-W(wh),\quad q=q(wh).
```

## T297. Exact cumulative value with no deadline

The least expected total regret over infinitely many offers equals

```math
R_\infty(w)=\sum_{j\ge0}P^j c(w),\qquad
c=\sqrt{q^2+2A}-q.
```

Pay up to the current gross benefit $`G_Z(wh,t)`$ **plus** $`c`$. A greedy buyer stopping at $`G`$ instead pays $`A/q`$ per acquired reading in this formula. Releasing every reading after action without charge for later use replaces $`c`$ by $`A`$. Such a release does not help the current action, which can still justify a purchase.

**Proof.** With an extra reward $`d`$ for acquiring a reading, the optimal one-off cutoff is $`G+d`$. For $`0\le d\le1/2`$ it fits the fee range. Integration over fees gives the minimum expected regret less $`d`$ times acquisition probability as $`A-qd-d^2/2`$. The zero is in range. Indeed $`G\le1/4`$ and $`A\le1/8`$ since all three earnings functions defining $`W`$ have slope in $`[-1,1]`$ and $`E|\theta-E\theta|\le1/8`$. Hence any rule incurs at least $`c`$ times its acquisition probability, with equality at this cutoff. In expectation its immediate regret there is $`A+c^2/2`$. The term $`c^2/2`$ is the loss on extra purchases.

Conditional on past information, fresh prices and role precede the new marker, so any acquired reading has transition $`P`$ regardless of the selection rule. Almost surely, any finite-regret rule must buy again at every interior posterior. If it stops acquiring evidence, the conditional cost per further offer stays at least $`A>0`$ while the posterior stays put. More formally sum these lower bounds on the predictable histories with exactly $`j`$ purchases and use nonnegativity. Summing the acquisition inequality over successive visits and then purchases proves the lower bound. The displayed policy achieves it by taking the next reading with constant positive probability per visit at every such posterior. The greedy formula follows by the same waiting-time argument.

The value is finite. By the uniform squared-loss bound $`A\le C h^2 v`$, hence $`c\le C' h\sqrt v`$. And

```math
P^j\sqrt v=\rho^j\sqrt v,\quad
\rho=\sqrt{p(0)p(h)}+\sqrt{(1-p(0))(1-p(h))}<1.
```

This follows by canceling the predictive probabilities in the square root of posterior products. For positive review share, (1) in [T296](buy_learning.md) also bounds the greedy series. With ordinary clients alone greedy regret is **infinite**. Along the zero population the posterior after $`j`$ readings goes to zero almost surely by the likelihood law of large numbers. There $`A/q\gtrsim 1/w`$ for fixed positive noise and $`h`$, since $`q(wh)=O(w^2)`$ and $`A\gtrsim h^2v`$. The chain keeps acquiring readings and learns consistently, yet the expected cost of waiting for evidence diverges.

**Finite deadline.** For $`n`$ visits left and $`R_0=0`$, use

```math
d=(I-P)R_{n-1},\qquad R_n=R_{n-1}+A-qd-d^2/2.
```

The premium is $`d`$. It is nonnegative by concavity of the optimal regret in the prior (infimum of affine risks), and never exceeds $`c`$. Inductively, if $`0\le d\le c`$, the increment $`B=A-qd-d^2/2`$ is nonnegative, and $`(I-P)R_n=d+B-PB\le d+B\le c`$ since $`d+B`$ is increasing on that interval and equals $`c`$ at its end. This proves the no-clipping condition used in the recursion. The limit as $`n`$ increases is exactly the lifetime optimum. Indeed $`R_n\le R_\infty`$, and in the limit the increment vanishes, forcing $`(I-P)\lim R_n=c`$. Iterate and use nonnegativity for the opposite inequality.

## T298. A sharp scale for the benefit of review

Let $`h\downarrow0`$, keeping noise in a compact subset of $`(0,1/4]`$. Put

```math
I=\frac{(1-2\tau)^2}{\tau(1-\tau)},\quad
q_0=\frac{\alpha\tau(1-\tau)}2,\quad
K=W''(0)=1-\frac{\alpha(2+\tau(1-\tau))}3,\quad b=\frac{q_0}{h\sqrt K}.
```

For control visits replacing a share $`\alpha`$ use $`q_0=0,K=1-\alpha`$. For fixed interior $`w`$, including varying review shares, define $`g_b(u)=\sqrt{b^2+u}-b`$. Then

```math
R_\infty(w)\sim\frac{\sqrt K}{I h}J_b(w),\qquad
J_b(w)=2\int_0^1
\frac{\min(w,x)(1-\max(w,x))\,g_b(x(1-x))}
{x^2(1-x)^2}\,dx .
```

For equal odds, ordinary clients cost asymptotically $`4/(Ih)`$, and a neutral replacement multiplies this by $`\sqrt{1-\alpha}`$. A fixed positive review share instead gives

```math
R_\infty(1/2)\sim\frac{2 K\log2}{\alpha(1-2\tau)^2}.
```

Greedy achieves that same leading term under fixed positive review. Thus a vanishingly small share already changes the leading cost when $`\alpha`$ is of order $`h`$. An expensive exploration strategy can be replaced to first order by following current incentives when the reviewing role is sufficiently common.

**Proof.** Differentiating the two $`W_Z`$ formulas in [T296](buy_learning.md) gives curvatures $`1`$ and $`(1-\tau(1-\tau))/3`$ at zero. Smoothness bounds the secant gap uniformly by $`A=(K/2) h^2 v(1+O(h))`$, including near the ends, by sandwiching the curvature on $`[0,h]`$. Also $`q=q_0(1+O(h))+O(h^2)`$, with the additive term nonnegative. Thus $`c`$ lies between $`h\sqrt K(1+O(h))g_{b'}(v)`$ for two constant-in-$`w`$ choices $`b'=b(1+O(h))+O(h)`$, both nonnegative. Use the exact identity $`c=\sqrt{2A/v}\,g_{q/\sqrt{2A/v}}(v)`$ and monotonicity. The additive perturbation matters near the endpoints when $`b=0`$.

For either choice, differentiation of the integral gives $`-J''_{b'}=2g_{b'}(v)/v^2`$, with continuous zero endpoints. The posterior step has mean displacement zero. Its two displacements are $`v(1-2\tau)h/p(wh)`$ and $`-v(1-2\tau)h/(1-p(wh))`$. Their second moment is $`I h^2v^2(1+O(h))`$. Throughout such a step $`v`$ changes only by a factor $`1+O(h)`$ and the logarithmic slope of $`g_{b'}`$ lies in $`[1/2,1]`$. Integrating the second derivative in Taylor's formula therefore gives

```math
(I_{\rm op}-P)J_{b'}= I h^2 g_{b'}(v)(1+O(h))
```

uniformly, with $`I_{\rm op}`$ the identity operator. Sum along the embedded chain to telescope. It converges to the endpoints and $`0\le J_{b'}\le J_0=8\sqrt v`$. For bounded $`b`$, dominated convergence removes the perturbations. For $`b\to\infty`$, $`b g_b(v)\uparrow v/2`$, so $`b J_b`$ tends to the binary entropy $`H(w)=-w\log w-(1-w)\log(1-w)`$, again by the integral. Finally $`A/q=c(1+c/(2q))`$ and $`c/q=O(h^2)`$ uniformly for fixed positive review. This proof uses neither a limiting diffusion at a singular boundary nor an exchange of large horizon and small split.

The comparison concerns identifying a fixed population across many jobs. The [crossing time](review_crossover.md) and [privacy cost](purchase_privacy.md) answer different questions. They depend on the calendar as well as the embedded evidence chain.
