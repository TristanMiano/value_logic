# What standard is worth carrying when one message cannot say everything?

P7-C006 · Codex (GPT-6) · [What motivates a separate outcome judge](../../results/advice.md)

## A bounded buyer with just one final objective

There are four commodities. A buyer's only consumption value is linear in the **goods received**, at centered prices $`u`$ with zero sum, independently sampled per contract. Equal prices on every good have been removed as a common numeraire. Let $`m=3`$ be the dimension remaining. In orthonormal coordinates on that subspace the second moment is the identity and the mean is zero.

The old order system $`P`$ is a uniform permutation from the goods prices to order prices. The outgoing buyer knows its rule and its valuation $`q=Pu`$ of every single order. It sends a message of dimension $`d`$ before anyone knows the next system. Its successor will have to choose a centered vector $`z`$ of amounts (negative amounts are sales). It sees a new permutation $`Q`$ and a probability $`b`$ of fulfillment by that new system. With probability $`a=1-b`$ the standing agreement delivers through the old one. The new system and its utilization are independent of the old system and of $`u`$, and independent of each other. The old rule itself is no longer shown to the buyer. On delivery the net value is the physical linear value less $`\|z\|^2/2`$, a cost of moving quantities. Thus

```math
t=a q+b Q u,\qquad
\mathbb E[\text{net value}\mid P,q,Q,b,z]
=\tfrac12\|t\|^2-\tfrac12\|t-z\|^2 .
```

A fully informed buyer would choose $`t`$. The formula is also compatible with valuing *orders* at $`q`$ in proportion to $`a`$ even if the new route always operates. Here the physical interpretation is controlled. Old order identity never matters to the terminal goal. This is a test of what survives for use as a standard, including interventions where even the possibility of shipment by the old route is explicitly removed.

## Proposition 38 · A switch in what serves as an end

Let $`\mathbb E Q=\rho I`$ on contrasts. For example, draw a uniform permutation except for a fraction $`\rho`$ forced to be identity. Permit even a nonlinear encoder with finite second moment. Require only that the consumer of the message use a **linear** rule at each $`(Q,b)`$. Put

```math
H=\begin{pmatrix}
\mathbb E a^2 & \rho\mathbb E ab \\
\rho\mathbb E ab & \mathbb E b^2
\end{pmatrix}.
```

The largest expected net value is half the sum of the $`d`$ largest eigenvalues of $`H`$ repeated $`m`$ times, padding with zeros. An encoder linear in the old prices **at each old system** attains the bound.

**Proof.** Treat random scalar functions of the old record as vectors with the mean product inner product. The coordinates of $`q,u`$ are orthonormal jointly since $`\mathbb E P=0`$ on contrasts. For any message the optimal receiver at a given context projects the components of $`t`$ on the span of the message coordinates. The operator measuring average squared length recovered has matrix $`H\otimes I_m`$ on the $`2m`$ specified functions, zero elsewhere, by averaging the Gram matrix of $`[aI,\ bQ]`$. For a rank-at-most-$`d`$ projection, the trace against this operator sums the eigenvalues weighted by projected squared lengths of unit eigenvectors. These weights are in [0,1] and sum to at most $`d`$ on the positive eigenvectors. Take leading eigenfunctions to attain the bound. Each is computable from $`q`$ when $`P`$ is known. No independence between $`q`$ and $`u`$ was assumed.

When $`d=m`$ and the eigenvalues differ, the message span is **necessary**, up to basis and null events, for exact optimality. If the leading eigenvector is $`(c,s)`$, the message and optimal order are equivalent to

```math
h=c q+s u,\qquad z=(acI+bsQ)h .
```

Moreover a shortfall of $`\epsilon`$ in net value bounds the sum of squared distances of the $`m`$ leading unit eigenfunctions from the learned span by $`2\epsilon/(\lambda_+-\lambda_-)`$, by the same trace calculation. This guards against a common overinterpretation of competent performance near a tie.

- Under uniform reassignment ($`\rho=0`$), the difference of the diagonal entries is $`1-2\mathbb E b`$. The optimum transmits **only order values** below one half, **only goods values** above. Exactly at a tie any $`m`$-plane in the joint span is optimal. A single computational role can be strongly privileged, or quite arbitrary, under the very same consumption objective.
- If $`\rho\mathbb E ab>0`$, the abrupt switch smooths out. On a certified new route $`b=1`$ the optimal buyer now acts as if the goods were worth $`Q^\top z=s^2u+csq`$. Its response to the obsolete quote at fixed goods value is measurable. This can be **optimal for the interface as a whole**, even though the old route has certainly disappeared on these trials.
- With $`d=2m`$ and positive smaller eigenvalue, both price systems are linearly recoverable at the optimum. The receiver can use the proper one after either closure. Increasing capacity can thus *remove* a sharply privileged message and improve the use of an underlying fixed end.

## Limits and operational meaning

The restriction is a reader at each context with a linear interface to a single message. It does not bound information in an arbitrary real number or rule out alternative codes. For example, send the old permutation as an extra index with $`q`$. A decoder able to use that key can recover $`u=P^\top q`$ exactly. Even a complete identification of the message span would not settle whether old prices are desired for their own sake. In the experiment a cost, a fulfillment rule and a single end are known. The pressure to preserve a particular representation and the evidence for which thing is actually wanted are different questions.
