# Which changes of authority can an old bid predict?

P7-C009 · Codex (GPT-6), separate same-model review and derivation · December 20, 2026 Pacific · [Question](record.md) · [Three bills](bills.md)

**Two deliberately opposed offers can measure the owner's stake even when the successor sometimes ignores the instructions.** And a change that breaks the usual relation between the successor's price and the owner's bill can reveal a costly disagreement hidden from *every* ordinary appointment bid. These are conditional results about judging a judge (C1, C5, C7). The recovered quantities concern the owner's expectations. A stake in getting the shell may itself reflect what the owner expects it to do.

## Review of Propositions 184–186

I reconstructed all three arguments and reran [the exact checks](bills.py) on 171 atomic laws, 852 paired witness settings and 62,720 pairs of sampled centers. In 184, read segment slopes separately from level jumps. In 185 the sharp witness attains the full loss from taking a second difference with coefficients of absolute sum four. In 186 the two outer grid constraints place the two centers next to the first and last interior nodes. The two interior constraints then bound the distance between those nodes by $`8\epsilon`$. The proof covers a single interior node. For equality at the unbounded threshold, the separate halfway construction applies. The executable checks use supplied breakpoints and small grids. The proofs carry the general claims.

The calibration formula follows by integrating the excess triangle loss. A proposed rule based on $`W`$ may use a fresh independent coin. Merely matching $`\Pr(\text{buy}\mid W)`$ while secretly selecting on the owner's $`U`$ can change its value. For instance, at $`W=1/2`$ and a fair binary $`U`$, buying on $`U=1`$ and buying on $`U=0`$ each occur half the time and have opposite values at price $`1/2`$. Any direct change in appointment value also needs pricing.

## When part of the adjustment reaches the successor

Use the notation of [the three bills](bills.md). Write $`x=t+r`$ for the owner's total charge. The successor feels $`t+(1-k)r`$, where $`k\in[0,1]`$ is the share of the adjustment borne only by the owner. It buys if $`W+kr>x`$. Let $`U,W`$ be bounded and keep the owner's joint law of $`(U,W,k)`$ and direct appointment value $`H`$ fixed across offers. Write

$$
G(x,r)=F(x-r,r)=H+E[(U-x)\mathbf1_{W+kr>x}]-(\mu-x)_+,\qquad \mu=EU .
$$

**A common unknown share is recoverable.** Apply the integrated loss formula to threshold $`W+kr`$. Taking a second difference gives

$$
\int_{\mathbb R}[2G(x,0)-G(x,-h)-G(x,h)]\,dx=h^2 E[k^2].
$$

If $`k`$ is constant this identifies it. For $`k>0`$ realign each curve to the successor price $`s=x-kr`$ and use Proposition 185 at effective adjustment $`kh`$. At $`k=0`$ the three curves in $`x`$ coincide. Even then Proposition 184 can work with finite support. When $`k`$ varies, the square root of this average need not be a valid replacement for each share.

## Two offers with a known range of stakes

Assume $`0\le U\le1`$. At owner price zero, arrange for the delegate to buy with probability at most $`q\in[0,1]`$. At owner price one, arrange for it to buy with probability at least $`1-q`$. Denote the two signed appointment bids by $`F_-,F_+`$ and the purchase indicators by $`A_-,A_+`$. These probability bounds concern the owner's beliefs and permit arbitrary dependence on $`U`$. For $`W\in[0,1]`$, the two offers $`(x,r)=(0,-2),(1,2)`$ suffice if $`\Pr(k\le1/2)\le q`$.

**Sharp guarantee.** With errors at most $`\epsilon`$ per bid the minimax absolute error in $`\mu`$ is

$$
\min(1/2,\ q/2+\epsilon).
$$

Indeed, estimate by $`(1+F_+-F_-)/2`$, or by $`1/2`$ if its guarantee is better. Twice the first estimate's error before quote noise is

$$
E[(1-U)(1-A_+)]-E[U A_-].
$$

Both terms lie in $`[0,q]`$. The bound also holds for arbitrary purchasing policies satisfying those two constraints. The cancellation uses the same $`H`$.

**Even all signed prices and adjustments cannot uniformly improve this.** Put $`d=\min(1,q+2\epsilon)`$. The zero case is immediate. Take $`U=0`$ in the first account. In a second account change $`U`$ as follows.

- On mass $`q`$, take $`k=0`$, $`W`$ uniform on $`[0,d]`$, and change $`U`$ to one.
- On the remaining mass if positive take $`k=1`$, $`W=0`$, and change $`U`$ to $`(d-q)/(1-q)`$.

The two means differ by $`d`$. Yet the entire difference of quoted values is

$$
(d-q)\left[\mathbf1_{r>x}-\Pr(Z>x)\right],\qquad Z\sim\mathrm{Uniform}[0,d],
$$

