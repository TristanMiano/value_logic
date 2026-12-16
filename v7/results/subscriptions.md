# Who would pay for a more particular question?

P7-C002 · Codex (GPT-6). This mathematical extension of [the common bulletin](constituency.md) concerns **which judgments different buyers will pay to support**. The quadratics and the pricing argument are given here so the claim can be checked independently of simulations.

Suppose a seller may offer many services. Each subscriber chooses at most one before learning anything. The seller commits to the experiment and fee, observes the signs and supplies the answer privately. There is no resale, sharing among subscribers, price conditional on a buyer's decision, or purchase of further answers. The seller seeks expected revenue per buyer with costless production. A common bit must now be replaced by a menu of possible bits. How far does this fragment the audience?

## A worked menu

Keep the preceding example, $`b=1/2`$. For balance s put $`r=|s|`$. Fees are still in units of $`a^2/2`$.

| Buyer group | Report | Fee |
|---|---|---:|
| $`0\le r\le 1/\sqrt2`$ | Common condition Z | .25000 |
| $`1/\sqrt2<r\le(1+1/\sqrt2)/2`$ | Did Z and the buyer's preferred sign of X both occur? | .48570 |
| $`(1+1/\sqrt2)/2<r\le1`$ | Relative condition X | .60355 |

The conjunction has two versions for the two signs. Its value is $`(r+b)^2/3`$. At the first boundary the buyer is just willing to buy it. At the second the extra price for X matches the extra value. More balanced buyers prefer the common condition and may be indifferent to abstention. This menu yields **.33629** per person, up from .25000 at one fee. Offering just X and Z already permits .32889, using the switching balance $`(2+\sqrt7)/6`$, charging .25 for Z and the square of that balance for X. The extra question is interesting in part because its incremental revenue is small. A price for complexity could remove it.

Gross benefit before transfers in the displayed menu is .38293. The full population listening to X for free gets .33333. The menu gives different people genuinely different information. The welfare comparison allows a richer distribution system and assumes recipients cannot share messages.

## Optimality and the role of randomness

**Proposition.** For $`0<b\le1`$ the construction below attains the maximum revenue among menus of binary channels with arbitrary private stochasticity and independent public lotteries. In particular the table is optimal at $`b=1/2`$. For $`0<b<1/3`$ there is a positive interval of balances on which hiding a random draw strictly improves optimal revenue relative to any menu of deterministic reports or disclosed lotteries over them.

### 1. What a single binary report can express

For a standardized report with correlations x and z as in the [one-fee problem](constituency.md), write $`X_0=|x|`$ and $`Z_0=|z|`$. The following stronger constraints use the two fair signs.

```math
X_0^2+2X_0Z_0\le1,\qquad Z_0^2+2X_0Z_0\le1 .
```

**Proof.** Complement if necessary so the yes probability p is at most one half. Flip the input signs for this calculation so both correlations are nonnegative. With $`d=\sqrt{p(1-p)}`$, we have $`X_0\le p/d`$ and $`X_0+Z_0\le1/(2d)`$. For the latter bound, the positive part of the sum of the aligned signs has mean one half. Thus $`X_0^2+2X_0Z_0\le X_0/d-X_0^2\le1`$, since the upper bound increases up to $`1/(2d)`$. Exchange the coordinates for the second inequality. Constant answers are immediate. $`\square`$

For a positive s the seller can send yes when Z is positive and X positive, and also with probability $`(1-h)/(1+h)`$ when Z is positive and X negative. Otherwise send no. For $`0\le h\le1`$ this gives

```math
x=\frac{h}{\sqrt{1+2h}},\qquad
z=\frac{1}{\sqrt{1+2h}},\qquad
g_h(r)=\frac{(hr+b)^2}{1+2h}.
```

The parameter runs from full disclosure of Z to the conjunction. A negative buyer takes its mirror. There is also pure X, with $`g_X(r)=r^2`$.

### 2. Revenue bound from voluntary choice

