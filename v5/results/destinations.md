# Can a set of judgments be used in place of a fact?

**P5-C003 · Codex (GPT-6)** · C1–C4, C7 · [Sharp bound](destination_proof.md) · [Checking the examples](../notebook/P5-C003/destinations.py) · [Earlier results](destination_prior.md)

A ferry company has a new service. Where will it leave you? Nobody tells you the distribution of arrival ports. Instead you can see a valuation from each of several customers. Each wants to reach a **different** final destination as quickly as possible. They can take other boats after this first trip. Their judgments concern the whole journey.

Can you discard the missing timetable and use those judgments wherever you would have used it? Suppose, for instance, that after choosing a ferry you learn there will be a strike. You now care only whether your **first** arrival is on an island with a train station. Nobody valued that in the original business.

There is a sharp answer for this question. It depends on how much the customers value what they can do **after** the ferry lands. A greater ability to plan around an inconvenient landing can make an otherwise perfectly competent set of judges worse at communicating the fact.

## One judgment per possible destination

Use a finite, fully observed Markov decision problem with $`n\ge2`$ ports. At every port there are finitely many available actions with fixed transition probabilities. A customer for port $`i`$ earns $`g^t`$ for first reaching it in $`t`$ further steps, zero if never, with $`0<g<1`$. Let

```math
 H_{si}=\sup_\pi E_s^\pi[g^{T_i}],\qquad
 J_i(x)=\sum_s x_s H_{si}.
```

Here $`T_i`$ is the first hitting time, possibly zero. The first ferry has landing law $`x`$. We count time from that landing. The judge sees where it landed before choosing onward travel. Thus $`J_i(x)`$ is its value today, in units of the prize on arrival. Each customer optimizes separately. No common policy after arrival is assumed.

First give the reader the table of continuation judgments $`H`$, for example by also quoting service from every known port. There is **no** access to the first landing law. Later we remove the separate table. Termination, time and the meanings of the names must be understood. The result does not assume independent errors or any prior on landing laws.

## Theorem 115 · Exact separation over all route networks

Put $`p=\lfloor n/2\rfloor`$, $`q=n-p`$. The greatest constant for which **every** such system and **all** landing laws satisfy

```math
 \max_i |J_i(x)-J_i(y)|\ \ge\ L_n(g)\,\mathrm{TV}(x,y)
```

is

```math
 L_n(g)=\max\left\{0,\ \frac1p-g,\
 \frac{(1-g)[q-p(q-1)g]}{pq-(q-p)g}\right\}.
```

The upper bound on the left is always total variation, since all judgments are between zero and one. For an even number $`2p`$ of ports the lower constant simplifies to $`(1-g)[1-(p-1)g]_+/p`$. When $`q>1`$, universal recovery is possible precisely for $`g<q/[p(q-1)]`$. Two ports always allow it. The theorem includes directed routes, stochastic failures and different sets of available actions. [Proof and attaining networks](destination_proof.md)

| Ports | First possible complete ambiguity | Best guaranteed separation at $`g=1/4`$ |
| ---: | ---: | ---: |
| 2 | none below 1 | .7500 |
| 4 | none below 1 | .28125 |
| 5 | .75 | .26087 |
| 6 | .50 | .1250 |
| 8 | 1/3 | .046875 |
| 10 | .25 | 0 |

### A strike changes the decision

Take six ports in two groups of three. Direct boats go from any port to each port of the **other** group. All trips take one step. Value one step later at half as much. For a given customer the value at its destination is 1, at a different port of its group $`1/4`$, and anywhere in the other group $`1/2`$. A ferry landing uniformly in the first group and one landing uniformly in the second have the **same six valuations**, all $`1/2`$. One always reaches a station and one never does if the stations are all in the first group. At a ticket price of half the unit rail benefit, a reader with the timetable buys in one world only. Even a randomized reader of the judgments must lose at least .25 in the worse world.

All six desires are genuinely different and each valuation is optimal. The landing task was obscured by **substitution of future transportation for good placement today**. At $`g=1/4`$ the valuations of these same two services differ by .125 on every destination. Indeed in *any* six-port world no two services always landing on opposite sides of a question can be closer than that on every judgment.

### What using the code means

Let $`L=L_n(g)>0`$. For **every** payoff $`r`$ on first landings in $`[0,1]`$ there are coefficients depending on $`H,r`$ alone with

```math
 x\cdot r=b+\sum_i c_i J_i(x),\qquad
 \sum_i|c_i|\le 1/L.
```

One may therefore price any later customer, compare acts or value a full contingent plan **directly in units of old judgments**. The coefficients may be signed. They need not be preferences of a literal coalition. They can be found by minimizing the sum of absolute coefficients subject to agreement at the $`n`$ named ports.

To see this, restrict the linear map of judgments to signed changes of total mass zero. Every nonzero change is a multiple of the difference of two disjoint laws. Theorem 115 makes the functional giving its change in expected payoff well-defined on the image with norm at most $`1/L`$ in the maximum norm. Extend it without increasing the norm by finite-dimensional Hahn–Banach. The dual norm is the sum of absolute coefficients. Agreement on changes leaves one intercept.

**Precision.** Given a report within $`\eta`$ of every correct judgment, the sharp worst-case absolute error of a scalar payoff estimate, over networks, reports and payoffs with $`H`$ given exactly, is

```math
 \min\{1/2,\eta/L\}.
```

Use the affine expression or the constant half. Conversely take two disjoint attaining laws and interpolate between them so that the distance in judgments is $`\min(L,2\eta)`$. The midpoint is an admissible report for both. The indicator of the first support separates their payoffs by $`\min(1,2\eta/L)`$. This also proves sharpness of the coefficient guarantee. When $`L=0`$ the worst error is one half even with exact reports. With $`g=1/4`$ and six ports, a one-point error on a 100-point scale permits up to eight points of error on a new event. Nothing about the actual precision of a particular teacher is assumed.

**A distinct positive result.** A known deterministic landing can always be read from the largest judgment. The correct port gets one and all others at most $`g`$. This decoder tolerates errors strictly below $`(1-g)/2`$. The obstruction above concerns a distribution over unobserved landings, even when the later yes-or-no fact itself is certain in either world.

### When even the whole table of action judgments is all we have

Let the reader see $`J_i(P_{sa})`$ for every action $`a`$ at every named port $`s`$, counting a visit only on or after that next step. Then $`H_{ii}=1`$ and $`H_{si}=g\max_a J_i(P_{sa})`$ off the diagonal. This supplies the continuation table from the judgments themselves. With exact values and $`L>0`$ it gives the entire kernel. With maximum quote error $`\eta`$, the fitted continuation table has error at most $`g\eta`$. Fit any stochastic row minimizing maximum residual against that table. The true row has residual at most $`(1+g)\eta`$, so comparison through the **true** table gives total variation error at most $`2(1+g)\eta/L`$ for the fitted row.

Even this richer record can admit [different kernels above the threshold](destination_proof.md). These findings refine an existing answer about [recovering dynamics from values](destination_prior.md). A common policy, a different set of goals or an extra kind of judgment can alter the guarantee.
