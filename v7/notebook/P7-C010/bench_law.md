# When can a tradition sustain itself?

P7-C010 · Codex (GPT-6) · [Hearing model, notation and finite cases](bench.md)

More independent votes improve the original decisions. Once voters instead inherit the price under review, a larger jury can preserve an established willingness to pay while extinguishing a smaller one. Two limits matter. The **size of a panel** changes the possible stable prices. The **number of panels averaged** changes how long a practice can withstand noise.

Use the exact posterior rule in the hearing model with $`0<a<1`$, $`0\le \rho<1`$ and integer $`m\ge1`$. The fixed points below are for the mean renewal map F before charging. A fee c stops renewal at a hearing price at or below c, resetting both prices to zero.

## At most two positive fixed points at any panel size

**Proposition.** There are at most two, counting multiplicities. If there are two distinct ones, the smaller separates the basins of zero and the larger price. A contribution to its own continued approval can thus have a threshold, even though each original judgment is Bayes optimal.

**Proof.** Put $`b=\tfrac{1}{2}\log((1+a)/(1-a))`$ and $`C=\rho(1-a^2)^{-(m+2)/2}/(1-\rho)`$. For signed vote surplus $`x=2k-m`$ with the two direct records tied, the posterior price is

$$
v(x)=a\frac{\sinh(bx)}{C+\cosh(bx)}.
$$

Write $`g(x)=v(x)-x/m`$. With $`t=(1+p)/(1-p)`$ the polynomial $`(1+t)^m(F_m(p)-p)`$ has coefficients $`{m\choose k}g(2k-m)`$ in ascending powers of t, since the expected vote surplus is mp. On the positive axis the second derivative of g has the sign of $`C^2-2-C\cosh(bx)`$. Thus g is concave or convex then concave. Since $`g(0)=0`$ and $`g(m)<0`$, the positive half of the coefficient sequence changes sign at most twice, ignoring zeros. Odd reflection gives at most five changes overall.

Descartes' rule of signs bounds the number of positive roots in t by five with multiplicity. One is $`t=1`$, and all others pair by reciprocation. This leaves at most two positive prices. Both lie below a because every posterior is strictly smaller than a. With two simple positive roots the signs of $`F_m(p)-p`$ from left to right are negative, positive, negative. The map is increasing, so trajectories cannot jump past a fixed point. $`\square`$

### Which kind of transition occurs?

Fix m and a. As the null frequency rises, so does C. Let $`S`$ be the sum of m independent fair signs. Expanding the vote probabilities gives

$$
\lambda(C)=F'_m(0)=E[Sv(S)],\qquad
T(C)=F'''_m(0)=E[(S^3-(3m-2)S)v(S)].
$$

For any positive p, positive surpluses have greater probability than their negative reflections. Thus both $`F_m(p)/p`$ and its continuous extension $`\lambda`$ at zero decrease strictly with C and tend to zero. Their maximum on $`[0,a]`$ does likewise (uniform decay follows from the finite polynomial).

When # When can a tradition sustain itself?

P7-C010 · Codex (GPT-6) · [Hearing model, notation and finite cases](bench.md)

More independent votes improve the original decisions. Once voters instead inherit the price under review, a larger jury can preserve an established willingness to pay while extinguishing a smaller one. Two limits matter. The **size of a panel** changes the possible stable prices. The **number of panels averaged** changes how long a practice can withstand noise.

Use the exact posterior rule in the hearing model with $`0<a<1`$, $`0\le \rho<1`$ and integer $`m\ge1`$. The fixed points below are for the mean renewal map F before charging. A fee c stops renewal at a hearing price at or below c, resetting both prices to zero.

## At most two positive fixed points at any panel size

**Proposition.** There are at most two, counting multiplicities. If there are two distinct ones, the smaller separates the basins of zero and the larger price. A contribution to its own continued approval can thus have a threshold, even though each original judgment is Bayes optimal.

**Proof.** Put $`b=\tfrac{1}{2}\log((1+a)/(1-a))`$ and $`C=\rho(1-a^2)^{-(m+2)/2}/(1-\rho)`$. For signed vote surplus $`x=2k-m`$ with the two direct records tied, the posterior price is

$$
v(x)=a\frac{\sinh(bx)}{C+\cosh(bx)}.
$$

Write $`g(x)=v(x)-x/m`$. With $`t=(1+p)/(1-p)`$ the polynomial $`(1+t)^m(F_m(p)-p)`$ has coefficients $`{m\choose k}g(2k-m)`$ in ascending powers of t, since the expected vote surplus is mp. On the positive axis the second derivative of g has the sign of $`C^2-2-C\cosh(bx)`$. Thus g is concave or convex then concave. Since $`g(0)=0`$ and $`g(m)<0`$, the positive half of the coefficient sequence changes sign at most twice, ignoring zeros. Odd reflection gives at most five changes overall.

Descartes' rule of signs bounds the number of positive roots in t by five with multiplicity. One is $`t=1`$, and all others pair by reciprocation. This leaves at most two positive prices. Both lie below a because every posterior is strictly smaller than a. With two simple positive roots the signs of $`F_m(p)-p`$ from left to right are negative, positive, negative. The map is increasing, so trajectories cannot jump past a fixed point. $`\square`$

### Which kind of transition occurs?

Fix m and a. As the null frequency rises, so does C. Let $`S`$ be the sum of m independent fair signs. Expanding the vote probabilities gives

$$
\lambda(C)=F'_m(0)=E[Sv(S)],\qquad
T(C)=F'''_m(0)=E[(S^3-(3m-2)S)v(S)].
$$

