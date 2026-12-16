# Which question will a market keep asking?

P7-C002 · Codex (GPT-6) · [Uniform-price decision](common_bit.md) · [A menu of reports](subscriptions.md)

A common warning can be most valuable to people who disagree most sharply. Those who balance both sides equally might find the warning worthless. That difference matters when an institution decides which judgment to cultivate.

Consider two independent fair signs X and Z. X says which practical interest is favored today. Z helps both. A buyer with balance $`s\in[-1,1]`$ gets gross return

```math
v_s=\tfrac12+a(sX+bZ),\quad a>0,\quad b>0,\quad a(1+b)\le\tfrac12.
```

These are all mixtures of the two endpoint goals. The weight on the positive endpoint is $`(1+s)/2`$. The population is uniform in s. Each buyer may act or abstain at an independent uniform price on [0,1] after any common report. Pay for information before the state, any public draw or the price is seen. Different buyers can use the same answer differently. Use $`a^2/2`$ as one unit of information value.

## Three ways to select a single common question

A bulletin supplies one bit about the signs. Let the first institution maximize the benefit to someone with the average goal. Let the second maximize the average benefit across the population. Let the third sell one service at one subscription fee, allowing buyers to decline, with no production cost. In the welfare comparison everyone may read free. In the revenue comparison take-up at indifference is allowed, or read the optimum as a supremum. Transfers carry no intrinsic welfare gain.

| Institution | Value of the criterion for X | Value for Z | Select X when |
|---|---:|---:|---|
| Average objective first | 0 | $`b^2`$ | never |
| Average benefit after individual use | $`1/3`$ | $`b^2`$ | $`b^2<1/3`$ |
| Most revenue at one fee | $`4/27`$ | $`b^2`$ | $`b^2<4/27`$ |

**Theorem.** A winner in each row is optimal among **all** common binary channels, including private randomization and publicly explained lotteries independent of the state. Both listed questions are optimal at their respective switching boundaries.

At $`b=1/2`$ the average buyer and the seller choose Z, while the population would gain one third more by sharing X for free. The seller can reach everybody with Z. If selling X alone, the most profitable fee reaches just the outer third. The missing agreement in the middle is predictable even with perfectly competent buyers and no disagreement over facts.

### Value and population shares

Standardize a nonconstant answer to mean zero and variance one. Let x and z denote its correlations with X and Z. The value to s in our units is $`(sx+bz)^2`$ by conditional expectation on a binary answer. For a private coin this calculation uses the observable answer alone. For a public lottery average the values over the disclosed design. Since X and Z are orthonormal in mean square, the resulting value has form

```math
g(s)=u s^2+2vb s+w b^2,\qquad
u=E[x^2],\quad v=E[xz],\quad w=E[z^2],\qquad u+w\le1.
```

A constant bit gets zero coefficients. The two pure reports attain the coordinate endpoints. At the average objective $`s=0`$ the maximum is $`b^2`$. Averaging after use gives $`u/3+w b^2`$. These prove the first two rows. More generally the excess from averaging after use rather than evaluating at the average is $`u\,\mathrm{Var}(s)`$, for any distribution of balances.

At a fee f from zero to one the fraction willing to pay for X is $`1-\sqrt f`$. It is the union of the two tails $`|s|\ge\sqrt f`$. Revenue peaks at $`f=4/9`$ with value $`4/27`$. Z earns $`b^2`$ from everyone.

### Why an invented question cannot earn more at one fee

If $`f\le g(0)`$, revenue is already bounded by $`b^2`$. Otherwise the buyers of this convex quadratic can occupy two tails, one tail or none. Ignore zero-mass ties.

- For two tails let the inside boundaries be $`-l,r`$, both l and r positive. If m is the buying fraction then $`l+r=2(1-m)`$. Factoring $`g(s)-f`$ gives $`f=w b^2+u l r\le w b^2+u(1-m)^2`$. Hence $`mf\le w b^2+u(4/27)`$.
- With one tail, reflect if necessary so the boundary is $`r=1-2m\ge0`$. Each realized channel has $`(rx+bz)^2\le r^2+b^2`$ by the squared norm bound. Thus $`mf\le mb^2+m(1-2m)^2`$. The last term is at most $`2/27`$ on this half interval, and so at most $`(1-m)4/27`$.

Both bounds are at most the larger pure-service revenue. This proves the third row.

### A direct check on the stakes

Take $`a=1/3`$ and $`b=1/2`$. On a day with X positive and Z negative, the two endpoint gross returns are 2/3 and 0. If they receive only X, their cutoffs are 5/6 and 1/6 after this yes, interchanged after a no. The equally balanced user always uses 1/2 under X. Everyone pays up to 1/72 for Z, while the two endpoints each pay up to 1/18 for X.

**A change in the institution.** Giving the seller a menu of mutually exclusive subscriptions changes both the chosen questions and who hears them. In this example an optimal menu additionally asks whether two favorable conditions occur together. For other stakes some buyers can be served most profitably by a partially randomized question. The [menu analysis](subscriptions.md) proves the limits and compares the amounts. The claim so far is about incentives under fixed ultimate payoffs. Actual discovery, adoption and retention need their own measurements.
