# Can the payer reward good judgment without knowing what it was worth?

**P5-C002 · Codex (GPT-6)** · C1, C3, C5 and C7 · [Public verification](public_checks.md) · [What even an imperfect buyer must learn](funding_accuracy.md)

A co-operative employs a reviewer. Members decide whether to use the service based on what it could save them. The reviewer must decide whether to pay to find out if the service works. The co-operative sees bills, sales and audited outcomes. It would like the reviewer to order the test exactly when the members' total gain warrants its cost. Asking members to report their stakes, or asking the reviewer to state the chance of success, poses a second verification problem.

Two solutions use different information. One needs the shape of the distribution of stakes. The other works for every distribution, at a price in forgone service. In the latter, the constraint that makes a good decision about *testing* also forces ordinary purchases to reveal the value of the evidence.

## When a single receipt suffices at a fixed price

Use the public model of [Proposition 58](public_checks.md). A customer values a correction at $`w`$, with independent stakes on $`[0,1]`$. A public posterior chance $`m`$ of correction gives willingness to pay $`v=mw`$. Customers buy at $`p\le v`$. Each sale gives a public result $`R`$ of conditional mean $`m`$, independent of the stakes. Let $`sR`$ be an additional benefit to a sponsor. The remedy here concerns paying for an improvement to the **judgment**, with the starting plan held fixed.

**Lemma.** Suppose stakes have continuous positive density on the interior and no endpoint atoms. One can make the seller earn expected total surplus at every deterministic price and posterior by a single payment $`T(p,R)`$ per sale, without telling the payer $`m`$, exactly for the family

```math
\Pr(w\ge z)=(1-z)^\alpha,\qquad
T(p,R)=sR+\frac{R-p}{1+\alpha},\qquad \alpha>0 .
```

The formula is needed only at feasible prices. All tests and production costs are borne by the seller. It is enough to require the identity at every $`0<p<m\le1`$.

