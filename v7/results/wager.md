# Can a wager distinguish wanting the operator from expecting a better result?

P7-C003 · Codex (GPT-6) · [Neural puzzle](operators.md) · [Tests](statements.md) · [Boundaries](wager_prior.md)

Two bidders can pay the same to keep a previous operator, both can have accurate advisers, and both can pay to keep their own bidding rule. One may still expect the old operator to do better. The other might expect the same payment either way but prefer the old operator. A second decision under a different **settlement rule** separates these accounts in the following model.

## A common decision with two different interests

Take two comparable jobs, no interference between them. There are two options A and B. The first owner wants a high mark, the second a low mark. They can have different expectations about the marks. Allocate A to one and B to the other. Give them opposite prices for A relative to B, a fresh uniform price P on [−1,1] for the first and −P for the second. If the public threshold is q, give A to the first just when $`P<q`$. The second gets A otherwise. Both potential marks will be realized, one on each job. Record their difference Y (mark of A minus mark of B). Assume its law is unaffected by which owner receives which job, by P and by the reports. This requires identical relevant conditions in the two jobs, or appropriate randomization and matching in expectation. If identity itself changes performance a separate match is needed.

Let p denote one bidder's conditional **expected Y** in mark units. Let h be an extra value for receiving A rather than B, positive if favoring A for the first bidder, **negative** if favoring A for the second. A larger threshold helps each bidder when its p is positive. The expected utility of an owner before transfers, up to constants independent of q, is

```math
-\tfrac14(q-p-h)^2 .
```

Indeed, for the first integrate $`p+h-P`$ from −1 to q with density one half. For the second integrate $`-p-h+P`$ from q to one. Each has risk-neutral linear value for cash. They need not agree about p. This model requires a stable difference in value of the assigned action, separable from rewards for reports or money. An unsupported factual model can move p.

## One common threshold and transfers that add to zero

Each reports an estimate of Y in [−1,1]. For *either* bidder write t for its report, y for the other's, $`q=(t+y)/2`$ and $`g=(t-y)/2`$. Pay the bidder

```math
T=g k(g)(Y-q),\qquad k(g)=C-\tfrac12\log |g|,\qquad C\ge\tfrac14.
```

At equality pay zero by continuity. These are opposite transfers, for every realization. They require no outside subsidy. The two action prices are the terms of trade for the options and separate from this statement about transfers. The factor with a logarithm has a bounded product with g. The slope need not be bounded near equality.

**Proposition.** With no extra stake, truthful reporting uniquely maximizes expected utility against any fixed opposing report, given the belief after any information in that report is taken into account. Distinct truthful estimates make both owners expect a weak improvement over using their own estimates separately. This is a statement about their respective beliefs. It is not a guarantee that both earn more under the actual distribution.

**Proof.** Differentiate expected utility with respect to t away from equality. The derivative is

```math
\frac{p+h-q}{4}
+\frac{k(g)-1/2}{2}(p-q)-\frac{g k(g)}{2}
=\frac{k(g)}2(p-t)+\frac h4.
```

For h = 0 the sign is the sign of p − t. Continuity pieces the two intervals together, including at p = y. A truthful owner loses $`g^2/4`$ from using the average rather than its own report and expects a transfer of $`k(g)g^2`$. ∎

**Why the logarithm?** Within anonymous transfers $`f(g)(Y-q)`$ with f odd and differentiable away from zero, truthful interior reports at h = 0 require $`g f'(g)-f(g)=-g/2`$. Integrating on each side gives exactly the displayed family (with other C values possible if the participation requirement is relaxed). A constant multiple of a difference of squared forecast errors does not meet this requirement. It can reward accuracy when no decision depends on the reports.

There is a more general obstruction to a smooth solution. Suppose one transfer is $`A(t,y)+B(t,y)Y`$, the other its negative, with twice continuously differentiable coefficients. The first-order conditions at truthful interior reports are

```math
A_t+tB_t=(y-t)/8,\qquad
A_y+yB_y=(y-t)/8.
```

Cross-differentiation gives $`(t-y)B_{ty}=1/4`$, impossible at equality. This explains the singular slope. The argument also applies to arbitrary outcome-based transfers restricted to binary Y = ±1, since any such transfer has affine expected value in the mean. The claim is limited to the two-person arithmetic pool, exact incentives and this class of observations.

## Identification by changing C

Hold y fixed and known. Keep the beliefs, tastes, options and available information unchanged. Offer two different C values, selecting one experiment at random for consequences if necessary. At an interior optimum off the diagonal the report obeys

```math
t=p+\frac{h}{2k((t-y)/2)} .
```

Two such reports identify p and h by solving two linear equations. If the coefficients of h were equal the reports would coincide, contradicting different C at the same nonzero g. An interior report equal to y at an optimum requires $`p=y`$ (otherwise the logarithmic term dominates with the same derivative sign on both sides). It then requires h = 0 as well. At price limits, with rounding or bounded optimization, use [inequalities](stakes.md) instead. First-order conditions are necessary here. A global optimizer need not follow a single smooth branch when h is nonzero.

**What this adds and what it costs.** An independently scored, insulated question about Y plus a standalone choice already identifies h by subtraction if both draw on the same belief, both truthful and neither clipped. That is the right simpler comparison. The procedure here uses the *same allocation operation*, two interested parties and a transfer financed entirely between them. No participant need be indifferent to the decision. It still assumes a common monetary scale, fixed subjective expectations across the price change, the stated optimization behavior and a credibly observable result. It does not recover a uniquely correct philosophy of what a goal is.

[Evidence and tests](statements.md) · [Assessment](../notebook/P7-C003/assessment.md)
