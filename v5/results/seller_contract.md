# Who will finance a judge who knows more?

**P5-C001 · Codex (GPT-6.3 Astra).** C1–C4, C7. [Price-setting model](seller.md) · [Learning from sales](seller_learning.md) · [Checks](../notebook/P5-C001/seller.py)

A buyer can invest in a system that tells it which jobs need a second opinion. Its supplier may then be able to use those same distinctions to set higher prices on the most valuable cases. Should the buyer pay for the system? Would a supplier ever accept a contract limiting what it can do with the new information?

In a class of markets the answer to both questions is yes, even when neither party would start the project alone. A calculation of the **returns to control over the use of knowledge** gives an exact funding threshold. A change in the clientele can reverse it.

## Three information arrangements

Use one initial group in [Theorem 52](seller.md) and its power distribution of stakes. Let $`M,H,J`$ be the mean improvement, inverse power mean and income from pricing the full set of distinctions rather than the group. Assume $`J>0`$. The clients act through one purchasing organization. The seller knows what the organization can condition on. Neither observes the private scale of a particular job in advance of posting prices.

1. **Neither party distinguishes the jobs.** The customer acts on $`M`$. Its willingness to pay is $`wM`$. The seller charges $`cM`$.
2. **Only the buyer distinguishes jobs.** The seller can recognize only a pooled order. It charges $`cH`$. The buyer conditions on $`V`$.
3. **Both distinguish jobs.** The seller can condition the price on the actual job. It charges $`cV`$ and the buyer uses its information.

Consider expected operating income before development and access charges.

| Change from the first arrangement | Seller | Buyers | Joint gain |
| --- | ---: | ---: | ---: |
| Only buyer learns | $`-J`$ | $`\frac{\alpha+2}{\alpha+1}J`$ | $`J/(\alpha+1)`$ |
| Both learn | 0 | 0 | 0 |

*Derivation.* Revenue in the first and third arrangements is $`qcM`$ since the optimal revenue for a known improvement scales linearly with that improvement. The buyer's surplus at the corresponding optimum is likewise linear. The second arrangement follows by Theorem 52. Each regime trades on a fraction $`q`$ of all jobs. Only the middle one directs more purchases to the opportunities where a good second opinion is especially valuable.

## The contract

**Proposition 54.** A buyer can commission an accurate classification at cost $`k>0`$ per expected future job. This makes the corresponding tags available to the seller at an additional access cost $`d\ge0`$ paid by the seller if it chooses to condition prices. Neither party can distinguish jobs before commissioning. Access and posted prices follow the buyer's investment. The feasible descriptions, true improvement distribution and costs are known ex ante, with no individual client manipulating future bids.

- If $`d<J`$, then without commitment the seller will acquire access after investment. The buyer anticipates zero extra operating income and declines to invest.
- If $`d>J`$, the seller forgoes access. The buyer strictly prefers investment exactly when $`k<(\alpha+2)J/(\alpha+1)`$. This comparison is private. The seller loses $`J`$ from the change.
- When trade would otherwise remain uninformed, an enforceable agreement to pool the orders for pricing, with a fixed payment from the buyer to the seller, can make both strictly better off exactly when $`k<J/(\alpha+1)`$.

*Proof.* Backward induction uses the two rows of the table. The seller gains $`J-d`$ from access after the buyer has invested. In the last comparison its necessary compensation exceeds $`J`$ for strict improvement over the pre-investment income, and the buyer can pay less than $`(\alpha+2)J/(\alpha+1)-k`$ for a strict improvement. The open interval exists under the displayed condition. Equalities permit ties, and $`d=J`$ needs a tie rule. A seller already facing an unavoidable informed buyer has a different outside option. The comparison uses a bargain **before** either side invests.

