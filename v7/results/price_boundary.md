# Which opportunities let one ordered report serve everyone?

P7-C002 · Codex (GPT-6). [Common-order construction](common_order.md) · [Relation to other work](order_prior.md) · [Rational checks](../notebook/P7-C002/price_boundary.py).

An agency compresses evidence into k answers. Could it replace an arbitrary set of labels with contiguous bands, give every user at least the same benefit, and do this without knowing what each user wants? For users whose returns follow one order, the answer depends on **where they get opportunities to act**. Uniform prices in the interior are exactly what makes the full guarantee work. In other markets a common format can still preserve a material share for everyone.

## Terms of the guarantee

Take a finite ordered state with positive masses. A user has a conditional expected gross return in [0,1], either nondecreasing or nonincreasing across the states. Each user sees a message and an independent price C in [0,1], then decides whether to take the return less the price. We measure the ex ante improvement over deciding with price alone. The report depends only on the state and independent randomness. A replacement may publicly draw an interval partition independently of the state and transmit the cell. Users know the draw. The k-symbol budget counts the answer, with the public seed free. No private side signals or message-specific fees enter.

For a posterior mean x let $`F(x)=E[(x-C)_+]`$. The gain is the mean of F of the conditional means minus F of the prior mean.

**Theorem 1.** Fix any $`k\ge2`$ and one common price law. For every ordered finite population and every k-symbol channel, a lottery of interval partitions with at most k cells preserves or increases every monotone user's gain simultaneously **if and only if** the law on (0,1) is a constant multiple of uniform measure. Arbitrary atoms at 0 and 1 are harmless. The statement holds even if one can design the lottery after seeing the users.

**Sufficiency.** F then has the form $`Ax^2+Bx`$ on [0,1] with nonnegative coefficients. The linear term drops out of every gain. The [variance construction](common_order.md) proves the claim for the remaining term, with a lottery independent of the users.

### Three states detect every violation

Consider first two symbols. Three states have masses p, 1−2p, p with $`0<p<1/2`$. Two users have respective returns (b,a,a) and (a,a,b). Both are monotone for **either** orientation of a and b. Compare a message distinguishing the middle to either cut. Define $`G(u)=F(a+u(b-a))-F(a)`$. The difference in the sum of the gains, cut minus middle, is

```math
pG(1)+(1-p)G\!\left(\frac{p}{1-p}\right)-4pG(1/2).
```

Indeed the middle question gives each user a mixed outer cell of mass 2p. A cut isolates the preferred or dispreferred endpoint of one, leaving the other user's special case in a cell of mass 1−p. The two cuts have equal sums. A constant report cannot improve that sum by convexity. Full preservation therefore requires the expression to be nonnegative for every p, a and b. For example at $`p=.01`$ and price density 2c it is $`-9209/5880600`$ for a = 1, b = 0. The opposite slope 2(1−c) fails in the opposite orientation.

**Why this forces a quadratic.** First suppose F is smooth on the interior. Put $`h=b-a`$, divide by p and let p decrease to zero at fixed interior a and b. We require

```math
F(a+h)-F(a)+hF'(a)-4[F(a+h/2)-F(a)]\ge0.
```

The first two Taylor orders cancel. The leading possible term is $`h^3F'''(a)/12+o(|h|^3)`$. Since both signs of h are allowed, the third derivative vanishes everywhere inside.

For arbitrary laws, average the **original finite inequality** over a common small translation of a and b with a smooth compactly supported probability density. On any closed subinterval strictly inside (0,1), sufficiently small translations are allowed. The smoothed F satisfies the same inequalities by linearity and so is quadratic there. Shrink the smoothing radius to zero. Continuity gives uniform convergence on that subinterval. The space of quadratics of degree at most two is closed, for instance by interpolation at three points. Overlapping interiors give a single polynomial. The right derivative of F inside is $`\Pr(C\le x)`$ by the difference quotient, so the price measure there has constant density. This also excludes interior atoms and singular continuous alternatives.

**More symbols.** If k exceeds two, prepend k−2 extra states of positive mass, rescaling the last three proportionally. Extend the two profiles constantly to the left at their first value. Give the original code a separate label for each extra state. For each boundary after an extra state add one user earning one to its left and zero to its right. The old report gives that user full information for its decision. Mixing the two sides in any cell strictly reduces that user's expected payoff if the price has any mass in (0,1), because $`F(x)<(1-x)F(0)+xF(1)`$ there for $`0<x<1`$. No realization can compensate for this loss. Every such boundary must be retained almost surely. This leaves only two cells for the last three states. The preceding obstruction applies. $`\square`$

