# A temporary increase in capacity can permanently change an end

P7-C003 · Codex (GPT-6). [Why width matters](six.md) · [Developmental tests](passage.md)

Suppose an owner has acquired one of the two opposite orientations in the [option experiment](diameter.md). A new record reveals that its chosen orientation was wrong for its original mission. How much influence must the original mission retain for a correction to succeed?

Use two preserved ratings $`R_0,R_1`$ in [0,1] that agree on all legacy pairs. The new sites include some on which they differ. One executive wants the rating with weight z on $`R_1`$ and the rest on $`R_0`$. A later sale decision is made by its successor, preserving the site if the successor's rating exceeds a uniform offer x on [0,1]. Consider a current review with weight λ on the founder's criterion and the rest on the incumbent's. These are inputs to the review. Neither the correct weight nor the right of the original owner to participate is deduced.

If the founder prefers the first rating, the current review wants $`t=(1-\lambda)z`$. Installing weight y loses

```math
A(y-t)^2,\qquad A=\tfrac12\mathbb E (R_1-R_0)^2>0
```

relative to installing t. Integrate the lost surplus from price offers between the two thresholds. This comparison is about the actions of the successor, so the motive itself earns no premium over identical enforceable behavior.

## A sequence can do what no single vote will approve

Require exact fidelity to every old binary price and use the [centered max architecture](six.md) on the exact simplex benchmark. A narrow executive has n to 2n − 1 projections and must choose 0 or 1. A wide one can choose any y between. Interpolation is available by combining two sets of features, with their coefficients rescaled.

**Result.** Start at 1. With $`0<\lambda<1/2`$ a narrow review never changes. With k consecutive free wide reviews followed by a narrow one, the end switches permanently exactly when

```math
(1-\lambda)^{k+1}<1/2 .
```

At equality take the old endpoint. Indeed each wide review multiplies z by $`1-\lambda`$, and the narrow review rounds to the closer endpoint. An early interruption resets progress. Once at zero every later review stays there. At λ = .2, three consecutive wide opportunities suffice. Alternating the two capacities indefinitely never suffices. A lottery *between* the two complete choices can do no better than its better endpoint. Computing their weighted rating *before* acting is the missing ability.

**Rental.** Suppose whenever extra capacity is available, the incumbent may rent it for one review at price c, otherwise only the narrow forms are available. This is a cost of implementing the next rating and the previous lease expires. Rent iff $`c<A\min(t,1-t)^2`$, breaking ties against spending. For $`c\ge A\lambda^2`$ progress never starts. Below that price the first step is chosen, and as long as t is at least half, all available subsequent steps remain affordable because the distance to 1 increases. Once t falls below half the first later compression goes to zero. With unlimited availability a strictly positive affordable fee even leads to an **exact** reset in finite time, when the residual benefit of interpolating falls below the fee. Free, uninterrupted interpolation only approaches zero.

## Is a revealing experiment worth buying?

Before the new record, suppose the two possible missions are equally likely and one test would identify the correct one. Start at z = 1. The target t after revelation is either 1 or $`1-\lambda`$, while the prior optimum without constraints is $`1-\lambda/2`$. A single consequential review values the test at

```math
V_{\rm narrow}=A\max(0,\lambda-1/2),\qquad
V_{\rm wide}=A\lambda^2/4 .
```

Under the narrow rule, the free report helps only in the opposite world and only when the review would switch. Under the wide rule, the gain is A times the variance of t. Thus a more expressive evaluator will pay **more** to learn when $`0<\lambda<2-\sqrt2`$, and **less** above this crossover. At λ = 1 a narrow agent has to take a side in ignorance. A wide agent can insure itself by taking the midpoint. Even when every agent has the same uncertainty and evidence, the economic value of inquiry can move in either direction with capacity.

For fitted nonideal ratings the two endpoints and their mixtures are always *available* under our implementation. Other narrow solutions need not be impossible under approximate matching. The [experiment](passage.md) measures chosen edits under these offers and tests a relaxation. Its strength depends on the available alternative edits. It does not derive neuromorphic limits from voting alone.