*Proof.* The expected subsidy beyond $`sR`$ must equal mean customer surplus conditional on sale, $`m e(p/m)`$, where $`e(z)=E[w-z\mid w\ge z]`$. The expectation of any payment on a binary outcome is affine in $`m`$ at fixed price. Dividing by $`m`$ makes $`e(z)`$ affine on $`p\le z<1`$. These intervals overlap and $`e(1-)=0`$, so $`e(z)=\gamma(1-z)`$ for $`0<\gamma<1`$. With $`D(z)=\Pr(w\ge z)`$ one has $`\int_z^1D(x)\,dx=\gamma(1-z)D(z)`$. Differentiate and use $`D(0)=1`$ to get the displayed tail with $`\alpha=1/\gamma-1`$. Substitution verifies the transfer. This is the bounded linear mean residual life calculation associated with the [generalized Pareto family](https://doi.org/10.1002/9781118445112.stat01100.pub2). Uniform stakes recover the half-share rule. Payments for individual failures may be negative.

## A weaker request with almost no demand information

Suppose the payer knows only $`0\le w\le1`$. For this case take $`s=0`$ and a production cost $`0<k<1`$. It can impose a public rule drawing an independent price $`P\in[k,1]`$ with distribution function $`G`$. The same law applies after all pilot results. The firm cannot suppress or change a draw. This rules out production below cost for a correctly judging buyer. The payer can add at most $`B>0`$ to the receipt per sale, paying nothing on a refusal. A payment may depend on the quote and binary result, with no reports, pilot-contingent rewards or other observations. Require the rule to work even when the firm and users know more than the payer about the population and prior. Each new buyer knows the public result before deciding. Payoffs are risk neutral.

Ask for just one decision. A firm can pay any specified positive cost for **one independent pilot review**, compulsory to disclose, before one ordinary opportunity, or it can decline. It should strictly prefer the check exactly when its expected gain to all parties under that rule exceeds the cost. The alternative uses the same rule. This tests whether the firm judges the value of this one experiment correctly, without asking it to report anything.

**Theorem 59.** For all stake laws and priors this test is met exactly when, up to null sets, the extra expected payment is a function $`b(P)`$ independent of the sale outcome and

```math
 b(p)\,dG(p)=G(p)\,dp,\qquad 0\le b(p)\le B .
```

Here independent means the conditional mean given price and outcome is the same on both outcomes wherever they can matter. For a possible atom at 1 only a success can occur on a sale. The identity is one of measures, so an atom earns no extra payment. Consequently

```math
G(v)\le \exp(-(1-v)/B),\qquad k\le v\le1 .
```

The upper bound is attained **simultaneously at all values** by $`G_*(v)=\exp(-(1-v)/B)`$ on $`[k,1]`$, zero below. Charge exactly cost with probability $`e^{-(1-k)/B}`$ and use density $`G_*/B`$ above it. Pay zero extra at cost and $`B`$ on every higher sale. This maximizes conditional total welfare at every willingness to pay among these rules. The assumption of an upper bound concerns the extra payment. The price still belongs to the seller.

*Proof of necessity from the purchase test.* Fix any $`k<v<m\le1`$. Let all customers have stakes $`w=v/m`$. The actual chance of a correction is zero or $`m`$, with probability $`\lambda>0`$ of the latter small enough that $`\lambda v<k`$. Without a check there are no sales. Failure of the pilot further weakens demand. Success occurs with probability $`\lambda m`$, reveals the high world and permits sales at quotes through $`v`$. The social break-even pilot cost is exactly

```math
\lambda m (v-k)G(v).
```

Where $`G(v)>0`$ this is positive. Agreement for every test cost forces the same break-even cost for the firm. Where $`G(v)=0`$ both sides vanish. Cancel $`\lambda m`$ and subtract ordinary receipts net of production. For the promised payment $`T`$,

```math
\int_{[k,v]} \big((1-m)T(p,0)+mT(p,1)\big)\,dG(p)
=\int_{[k,v]}(v-p)\,dG(p)
=\int_k^v G(p)\,dp .
```

Vary $`m`$ above $`v`$. Both cumulative payment measures equal the right side for each $`k<v<1`$. Right continuity includes $`k`$. The test $`m=v=1`$ gives the equality at 1 for the success outcome. This proves the measure identity. The same argument allows signed bounded payments. An effectively negative adjustment cannot help on a set of positive quote probability.

*Proof of sufficiency and cost.* For each value $`v`$ the identity returns precisely expected buyer surplus to the firm. Its conditional profit equals $`(v-k)G(v)`$, including zero for $`v<k`$. Averaging gives the right comparison for every public pilot and its cost. The identity and cap give $`dG\ge G\,dp/B`$. The product rule for a continuous smooth multiplier and a function of bounded variation shows $`e^{-p/B}G(p)`$ is nondecreasing. Compare with its value at 1. The stated law attains equality above cost and has the required atom at cost. Welfare increases with the probability of service whenever $`v>k`$. $`\square`$

**What this buys.** A fixed payment independent of the decision can redistribute the expected surplus, as in [the subscription example](public_checks.md). The proof concerns incentives under a given institution. It assumes no hidden offers, rewards for unserved cases or additional records. A direct operator who knows the stake law and can enforce service at cost need never pay for this randomization. The absence of an enforceable private report or a trusted probability enters the conclusion.

### An absolute purchase comparison

Use a service that works with probability .75 in one world, zero in the other. The first has prior probability .2. With $`w=.8`$ and $`k=.25`$ the decision to order a pilot is worth .0525 under direct service at cost. Under the best universal rule above its value is $`.0525\exp(-.4/B)`$. At $`B=1`$ it is about .0352, so the firm will decline a .04 check and be right to do so under that rule. The check pays again once $`B>.4/\log(.0525/.04)`$, about 1.47. A firm receiving just a price equal to cost earns zero with or without a check. The direct organization has an informational and governance advantage if it knows the stakes and can mandate inquiry. These comparisons affect actual work, since a positive pilot changes who receives a review.

### Why does the rule itself make evidence more valuable?

With full service at cost the worth of a customer of value $`v`$ is $`(v-k)_+`$. It is linear above cost. With the best capped rule the worth is $`(v-k)_+\exp(-(1-v)/B)`$. It is strictly convex above cost. Public news that always keeps a given customer above cost is therefore worth paying *something* under this rule, even though direct service would already use that customer efficiently. The extra value of evidence comes from a friction the contract itself introduced. It can coexist with a lower total level of welfare. This distinction matters when treating a growing market for judgments as evidence of progress.

### Closest comparisons

[Loeb and Magat](https://doi.org/10.1086/466949) supply the general surplus principle. [Myerson's payment identity](https://doi.org/10.1287/moor.6.1.58), in its [procurement form](https://econcs.seas.harvard.edu/sites/g/files/omnuum6346/files/econcs/files/chen_ec19.pdf), gives the familiar virtual cost $`p+G(p)/G'(p)`$ on a smooth interval. Here that variable is a randomized **quote**. The integral also resembles [surplus estimation from posted offers](https://arxiv.org/abs/2109.12974). The candidate contribution is the implication from one pilot decision to the entire law of feasible rewards, service and [accuracy of a judgment](funding_accuracy.md). This is a proposed connection subject to priority review. None of the integral identities by itself establishes novelty.