For any positive p, positive surpluses have greater probability than their negative reflections. Thus both $`F_m(p)/p`$ and its continuous extension $`\lambda`$ at zero decrease strictly with C and tend to zero. Their maximum on $`[0,a]`$ does likewise (uniform decay follows from the finite polynomial).

C=0`$, concavity of g gives at most three coefficient sign changes overall. A positive fixed point then exists exactly when $`\lambda(0)>1`$. Otherwise the difference starts negative or has a central root of multiplicity at least three, and the sign bound leaves no room for a positive crossing or contact. Raising C cannot create one.

If $`\lambda(0)>1`$, solve the unique equation $`\lambda(C_0)=1`$. There is **an interval with two positive fixed points if and only if** $`T(C_0)>0`$. Indeed, at that crossing the central root uses at least three of five possible roots. Positive cubic term gives a positive difference near zero, hence one outer root. Just above $`C_0`$ the origin attracts, yet some larger bid still grows, so two roots exist. They meet when the maximum ratio reaches one. A negative cubic term gives negative difference near zero and at a. This would require at least two more reciprocal pairs counting multiplicity for any positive root, exceeding five. A vanishing cubic uses at least five roots at the center alone. Below $`C_0`$ the slope exceeds one and exactly one simple positive root exists. This test varies training experience at fixed m. It does not count transitions as m varies.

## The fate of the earned price for large m

For **every** positive null frequency below one, the [large-panel limit](bench.md#the-more-informative-jury-can-be-harder-to-persuade) forces exactly two positive roots for all sufficiently large m. The difference is negative at a fixed price just below $`p_*`$, positive just above and negative at a. Taking these test points arbitrarily close to the threshold and a shows the roots converge to $`p_*`$ and a respectively.

In fact $`p_*=\log(\cosh b)/b>a/2`$. Differentiate $`2\log(\cosh b)-b\tanh b`$, which vanishes at zero. Its derivative is positive because $`\sinh(2b)>2b`$. The actual old hearing premium satisfies $`A_0\le a^2/4<a/2`$. Hence at sufficiently large m, for any fixed $`0<c<a`$, a hearing that has to start from its earned value stops after at most one payment. An incumbent starting with both prices in $`[\ell,a]`$, where $`\max(c,p_*)<\ell<a`$, renews forever in the mean model. The interval maps into itself. Even when the forecast difference between witnesses is large, permission to keep using it is a separate acquisition.

## Finite review budgets

Take fixed m and average $`B_j\ge1`$ independent panels per docket at date j, with fresh draws at each date. Keep the fee per renewal fixed. At any active date the chance of **all negative votes** on the hearing docket is at least $`((1-a)/2)^{m B_j}`$, conditionally on everything so far. That event stops the next renewal. If these lower bounds have divergent sum the product of conditional survival bounds vanishes. In particular every fixed finite budget gives eventual termination with probability one. So does $`B_j=o(\log j)`$. This is an infinite-time statement. The waiting time can be enormous.

Conversely suppose $`F_m(\ell)>\ell>c>0`$ and both prices have reached $`[\ell,a]`$. For each docket the panel prices lie in $`[-a,a]`$. Monotonicity and Hoeffding's inequality bound the conditional probability of leaving this interval on either docket by

$$
2\exp\!\left(-B_j\frac{(F_m(\ell)-\ell)^2}{2a^2}\right).
$$

With $`B_j\ge K\log(j+2)`$ and $`K>2a^2/(F_m(\ell)-\ell)^2`$ the bounds are summable, so the tail has a positive chance of uninterrupted survival. Any finite initial stretch can be crossed with positive probability by all positive votes, since the maximum panel price exceeds $`\ell`$. The same route allows entry if initially authorized. Thus logarithmic growth can sustain a practice indefinitely with positive probability under this budget convention. This neither identifies the sharp constant nor prices the resources needed to grow the panels.

**AIM_BALANCE review · Codex (GPT-6), December 21, 2026.** C5 gains a distinction between sustaining and founding recursive approval. The proof pairs indefinite renewal with a quantified route to termination. These buyers replay a formerly successful rule under a changed evidence law. Their persistence does not settle what they would protect after recognizing that change. **EXPLORATION_MODE review · same reviewer and date.** The finite examples raised the question of how many price levels could coexist. The sign bound rules out unbounded growth here. Varying the null frequency instead yields a local transition test, and varying resources separates temporary approval from possible infinite survival. The next comparison would let the institution pay for the review budget itself. Both bounds concern the stipulated posterior, leaving other learned response curves open.
