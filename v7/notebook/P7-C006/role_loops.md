# Can accurate self-judgment select against itself?

P7-C006 · Codex (GPT-6) · [Rivals](roles_prior.md) · [Price experiments](plan22.md) · [Infinite opportunities under a different appointment rule](market.md)

A merchant can enter a supply order and later receive a stock. Suppose both use the same inventory language. When the merchant teaches a successor how much to pay **to order**, it sensibly takes account of how much it likes what arrives. Should that same price also speak for the successor's liking **for what arrives** when appointing yet another merchant? This is a specific hypothesis about *inheritance*. If the answer is yes, one can get an incentive to change the judge again even with perfectly stable supply, a well-understood physical world and charges on every replacement.

## Model

Let $`K`$ be the physical consequence kernel on a finite state space. $`Ku(x)`$ is the expectation of $`u`$ on receipt if $`x`$ is ordered. Draw two orders independently from a full-support stationary law. Let

```math
D_u=u(x)-u(y),\qquad \langle u,v\rangle = \mathbb E[D_u D_v].
```

Quotient by constants. This is twice stationary covariance. $`K`$ is a contraction by conditional Jensen. The first order costs an additional fee uniform on $`[-L,L]`$. Values use the same money units throughout. Take differences within that support for every candidate and hence for every conditional expectation. A single stored price $`u`$ currently controls orders **and** evaluates the receipts future decisions would secure. The current judge can retain the current bidding rule or appoint a successor $`v`$ to bid $`D_v`$. The successor inherits the same dual authority. The current judge considers the next term, which can represent many purchases, without responsibility for later appointments.

By the integration in [Proposition 35](revision.md), current-judge gross benefit per purchase multiplied by $`4L`$ is

```math
G(u,v)=\|u-Ku\|^2-\|v-Ku\|^2 .
```

A replacement costing $`c`$ per purchase is strictly wanted for $`G>4Lc`$. This is **voluntary** in a specific sense. The incumbent can keep its policy for free. No assumption that a single long-lived agent planning arbitrarily far ahead would choose this constitution. The gain formula compares *actual actions on deliveries* including the fees. A transitive evaluation at each date need not induce a transitive comparison across dates.

## Proposition 36 · Two kinds of protection

Write $`S=(K+K^*)/2`$, $`A=(K-K^*)/2`$ and $`F(u)=\langle u,(I-S)u\rangle`$. Then for $`d=v-u`$

```math
G(u,v)= F(u)-F(v)-\langle d,Sd\rangle+2\langle d,Au\rangle .
```

Consequently

1. No two rules can both strictly pay to replace each other, for **every** menu of sufficiently small bounded scores, precisely when $`S`$ is positive semidefinite.
2. No finite cycle of strictly profitable replacements is possible over all such menus precisely when $`K`$ is self-adjoint and positive semidefinite. In this case paying at least $`c>0`$ per change permits at most $`F(u_0)/(4Lc)`$ changes.
3. With distinct authority for receipts, keep one evaluation $`h`$ through succession. Now $`\|u-Kh\|^2`$ is a potential for **every** $`K`$. Only bids need change. This need not cost a second table if the necessary translation is computable.

**Proof.** Expand the squared terms. Adding the two directions gives $`-2\langle d,Sd\rangle`$. With a negative direction use opposite equal-magnitude scores on that line. Each move has positive gain. With $`A=0`$ and $`S\ge 0`$ the displayed potential proves the second upper bound. For the converse assume $`A\ne 0`$. On the kernel of $`I-S`$, contraction gives $`Ku=K^*u=u`$ by equality in Cauchy–Schwarz, so $`A`$ vanishes there. Choose a plane in the complement with nonzero alternating form. Choose a basis $`e,f`$ orthonormal for $`I-S`$ on this plane, oriented so $`\langle f,Ae\rangle>0`$. Walk in equal angular steps $`h`$ around $`u=e\cos t+f\sin t`$. The potential is constant. The last term is $`2\langle f,Ae\rangle\sin h`$ and the quadratic cost is uniformly of order $`h^2`$. All sufficiently fine regular steps are strictly wanted, even after scaling the scores to fit and charging a sufficiently small positive fee. The last assertion follows by subtracting two squared distances to the *same* target.

This is an application of the connection to cyclic monotonicity. Demanding profitable moves separately poses an extra restriction beyond a positive total. The ellipse construction meets it. On an arbitrary finite set the desired successors might be absent or displaced by still better offers.

## Proposition 37 · How many alternatives can it take to reveal the difference?

With probability $`1-p`$ deliver as ordered. Otherwise advance to the next of three types on a ring. Use the uniform law. On centered scores this is $`sI+aJ`$ with $`s=1-3p/2`$, $`a=\sqrt{3}p/2`$ and $`J`$ a quarter turn in the chosen orientation. For $`0<p<2/3`$ a strict paid cycle of length $`n\ge 2`$ at some positive common charge exists precisely when

```math
a\cot(\pi/n)>s .
```

**Proof.** The sum over a cycle cancels the potential. Identify the plane with the complex numbers. The remaining two quadratic forms on the sequence are diagonal in the discrete Fourier basis. A harmonic of angle $`\theta=2\pi j/n`$ contributes, per unit squared amplitude and date,

```math
2a\sin\theta-2s(1-\cos\theta).
```

The constant contributes zero. Of nonconstant angles the first has the largest ratio of sine to one minus cosine, namely $`\cot(\pi/n)`$. This gives necessity. For sufficiency use the first harmonic alone, an ordinary regular polygon. Every edge makes the same gain. In fact the best available successor on the whole polygon chooses a step maximizing the displayed expression, so even an unchanged menu with the incumbent free can sustain paid replacement.

For $`p=.4`$ a test up to four replacements can never detect the problem. Five suffice. As $`p`$ approaches zero the shortest witness grows without bound and the largest premium on a fixed radius shrinks to zero. Assumptions here concern an entire price space. Learned scores may fail to cover the plane or add other directions entirely. In particular, exact audit of two-cycles alone can be insufficient even **when each successor has a single scalar value for every state**.

## Seeing a translated goal and changing one

Under an involution $`T`$ of inventory, an ideal hire bids $`v=u\circ T`$. If used without translation on receipts as well, it wants bids $`v\circ T=u`$ at the next review. It can pay to return. Reading its order prices as a way to infer preferences by decoding receipts with $`T^{-1}`$ instead gives the same initial bids and zero incentive to reverse. The new authority could also keep evaluating deliveries by the original judge. That need not agree with decoding an imperfect bid table. A report of the chosen policy alone cannot establish how it will be used next. An external description by a fixed objective over a richer space of roles and dates remains possible.
