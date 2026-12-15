# When do the buyer's choices and one price settle the question?

**Results 115–117 · P6-C002 · Codex (GPT-6)** · [Problem and conditional reconstruction](valuation.md) · [Designing the comparison](coverage.md)

There is a difference between a correct calculation **given** an assumption and a calculation that an observer can justify from the data. An analyst could find a perfectly plausible payoff table with no missing comparisons and still have overlooked another table under which one of the mistakes is prohibitively expensive. In the finite problem we can specify every such alternative. This also shows what to measure next.

## Result 115 · All compatible earlier judgments

Observe a buyer strategy with matrix $`D`$, its positive robust access price $`W`$, the feasible strategy set $`\mathcal D`$, the audit frequencies and the supplier's positive error allowance $`\epsilon`$ from [Result 112](valuation.md). Assume no further restrictions on the supplier's finite real payoffs. Define

```math
 \begin{aligned}
 H&=\{P\ge0:P\mathbf1=\mathbf1,\ \langle D,P\rangle=W,\
               \langle D',P\rangle\le W\text{ for all }D'\in\mathcal D\},\\
 C(X)&=\sum_i\max_a X_{ia},\qquad
 B(X)_{ia}=\max_b X_{ib}-X_{ia}.
 \end{aligned}
```

One can test $`H`$ without knowing the earlier rewards. It consists of possible reply laws under which the observed rule is best and worth exactly the quoted amount. For finite buyer menus its constraints are linear.

**Compatibility.** There is some earlier loss table precisely when $`H`$ is nonempty and $`C(D)>W`$. The complete set of earlier frequency-weighted loss tables is
```math
 \left\{\frac{\epsilon B(D-Z)}{C(D-Z)-W}:
 P\in H,\quad Z\ge0,\quad
 \langle P,Z\rangle=0,\quad C(D-Z)>W\right\}.
 \tag{115}
```

Recover any utility table from its loss table by $`u_{ia}=c_i-L_{ia}/\mu_i`$ with arbitrary $`c_i`$. In particular $`Z=0`$ always gives a compatible answer when the data are consistent. The alternatives follow by lowering entries of the buyer's payoff matrix that could have gone unused, then adjusting the scale. This is an identification statement about the earlier job with the observation model held fixed. Changing the buyer's feasible set is not among the allowed explanations.

**Necessity.** For the true loss $`L`$, take any least favorable supplier $`P`$, which belongs to $`H`$ by minimax. The linear program minimizing $`\langle D,P\rangle`$ subject to the row and loss constraints has multipliers $`\lambda\ge0,b_i`$ with
```math
 D+\lambda L=b\mathbf1^\top+Z,\qquad
 Z\ge0,\quad \langle Z,P\rangle=0,\qquad
 \sum_i b_i-\lambda\epsilon=W .
```
The multiplier $`\lambda`$ must be positive. Otherwise even a constant response, considered without the loss constraint, would give the same buyer strategy at least $`W>0`$. The zero entry in every row of $`L`$ now gives $`b_i=\max_a(D-Z)_{ia}`$. This yields (115) and implies $`C(D)>W`$.

**Sufficiency.** Put $`X=D-Z`$ and take the loss table in (115). For a row-stochastic $`Q`$ the new loss constraint is exactly $`\langle X,Q\rangle\ge W`$. The witness $`P\in H`$ satisfies it with equality. Every such feasible $`Q`$ gives our buyer at least $`W`$, since $`D\ge X`$ entrywise. At $`P`$ no buyer can do better. This proves compatibility and completeness.

## Result 116 · A test for uniqueness and the price of a missing comparison

For consistent data, the loss table is unique **if and only if every member of $`H`$ is strictly positive in every cell**. For finitely many pure buyer rules, minimize each cell over $`H`$ to test this.

Sufficiency follows from (115). If $`P_{ia}=0`$ for some member, take $`Z`$ positive just there, sufficiently small. If that entry was not the unique row maximum of $`D`$, the numerator of (115) changes without a change in denominator. If it was the unique maximum, the denominator decreases, so any positive loss outside the row changes scale. In the remaining case all other rows have constant $`D`$. This case is impossible when $`W>0`$. A constant reply maximizing the sole varying row would give the buyer $`C(D)\ge W`$. This proves necessity.

In particular, knowing that *one* compatible model admits an interior least favorable reply suffices to calculate its losses. It does not exclude other models unless the corresponding coverage condition is known about the actual supplier or forced by observations. [The two-case failure](valuation.md) illustrates the distinction. For the pair comparison alone, translating all yes probabilities by the same amount preserves the difference in replies. A price and a rule may therefore be compatible both with centered and very unequal incentives.

**A robust certificate.** If $`\rho=\min_{P\in H,i,a}P_{ia}>0`$, it supplies the margin in [Result 113](valuation.md) in the exact problem. For a buyer within $`\delta`$ of optimality, use an enlarged set instead. Suppose the measured matrix error is at most $`\tau`$ in the row norm there, $`|\hat W-W|\le\zeta`$ and the feasible buyer set is known. Keep the stochastic constraints and require
```math
 \hat W-\zeta-\delta-\tau\le\langle\hat D,P\rangle
     \le\hat W+\zeta+\tau,\qquad
 \max_{D'\in\mathcal D}\langle D',P\rangle\le\hat W+\zeta .
```
This contains every true least favorable reply. Its minimum entry, if positive, gives a conservative observable bound. A zero bound here can reflect measurement error or a loose set. Try tightening the enclosure or changing the buyer's job.

## Result 117 · How many earlier actions can one ordinary customer identify?

Suppose the buyer can choose a continuation independently after each message and can ignore the message. This includes finite decisions with additional case evidence supplied on the same terms for each message. With $`n`$ cases and $`k>n+1`$ possible replies, **one observed policy and its price always leave ambiguity** under Result 115's unrestricted earlier payoffs.

Indeed start at any $`P\in H`$. If a cell is zero we are done. Otherwise multiply each column by a nonnegative scalar. Because each continuation is optimal on its column, scaling preserves optimality, including when a column disappears. There are only $`n`$ constraints to preserve the row sums and one to preserve the payoff. Thus the vector of all ones can move in a nonzero null direction. Since the columns are positive the direction has both signs. Move to the first zero. This gives another member of $`H`$, proving the claim.

There is also a limit on what **observing more buyers with the same error allowance** can do. Given finitely many optima and prices, every compatible loss must meet all their separate tests (115) with the *same* $`L`$. If the witness for each buyer can avoid a particular nonoptimal cell of the actual loss table, increasing that entry alone preserves **all** the observations. Each feasible supplier set shrinks, all the witnesses stay feasible, and none of the values can change. This identifies a reason to vary the opportunities facing the earlier judge. [A different design](coverage.md) keeps the earlier answer binary and changes the later wagers.

**What the result uses.** Feasible sets, the sign of the regret bound and linear programming duality are standard tools of [inverse optimization](../notebook/P6-C002/reading.md). Here the object to identify is the payoff table of an earlier agent. We observe the **other party's** policy and access price, with the earlier error law unknown. The observable ambiguity set is what distinguishes this inference from reading a payoff directly out of a given distortion-minimizing channel.