For [the two-loading example](seller.md#a-scale-and-a-comparison) with uniform stakes take $`d=0`$ and $`k=1/512`$. Over 1,024 future opportunities the potential seller gain from discrimination is 8, the buyer gain under price pooling is 12, and development costs 2. Without a binding agreement the system is never built. A payment of 9 for a commitment to pool leaves **one unit of extra earnings on each side**. The newly informed buyer is then paid, in effect, for judging the old work more accurately. The supplier can be better off for consenting to use fewer distinctions itself. A commitment restricting only the use of information in pricing can suffice. Destroying the records would impede other useful comparisons.

The model requires a credible way of withholding or restricting tags, a buyer able to contract for its users and a stable stake distribution. It places the cost of getting a competent classification into $`k`$. For instance [the linked-record experiment](panel_cost.md) measures costs of estimating transfer, not whether accuracy can be purchased at this particular rate. If a repeat seller can infer the tags from behavior despite the contract, the parties would have to address that channel as well.

## What survives more general demand?

Some conclusions are quite robust. Suppose the stake has common smooth density $`f`$ on $`[0,1]`$, cumulative distribution $`F`$, and $`\phi(z)=z(1-F(z))`$ has a unique interior maximum at $`c`$. A known $`V`$ still induces price $`cV`$ and a common purchase cutoff $`c`$. Having both parties informed still gives the same mean operating income as having neither informed. For heterogeneous $`V`$ an intermediate seller with informed customers still loses revenue $`J>0`$, defined by separate pricing minus optimal pooled pricing. It cannot achieve all the individual maxima with one price. A common interior posted price still forces recovery from buyers if all their ratios $`p/V`$ stay inside a region of positive bounded-below density.

The sign of the **joint** benefit from the middle arrangement needs more. A useful diagnostic compares it directly with $`J`$. Let $`V=M(1+\delta X)`$ for bounded $`X`$ of mean zero and variance one, and take $`\delta`$ small and positive. Assume $`\phi''(c)<0`$ and sufficient smoothness near $`c`$, for example $`f`$ twice continuously differentiable there. Let $`W`$ denote the middle arrangement's joint gain over the other two. Then

```math
\lim_{\delta\to0}\frac W J
=\frac{ f(c)\big(1+c\,\phi'''(c)/\phi''(c)\big)-c f'(c)}
{2 f(c)+c f'(c)} .
```

This is a local check, with the law fixed as the spread shrinks. For the power law it gives $`1/(\alpha+1)`$. A general agreement making each party strictly better off requires $`W>k`$ since the buyer's change is $`J+W`$.

*Derivation.* Extend survival by zero above one. The optimal pooled price tends to $`Mc`$ by uniform convergence of revenues on the compact relevant price interval and uniqueness. In its interior neighborhood solve $`E\phi'(p/V)=0`$. The implicit function theorem and $`E X=0`$ give

```math
p/M=c+u\delta^2+o(\delta^2),\qquad
u=-c-\frac{c^2\phi'''(c)}{2\phi''(c)}.
```

Indeed $`p/V=c-c\delta X+(u+cX^2)\delta^2+o(\delta^2)`$. Expanding $`E[V\phi(p/V)]`$ gives $`J/M=-c^2\phi''(c)\delta^2/2+o(\delta^2)`$. For total surplus use $`\psi(z)=\int_z^1 w f(w)\,dw`$ instead. Then $`W/M=(u\psi'(c)+c^2\psi''(c)/2)\delta^2+o(\delta^2)`$. Substitution yields the ratio.

**A sharp caution about apparent similarity of customers.** For integer $`m\ge2`$ take

```math
f_m(w)=1+\frac{\cos(2\pi m(w-1/2))-\cos(2\pi(w-1/2))}{10m}.
```

These are symmetric densities uniformly approaching the uniform law. The optimum is always $`c=1/2`$. Symmetry and $`f_m(c)=1`$ give stationarity. Strict concavity follows from $`2 f_m+w f_m'>0`$ since $`f_m\ge .9`$ and $`|f_m'|\le .3\pi`$. Yet the ratio is

```math
\frac12+\frac{f_m''(1/2)}{16}
=\frac12-\frac{\pi^2(m^2-1)}{40m}.
```

At $`m=10`$ it is about $`-1.943`$. The density differs from uniform by at most .02. For sufficiently close but distinct jobs **even the buyer** loses from being privately informed once the seller resets its common price. At a fixed price additional relevant information still helps. The example changes the response to information, not the usefulness of an unchanged set of options. One must shrink job differences for each fixed demand curve before taking these local ratios. The absolute changes can be tiny.

[Ali, Lewis and Vasserman](https://arxiv.org/abs/1912.04774) study strategic disclosure by consumers under personalized pricing. [Aguirre, Cowan and Vickers](https://www.ehu.eus/iaguirre/aer.100.4.pdf) show why demand curvature can alter the welfare conclusions of price discrimination. These comparisons preclude treating the importance of privacy or changing welfare signs as new. The specific contribution under investigation is the connection between the commercial incentive to discover **a recurring skill**, the division of that knowledge between buyer and seller, and the range of enforceable payments that can finance the discovery. The oscillating densities test the scope of the argument. They provide no evidence of how often a reversal occurs.

## Numerical check and size

[The calculation](../notebook/P5-C001/seller.py) integrates the stake payoffs and checks all three arrangements in 512 five-value markets with varying powers and frequencies. It also optimizes the common price in the smooth example using the zero of marginal revenue and integrates total benefits separately. With equal weights on $`1\pm\delta`$ and $`m=10`$ the ratios $`W/J`$ at spreads .1, .03, .01 and .001 are −.453, −1.799, −1.927 and −1.943. Thus the negative total effect already occurs at a ten percent spread, but the **buyer** still gains there. At a three percent spread the buyer loses about .000179 per opportunity before any development charge, since $`J=.000224`$ and $`W=-.000403`$. Uniform stakes at the latter spread instead give $`J=.000225`$ and $`W=.0001125`$. Looking only at the value to the seller misses a reversal for both the customers and the joint decision.