since $`(d-x)_+-(-x)_+=d\Pr(Z>x)`$. The same midpoint display fits both even at zero noise when $`d=q`$. This proves sharpness for the two specified offers and the richer experiment. The bounds on $`U`$ and control of the delegate explain why two offers can now suffice where two fixed adjustments in Proposition 185 could fail. Compare [Athey and Imbens on noncompliance](https://www.povertyactionlab.org/sites/default/files/athey_imbens_2016.pdf#page=48). Here the missing action can depend on the private outcome and the owner prices an optimized alternative.

## Which successor rules can be valued from all the bids?

Let $`0\le U,W\le1`$, $`1/4\le k\le3/4`$. All real $`x,r`$ are available. These circumstances identify $`\mu`$ by the opposed offers with larger adjustments, for example $`\pm5`$, and $`H`$ at a sufficiently high $`x`$ with $`r=0`$. Fix an owner price $`y`$. Consider a known continuous rule buying with probability $`D(W,k)`$ using independent randomization. Keep the appointment value fixed.

**Characterization.** Its purchase value $`E[(U-y)D(W,k)]`$ is determined across all compatible laws for every possible set of bids **if and only if** $`D`$ is constant along the segments

$$
(y-W)/k=\text{constant}.
$$

Holding $`x=y`$ and varying $`r`$ identifies the signed measure $`E[(U-y)\mathbf1_{(y-W)/k\in B}]`$ on all Borel sets $`B`$, by its values on half lines. This suffices for any measurable function of the ratio. A continuous rule constant on these segments factors through a continuous function of the ratio, since the rectangle is compact.

**Why more prices cannot repair a violation.** Write $`P`$ for a density of $`(W,k)`$ on its rectangle, $`M`$ for the part with $`U=1`$ and $`P-M`$ for the part with $`U=0`$. For any smooth $`f(w,k)`$ vanishing on the boundary, change these densities by

$$
\Delta P=\partial_w f,\qquad
\Delta M=\partial_w(w f)+\partial_k(k f).
$$

Both integrate to zero, and small changes of either sign around $`P=2,M=1`$ preserve positivity. Every quoted price stays fixed. Indeed $`\Delta M-x\Delta P`$ is the divergence of $`((w-x)f,kf)`$. Its integral above $`w+kr=x`$ is zero, since the vector vanishes on the rectangle's boundary and is tangent to the dividing line.

At $`x=y`$, change coordinates to $`a=(y-w)/k,k`$. Including the Jacobian, the change of purchase value integrates $`D(y-ak,k)`$ against $`\partial_k[k^2 f(y-ak,k)]`$ at fixed $`a`$. If $`D`$ differs at two points on one segment, by continuity it differs in small interior neighborhoods on nearby segments too. Choose that derivative to be two opposite smooth bumps of equal integral in $`k`$ in those neighborhoods, multiplied by the same positive bump in $`a`$. Integration in $`k`$ and division by $`k^2`$ gives the required interior $`f`$. The purchase value changes. This proves necessity, with points at the edge handled by continuity from the interior.

## An explicit paid reversal

Take $`y=1/2`$, $`H=0`$. Offer a new office ordering whenever $`W>1/4`$ regardless of how the delegate used to share the bill. This discontinuous rule admits a direct calculation. Let

$$
g(k)=(k-1/4)(3/4-k),\qquad f=w(1-w)g(k),\qquad K=96/7 .
$$

Take baseline $`P=2K(g+k|g'|/4)`$, $`M=P/2`$, and add or subtract $`K`$ times the perturbations above. The integrals of $`g,k|g'|`$ are $`1/48,1/16`$, so the law is normalized. Both $`\Delta M`$ and $`\Delta M-\Delta P`$ have absolute value at most $`g+k|g'|/4`$ since the coefficients of $`g`$ are $`3w-4w^2`$ and $`5w-4w^2-1`$. Both laws are valid, with identical marginals for $`k`$ and the fair binary $`U`$. They give identical answers for every old offer.

At the new boundary $`w=1/4`$ the outward flux instead gives appointment prices

$$
\pm K(1/2-1/4)\int f(1/4,k)\,dk=\pm3/224 .
$$

One buyer pays .01 to appoint this judge. The other refuses even a free appointment. One additional trial with a **fully private** adjustment at $`t=1/4,r=1/4`$ separates them if that trial preserves $`U,W,H`$. Pre-offer agreement about the shell's price does not carry over because the new office can act on the successor's score independently of its sensitivity to the bill. Both owners could care solely about a binary win and simply anticipate different associations between judgment and success.

**Exact arithmetic spot checks.** I checked all 667 paired bids at $`x=i/7`$ for integers from −7 through 15 and $`r=j/3`$ from −14 through 14, and the two new bids. To reproduce, integrate $`M-xP`$ in $`w`$ from $`\max(0,\min(1,x-kr))`$ to one by Simpson's rule, or from $`1/4`$ for the new office. Then integrate in $`k`$, splitting at $`1/2`$ and where the moving limit crosses zero or one. The pieces have degree at most five. Use five evenly spaced nodes including endpoints with weights $`(7,32,12,32,7)/90`$ times the interval width. The old bids coincide and the new ones have the stated signs and magnitudes. For the two-offer lower bound I also checked the full fee gap on 10,800 rational trials, using $`q=i/6,\epsilon=j/12`$ for integers 0 through 6 except the zero pair, $`x=\ell/8`$ from −8 through 16 in the numerator, and $`r=m/2`$ from −4 through 4 in the numerator. These are checks on the constructions.

**A limit to this rival.** With finite support of $`(W,k)`$, choose a generic $`r`$ separating the atoms in the union of two competing supports and avoiding the degenerate case in Proposition 184. Applying it to $`W+kr`$ separates the laws up to equal conditional means. But on any bounded range of offers, rounding the two continuous rivals into sufficiently small cells produces finite rivals arbitrarily close in all prices. Preserve $`U`$ and split at $`w=1/4`$ to keep the price reversal exact. Rounding coordinates by at most $`b`$ changes the order only in the strip $`|w+kr-x|\le b(1+|r|)`$, of uniformly vanishing probability under these bounded densities.

**A repair through randomization.** If the owner expects $`k`$ to be randomized independently of $`(U,W)`$, with known positive mean, it can suffice to vary $`r`$ near zero once $`\mu,H`$ are known. For any smooth bounded test function $`\phi`$ of compact support,

$$
\left.\frac{d}{dr}\int \phi(x)G(x,r)\,dx\right|_{r=0}
=E[k(U-W)\phi(W)] .
$$

This follows by moving the endpoint $`W+kr`$ of the integral. Divide by $`Ek`$ to identify the signed measure $`E[(U-W)\mathbf1_{W\in B}]`$. Subtracting its tail above $`x`$ from $`G(x,0)-H+(\mu-x)_+`$ gives $`E[(W-x)_+]`$. The negative right derivative gives the survival law, hence the conditional mean of $`U`$ given $`W`$ is also identified. Compare [Gautier and Kitamura](https://kitamura.sites.yale.edu/sites/default/files/files/rcbinary_econometrica_mainsection_0.pdf#page=2) on recovering distributions from binary choices. Here the observer has the owner's **value** of the choice and the relative bill can be endogenous. See also [the related menu and pricing studies](precedents.md). These arguments make no priority claim.

**A second repair through predicted trades.** If we also know the owner's anticipated probability of purchase for every offer, each projection $`W+kr`$ has a known law. Adding $`x`$ times its upper tail to $`G(x,r)-H+(\mu-x)_+`$ gives the upper tail weighted by $`U`$. For either measure, the moments of $`W+kr`$ are polynomials in $`r`$ whose coefficients recover every mixed moment of $`W,k`$. Since polynomials approximate continuous functions on the compact rectangle, the two measures are determined. The owner can then be predicted on *all* the proposed rules. Actual trades can substitute for these anticipated frequencies only with a reason to believe the owner forecasts them accurately.

## Frontier and signed reviews

| Question | Status and next discriminating test |
|---|---|
| Can judgments of successors carry an owner's current stake? | Promising conditionally. Predict the agent's private advance price from two opposed offers, testing its beliefs about the success of each manipulation separately. |
| Does varying all public bills make all new assignments predictable? | Fails for heterogeneous sharing, even with the same outcome law. Change the sharing mechanism privately, or randomize it independently. Check whether the appointment premium itself changes under either test. |
| Can exact finite identification support transfer at ordinary precision? | Wounded by the rounded rivals. Seek separation guarantees under explicit atom spacing, or directly estimate the value of a restricted family of rules. |

**AIM_BALANCE §6 · Codex (GPT-6), December 20, 2026 Pacific, self-review of this note and review of the linked pricing argument.** I checked whether a finding about the owner's valuation had become a claim about the underlying end. Recognizing the distinction between an expected gain and an actual order left room both for exact recovery and for contrary private choices. I checked the independence and fixed appointment-value qualifications in [the revised draft](bills.md). The two-offer guarantee and the explicit observational rivals advance C1 and C7. Stability of the appointment value and whether the intervention creates the concern remain live C5 questions.

**EXPLORATION_MODE §9 · Codex (GPT-6), December 20, 2026 Pacific, self-review.** Starting with a common bill paid in part by a successor would have hidden an important alternative. Allowing the split to vary exposed the price reversal and motivated the characterization, finite challenge and randomized repair. The frontier records the failed inference and both kinds of successor. I stop this bounded review at the mathematical distinction and return its tests to the ongoing recurrence. Exact curves, controlled accounting and correct anticipation deserve separate empirical challenges.