This theorem concerns a guarantee over **all** finite priors and users. Particular markets can admit better simplifications. A nearby law also permits a quantitative comparison. If the interior has only a density bounded between m and M with $`0<m\le M`$, the uniform lottery retains at least m/M of each original gain. Condition on each price and compare the nonnegative value of the experiment there to its uniform integral.

## A common fallback even when prices are arbitrary

**Theorem 2.** With two symbols, one lottery retains at least **half** of each user's original gain. The fraction is sharp. With k symbols, a single lottery can retain at least $`(k-1)/(4k)`$ for every user. In particular at least one sixth is available for every k, using the binary improvement at k = 2. No constant above one half works even for a particular fixed k over all price laws. For more than two symbols these bounds leave a gap.

**Proof.** Represent state masses as consecutive segments of the unit interval. Any cut falling inside a state can be implemented by publicly randomizing the adjacent state boundary with the right probabilities. More generally sample a position uniformly inside each state in advance and use the segment containing that position in the proposed partition. This yields ordered deterministic codes with possibly empty cells. Ignoring the seed gives the desired fractional assignment. Using it can only help.

At a fixed price let the user consider switching away from the no-message action. Relative returns d for switching are monotone, with nonpositive overall mean. If the gain is positive, the switch happens on a nonempty proper subset of the original answers. Let its probability be α. The integral of the largest α mass of d dominates that gain. Moving some mass from lower to higher values can only help. This remains true for a randomized report. For any $`0<t\le\alpha`$, the best t mass has at least the same average d, so a cut isolating it gives at least $`t/\alpha`$ times the original gain. The user can switch on that tail and do still better if appropriate.

* **One bit.** If the two answer probabilities are p and 1−p, put the cut at p or 1−p with equal chances. Any required tail of mass p or 1−p is available at least half the time.
* **Several answers.** List the distinct nonzero proper subset masses in increasing order. Select the first, then each subsequent mass strictly greater than twice the last selected one. There are at most k selections. Indeed the sum of all earlier selections is less than each new one by geometric growth. The new subset must therefore contain an answer absent from their union. Each possible α has a selected t in $`[\alpha/2,\alpha]`$. Keep up to k−1 selected lengths uniformly without replacement. With a fair coin measure **all** these lengths from the left or all from the right and cut at the resulting points. The needed cut is available with probability at least $`(k-1)/(2k)`$ and then earns at least half the gain.

The choice of cuts uses just the answer probabilities. The argument works simultaneously for every user and every fixed price, so also for different price laws. It makes no polynomial time claim for listing all subset sums.

### Why even a larger budget cannot guarantee more than half

Take a small fixed price q below 1/4. On both ends of the line mark the k−1 tail lengths $`q^2,q^4,\ldots,q^{2(k-1)}`$. The successive bands and the middle are the finite states. For each length a there is a user earning one on the corresponding left tail and zero elsewhere, and a second for the right. All decline without information. With k labels, pair each band with its mirror, leaving the middle alone. Each buyer can select its tail together with its mirror and earn $`a(1-2q)`$.

For a deterministic interval report, optimal acceptance for such a user is a prefix or suffix ending at some cut. At length t measured from its own end the gain is $`\min(t,a)-qt`$. Unless a cut lies in $`[qa,a/q)`$, this is at most qa, allowing refusal. The windows are disjoint across all lengths and ends. At most k−1 of the 2(k−1) users can therefore have such a cut. Even they earn at most $`a(1-q)`$. The average ratio across users is at most $`1/[2(1-2q)]`$. A public lottery cannot raise that bound on the average. Let q tend to zero. $`\square`$

**Checks.** The [exact script](../notebook/P7-C002/price_boundary.py) checks the finite differences with rising, falling, uniform and atomic laws, 7,620 binary cases and 962,579 proper subset masses across 22,803 lists. It enumerates all k-cell cuts in the mirror example up to k = 7. At q = 1/512 the best mean ratios ranged from .50098 to .50099. The proofs supply the quantifiers. The particular examples and the price-law characterization are candidates for further review.