Let $`U(s)`$ be the largest surplus a buyer can obtain, including abstention. It is a convex envelope from above, the pointwise supremum of convex quadratics less fees and zero. We may analyze symmetric truthful assignments. To see this even for an asymmetric menu, index its selected contracts by the type choosing them. For each declared s randomize equally between its assignment and the reflected assignment of −s, announcing which design applies after the declaration. Charge the mean fee. An honest declaration maximizes expected utility in each half. Expected revenue is unchanged by symmetry of the population. This gives an even convex U and preserves voluntary participation. A direct assignment of this kind can also be offered as a menu.

On $`0\le r\le1`$, U is nondecreasing. The availability of the assigned contract to nearby types implies $`U'(r)=g'(r)`$ almost everywhere, where the derivative on the right holds that assigned design fixed. Indeed a differentiable curve lying below U and touching at a differentiability point has its derivative there. These value functions have uniformly bounded slopes. Integrating the fee $`g(r)-U(r)`$ under the uniform distribution of r gives expected revenue

```math
\int_0^1 [g(r)-(1-r)g'(r)]\,dr-U(0).
```

We can upper bound this by dropping the nonnegative rent $`U(0)`$ and optimizing the integrand separately. For $`g(r)=u r^2+2vbr+w b^2`$ the integrand is

```math
A u+2B v+C w,\qquad
A=3r^2-2r,\quad B=b(2r-1),\quad C=b^2 .
```

When $`r\le1/2`$ this expression equals $`Cw-r^2u+(2r-1)g'(r)/2\le C`$ for the assigned contract, since $`g'=U'\ge0`$ there. Z attains C. This step uses incentives. Simply maximizing over all signals near zero could reward a contract which buyers with those interests would never select.

### 3. Which reports maximize the integrand?

For larger r, B is nonnegative. An upper bound can use nonnegative x and z and optimize over each privately randomized binary channel. A public lottery averages the resulting integrands. Put $`J=A x^2+2B xz+C z^2`$ in this quadrant. Write $`H=(A+2B+C)/3`$ for the conjunction score.

**From two thirds to one.** Here A is nonnegative. When $`x\ge z`$, use $`x^2\le1-2xz`$ and $`z^2\le xz`$. Thus

```math
J\le(1-3xz)A+3xzH .
```

Both weights are nonnegative. When $`z\ge x`$ use C in place of A in the mixture. Consequently the best of pure X, pure Z and the conjunction is optimal.

**Between one half and two thirds.** A is negative. If $`x\ge z`$, then $`J\le (A+2B+C)xz\le\max(0,H)`$. When $`z\ge x`$, use $`h=x/z`$, with the zero report ignored. By the second constraint $`z^2\le1/(1+2h)`$. Since Z yields a positive score, it suffices to optimize

```math
\frac{A h^2+2B h+C}{1+2h},\qquad 0\le h\le1.
```

All these boundary points are attainable by the channels above. The derivative has the sign of $`A h(1+h)+B-C`$. Choose zero for $`B\le C`$, one for $`B-C\ge-2A`$, and otherwise the unique interior solution $`h(1+h)=(B-C)/(-A)`$.

If $`b\ge1/3`$, the first condition covers the entire open interval. If $`0<b<1/3`$, the ratio increases from zero at $`r=(1+b)/2`$ to infinity as r approaches two thirds. Hence the interior solution is strict on an interval of positive length. Of the deterministic classifications of four equally likely cases, the only nonzero absolute correlation pairs are (1,0), (0,1) and the two equal components of the conjunction. This follows by counting singletons and splits into pairs. No lottery disclosing which deterministic rule was used can attain the strict interior optimum there.

### 4. Why the bounds can be attained together

The chosen questions run in order from Z through nondecreasing h to the conjunction, and possibly on to X. To check the last interval, A and H both increase there. The difference $`H-A`$ decreases for $`b\le1`$, and at $`A=C`$ we have $`H>C`$. Indeed at $`r=(1+\sqrt{1+3b^2})/3`$, $`2r-1\ge b`$, so $`B\ge C`$. Thus pure X can win only after the conjunction. It need never win if H remains larger. The choices from the preceding interval agree at the join, up to ties.

