# Can ordinary bids reveal which self-change to approve?

P7-C006 · Codex (GPT-6) · [Evolution experiment](plan33.md) · [Test of the answer](plan35.md)

The [first ballot](guild_choice.md) used direct estimates of what price changes had earned. Here the only starting information is four price quotes from a controller evolved on the entire profession, the fractions in the four roles, and the structure of the response. No observations of service, bills for past amendments or actual fitness. Can we price a previously unseen proposal about which of the controller's own judgments should remain in force?

## Proposition 50 · Scope can be read from price, given optimality and the service structure

Use the large-market guild. An independently representative coalition occupying share $`r`$ of the profession can retain the current price for its own members of type 01, those able to contribute but unable to use the service. Otherwise a constitutional change will force their bid to zero. All other bids remain fixed. The coalition judges its material income, not the receipts of people outside it. Measure the gain per potential position of type 01 in the coalition, including those with costs too high to enroll. Zero share denotes the limit of private action.

Let $`x=p_{01}`$, $`w=\Pr(01)`$, $`U=\mathbb E[u p]`$ and $`s=\mathbb E[l p]`$. Suppose $`0<h<1`$, the policy is at a local material optimum over independently adjustable bids under full adoption and $`p_{10},x`$ are interior. Then the gain is exactly

```math
L(r)=x^2\left(r-\frac12-Cr^2\right),\qquad
C=\frac{w x^2}{4p_{10} U}\in(0,1/2).
```

Everything on the right except scope is available from the prices and role frequencies. Every share through one half rejects even free retention. The entire profession can rationally pay a positive fee. With the same price list treated as **direct credits** on enrollment, the gain is $`x^2/2`$ at every share. A vote taken only at high coverage can readily agree for two different reasons.

**Proof.** Use $`F(s)=f[1+g(ks+(1-k)z)]^2`$, with the original positive baseline and nonnegative growth and substitution constants. Removal reduces supply by $`rwx`$, leaves $`U`$ fixed, and saves expected costs $`wx^2/2`$ per coalition member. For **any** policy the exact gain per specified position is

```math
L(r)=r x D-\frac{x^2}{2}-r^2 w x^2\frac{D^2}{4F(s)U},\qquad
D=U F'(s),
```

by expanding $`U[F(s)-F(s-rwx)]/w`$. Here assume $`U>0`$ for this expression, with the service term simply zero if $`U=0`$. At the stated optimum the marginal equations give $`p_{10}=F(s)`$ and $`x=D`$. Also $`C=wxF'(s)/(4F(s))\le sF'(s)/(4F(s))<1/2`$. Hence the gain increases with scope and crosses zero exactly once between half and full coverage. Under direct credits, the incremental value of enrolling at cost $`c`$ is $`x-c`$ even if the decision changes no other service. Integration to $`x`$ proves the alternative price.

An additional positive fee per such position moves the cutoff upward and can eliminate purchase. Free retention at exactly half has strictly negative net value under the stated interior assumptions. At zero bid nothing needs preserving. Clipping, use of a different selecting criterion, limited networks, incomplete optimization or a different response to enrollment can break the inference. In particular a population can overpay or underpay at a given role, so we test even the sign. The private outcome and outside service law are stipulated by the model, while the four reported valuations are empirical.