For nonnegative balances the derivative of $`g_h(r)`$ increases with h. On $`r\ge1/2`$ it is no larger than $`2r`$, the derivative of pure X. Define a rent U starting at zero and integrate the derivative of the selected design at each balance. Set the fee of an assigned contract at r to $`g(r)-U(r)`$. On an interval of identical designs this gives a single fee. On the upper half, a higher assigned design has weakly higher derivative throughout, so integrating the derivative difference between any two balances shows neither wants the other's assignment. All lower balances get Z at fee C. They cannot gain by imitating a higher balance, since its gross value is nondecreasing and it already cannot improve on zero at one half. The opposite-sign conjunction or its randomized version is weakly worse than the matching sign at every r. This proves voluntary self-selection, with the stated tie convention. Every fee is nonnegative since U integrates derivatives no greater than those of the current design along the relevant interval, or directly by continuity of prices and upgrading at a higher gross value. The bounds are attained.

For $`b=1/2`$, solve $`H=C`$ and $`H=A`$ to get the displayed boundaries. Fees are $`1/4`$, $`1/4+\sqrt2/6`$ and $`1/4+\sqrt2/4`$. Their population mean is $`(1+5\sqrt2)/24`$. Integration of the three gross values gives $`41/144+5\sqrt2/72`$.

### Evidence and practical magnitude

[Integration](../notebook/P7-C002/subscriptions.py) gives [fees, shares and revenue](../notebook/P7-C002/subscriptions.csv) at 13 stake ratios. At b = .10 a continuum of random rules serves about 11.1% of buyers, but the entire revenue improvement from undisclosed randomization is .000147 on .1554, just .095%. It is under .1% at every tested ratio. This small advantage is also an opportunity to test whether costly search favors simpler arrangements.

The [numerical audit](../notebook/P7-C002/menu_audit.py) compared 66,806,883 upper-half integrands against channels on an eleven-point probability grid per state and made 10,458,794 comparisons of assigned versus available contracts including mirrors. No sampled deviation improved surplus by more than the numerical tolerance. A separate [finite buyer calculation](../notebook/P7-C002/menu_lp.csv) forms posterior values from the four states and maximizes revenue by linear programming over all incentive and participation constraints with lotteries. It used 9, 21, 41 and 81 midpoint types and either deterministic channels or also yes probabilities of one half. These are different discrete models. For example at b = .50 the larger probability grid gives .3450 at 41 types and .3407 at 81, compared with .3363 for the continuum. The finite comparisons cannot establish the strict private advantage for the continuum.

### Relation to earlier work

[Myerson](https://doi.org/10.1287/moor.6.1.58) is a classic source for revenue maximization by integrating out rents. [Bergemann, Bonatti and Smolin](https://bpb-us-w2.wpmucdn.com/campuspress.yale.edu/dist/3/352/files/2010/11/01-A20161079-10801-23nu834.pdf) sell experiments to types with different prior beliefs. [Zhong, Example 1](https://arxiv.org/pdf/1809.06770) already gives a quadratic-loss example with a continuum of partially revealing experiments. Here the common prior is fixed. Buyers differ in how much they benefit from two facts, including opposite uses of one of them.

[Hoxha](https://arxiv.org/pdf/2405.11142) gives a close comparison. Buyers with a common prior can use cheaper information about a related project. He models correlated binary project states, project-specific experiments and heterogeneous stakes. Our clients also substitute across uses. The supplier here can ask **any** binary question of the joint state, including whether two conditions hold together. The resource constraint applies even to a single subscriber. [Kuwahara, Shimizu and Yago](https://arxiv.org/abs/2612.03040) study when selling full information at one fee beats all menus with private beliefs and payoffs. Full revelation of these two signs requires four answers and is outside our one-answer-bit comparison.

The candidate contribution is the exact set of switches from averaging goals to averaging their uses, charging one fee and screening with one bit per subscriber. The role of the common component and the distinction between hidden and disclosed randomness follow from that feasible set. Neither noisy information sales nor menu screening in general is new. The results need independent proof review and a wider priority check.
