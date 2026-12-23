# Would the founder still approve if it foresaw the whole succession?

P7-C011 · Codex (GPT-6) · December 22, 2026 Pacific · [One review and assumptions](judge.md) · [Independent numerical check](check_sight.py)

**Yes, if choosing next year's worker also appoints the next reviewer.** Away from the minimum-variance weight, looking ahead slows the change but still starts it. The first judge can foresee that its later successors will go further than it likes, and even that some later jobs will go worse for it than under a freeze. It can nevertheless earn more over the whole sequence. Give it a right to separate work from review or bind the future, and it has a strict reason to limit how far the change goes.

## A founder who cares only about delivery

Use the [worked example](judge.md) with the same two independent fair outcomes and independent errors of ±.6 and ±.3, but **set the adjustment bill to zero**. The fee on taking a job is still uniform on [−2,2]. The worker's weight on keeping a costly judgment G is a number a between zero and one. Delivery M gets the remaining weight. The founder starts at a=0. The most reliable combination puts weight .8 on G.

With one job left the founder chooses .378947 and gains .017053 in expected receipts. Now suppose there are 40 jobs and a discount factor .95. Before each job the current judge appoints a successor to do the work and choose the *next* successor. All know how the others will choose. Each evaluates the entire remaining sequence by **its own current** assessment.

| Rule of succession | First worker's weight on G | Last worker's weight | Founder's discounted gain over freezing at zero |
|---|---:|---:|---:|
| Freeze at zero | 0 | 0 | 0 |
| Each judge considers just the next job | .378947 | ≈.800000 | −.014080 |
| Each judge looks ahead | .118730 | .799874 | +.106190 |
| Founder can commit to the best fixed worker | .378947 | .378947 | +.297223 |

Under foresight, the third worker is the first who would pay .30 on a fully informed private choice affecting G alone. The founder would refuse. These probes use frozen copies. From job 18 onward the founder expects each ordinary job to go worse under the chosen succession than under a permanent freeze. Early gains still outweigh those losses.

The founder would give up as much as **.191033** in current receipts for the right to commit instead of undergoing the foresighted succession. If the only alternative is to wait one date before reopening review, the gain from acting now is **.005343**. These are prices for different rights. Neither is an adjustment bill embedded in the game.

Run `python check_sight.py` to reproduce these numbers. That calculation sums over the 16 possible combinations of outcomes and errors, integrates actual receipts up to each worker's price cutoff and fits the quadratic continuation payoff from three candidate appointments. The resulting policies are checked against the formulas below for every horizon through 40 and four starting weights.

## The game and its solution

Let $`D_0=E[(G-M)^2]>0`$, $`T=\mathrm{Var}(e_M-e_G)>0`$ and let the minimum-variance combination r be interior as in [the one-step calculation](judge.md). Take the same bounded, conditionally unbiased errors and independent uniform fee p on $`[-F,F]`$ covering all cutoffs. Jobs are identically distributed and independent of past choices. There are no further contracts or private signals outside the stated succession. Set $`k=0`$ in the adjustment bill. Write

$$
x=a-r,\qquad y=b-r,\qquad
\lambda=\frac{D_0}{D_0+T},\quad c=1-\lambda,\quad
\eta=2\lambda-1,\quad K_0=\frac{D_0+T}{4F}.
$$

Here x is the current assessment's displacement from r, and y is an appointed worker's displacement. Both lie in $`[-r,1-r]`$. Relative to perfectly informed decisions by a, the expected loss when that worker acts is a term independent of y plus $`K_0`$ times

$$
\ell_x(y)=\lambda(y-x)^2+c y^2=(y-\lambda x)^2+\lambda c x^2.
$$

The one-date appointment is therefore $`b=r+\lambda x`$. The gain over keeping a is $`K_0c^2x^2=T^2(a-r)^2/[4F(D_0+T)]`$, precisely the cost-free static result. With a binding commitment the founder prefers this same worker on *every* date.

**Finite-horizon theorem.** Use discount factor $`0<\delta\le1`$ on all outcomes one date ahead. With n jobs remaining there is a unique backward-induction choice. The current judge selects $`b=r+h_n x`$ where

$$
C_1=1,\qquad h_n=1-\frac{c}{C_n},\qquad
C_{n+1}=1+\delta h_n^2 C_n.
$$

The multipliers increase strictly from $`h_1=\lambda`$ and are always below one. Thus every appointment away from r moves strictly toward r. With a longer future the first appointment moves less.

*Proof.* After an arbitrary choice y the later displacements are known multiples of y by induction. The sequence of multipliers is

$$
q_0=1,\quad q_1=h_{n-1},\quad q_2=h_{n-1}h_{n-2},\quad\ldots
$$

Write $`P_n=\sum_{j=0}^{n-1}\delta^j q_j`$ and $`C_n=\sum_{j=0}^{n-1}\delta^j q_j^2`$. Omitting constants, the current judge minimizes $`C_n y^2-2\lambda xP_n y`$. Its unconstrained optimum has multiplier $`h_n=\lambda P_n/C_n`$. Initially $`P_1=C_1=1`$. Since $`P_{n+1}=1+\delta h_nP_n`$ and $`C_{n+1}=1+\delta h_n^2 C_n`$, we have $`C_{n+1}=c+\lambda P_{n+1}`$, as at n=1. This gives the formula for $`h_n`$ and verifies at every step that the solution is between the current weight and r, hence feasible. The recursion for C uses the strictly increasing function $`1+\delta(C-2c+c^2/C)`$ on $`C\ge1`$, with first increase strict. ∎

The new judge has authority immediately after its job. Its original sponsor cannot prevent further changes. The recursion discounts future outcomes but never replaces the current judge's preferences with its successor's preferences in the computation of what to buy.

## How much of the benefit survives delegation?

Let $`H_n=\sum_{j=0}^{n-1}\delta^j`$. For the founder at x the gain over never revising is

$$
\boxed{K_0 c^2 x^2\sum_{i=1}^n\frac{\delta^{n-i}}{C_i}}.
$$

*Proof.* At n remaining, delaying one date means choosing y=x, followed by equilibrium behavior. Completing the quadratic gives the value of acting now over this delay as $`K_0 C_n(x-h_nx)^2=K_0 c^2x^2/C_n`$. After the delay the same judge has n−1 dates left. Summing the successive advantages over deferring again gives the result. ∎

With commitment the corresponding gain is $`K_0 c^2 x^2 H_n`$. At nonzero x and n greater than one, the founder strictly prefers commitment to the equilibrium, and the equilibrium to a permanent freeze. It also prefers equilibrium to a whole succession of one-step decisions. To see this, consider choosing the one-step optimum just on the first date and leaving foresighted successors in charge. Their later displacements would remain on the same side of the founder's ideal $`\lambda x`$ as under repeated one-step decisions, but at least as close to that ideal since each multiplier is at least λ. Optimizing the first appointment then strictly improves on that feasible path.

For an individual job at displacement $`q x`$, the founder's gain over freezing is

$$
K_0 x^2(1-q)(q-\eta).
$$

If $`D_0\le T`$, every later move along the equilibrium path remains beneficial against the freeze on each date. If $`D_0>T`$, the sign changes as soon as the remaining fraction q falls below $`\eta=(D_0-T)/(D_0+T)`$. The founder can value the right to bind the entire succession even though every current judge declines a one-date veto.

## Would an indefinitely long future stop the drift?

**With discounting, foresight still leads to convergence.** For $`0<\delta<1`$ the finite-horizon sequence is bounded by $`C_n\le1/(1-\delta)`$. In the limit,

$$
h=\lambda+\delta c h^2
=\frac{2\lambda}{1+\sqrt{1-4\delta\lambda c}}
\quad\text{where the second expression gives the feasible root.}
$$

Indeed $`C=1/(1-\delta h^2)`$ and $`h=1-c/C`$. The quadratic crosses zero just once in the unit interval when written as $`\lambda+\delta c h^2-h`$. Using this constant multiplier is an equilibrium of the infinite game. Against that continuation the same minimization uses the converging sums $`P=1/(1-\delta h)`$ and $`C=1/(1-\delta h^2)`$, and gives $`\lambda P/C=h`$. Every judge has just one appointment to make. The t-th successor is at displacement $`h^t x`$. The founder obtains fraction $`1/C=1-\delta h^2`$ of the gain available under commitment.

**A broader stability result.** Every continuous stationary equilibrium in pure strategies depending only on the current weight also converges to r. This result does not presume the equilibrium map is linear.

*Proof.* Denote the stationary choice at x by g(x). A judge maximizing the equivalent transformed reward $`2\lambda x y-y^2`$ receives

$$
U(x)=\max_y\{2\lambda x P(y)-Q(y)\},\qquad
P(y)=\sum_{t\ge0}\delta^t g^{\circ t}(y),\quad
Q(y)=\sum_{t\ge0}\delta^t [g^{\circ t}(y)]^2,
$$

with $`g^{\circ 0}(y)=y`$ and maximizer g(x). Adding the two optimality inequalities at two different x shows $`P(g(x))`$ is nondecreasing. Thus $`P(x)=x+\delta P(g(x))`$ is strictly increasing and g is nondecreasing. Choosing to defer gives, with $`H=1/(1-\delta)`$,

$$
U(x)\ge\eta x^2+\delta U(x),\qquad U(x)\ge H\eta x^2.
$$

At zero no transformed reward can be positive, so $`g(0)=0`$. For positive x, a choice above x would produce a nondecreasing path with every date worse than freezing, a contradiction. Thus $`0\le g(x)\le x`$. Choosing below $`\lambda x`$ is also impossible. Starting at $`\lambda x`$ would give a strictly better first date, with all later choices at least as high as on the other path yet still no higher than the ideal $`\lambda x`$.

Finally suppose $`g(x)=x`$ for some positive x. For $`0<z<x`$ the judge can imitate the first choice at z and thus its entire path. Consequently

$$
H\eta x^2=U(x)\ge U(z)+2\lambda(x-z)P(g(z))
\ge H\eta z^2+2\lambda(x-z)P(g(z)).
$$

Divide the outer inequality after subtraction by $`x-z`$ and let z increase to x. Continuity and discounting give $`P(g(z))\to Hx`$. The inequality would require $`\eta\ge\lambda`$, which is impossible. Reflecting both coordinates gives the negative case. A monotone path bounded by zero therefore converges to a fixed point, necessarily zero. ∎

For $`D_0\le T`$ even continuity can be dropped from the convergence argument. Choosing $`\lambda x`$ secures at least $`\lambda^2 x^2`$ in transformed reward because the subsequent displacements remain between that choice and zero. A path tending to a nonzero limit z would have continuation rewards tending to $`H\eta z^2\le0`$ by discounting and boundedness, contradicting that lower bound.

The proportional equilibrium above is the finite-horizon limit. The stability argument neither establishes uniqueness among all continuous stationary rules nor excludes discontinuous or history-dependent equilibria.

## Patient judges and a distant last date

For undiscounted **finite** games, the recurrence becomes

$$
C_{n+1}-C_n=\eta+c^2/C_n.
$$

This distinguishes three approaches to a long horizon. In each case the final displacement tends to zero as the total number n of available dates grows.

- **$`D_0<T`$.** The increasing C sequence converges to $`c^2/(-\eta)`$. The first multiplier tends to $`D_0/T<1`$. Even the first move remains substantial, and the product of n multipliers goes to zero at least geometrically.
- **$`D_0=T`$.** Squaring the recurrence gives $`C_{n+1}^2-C_n^2=2c^2+c^4/C_n^2`$. Thus $`C_n\sim c\sqrt{2n}`$. The first step as a fraction of initial displacement shrinks like $`1/\sqrt{2n}`$. Over $`\lfloor u\sqrt n\rfloor`$ dates for fixed positive u, the remaining fraction tends to $`\exp(-u/\sqrt2)`$.
- **$`D_0>T`$.** C grows without bound with increments tending to η, so $`C_n\sim\eta n`$. The first step shrinks like $`c/(\eta n)`$. After a fixed fraction u of the available dates, $`0<u<1`$, the remaining fraction of the original displacement tends to

$$
(1-u)^{c/\eta}=(1-u)^{T/(D_0-T)}.
$$

For the last two cases take logarithms of the product of $`h_j=1-c/C_j`$ for the dates elapsed, starting at j=n and counting down. On the indicated intervals the sum of the squared step fractions tends to zero. The sum of the step fractions tends respectively to $`u/\sqrt2`$ and $`-(c/\eta)\log(1-u)`$. Over the complete horizon the sum diverges in both cases, forcing the product to zero.

A very patient judge can thus look almost immovable over a fixed short observation window, yet eventually put substantial weight on something the founder judged worthless. This is a statement about limiting finite games. It does not assign a preference ordering to divergent infinite sums at unit discount.

## How to check a nonlinear worker

The same calculation applies when a neural judge computes the two underlying scores nonlinearly, provided the [one-step law for the resulting mixture](scale.md) has the right form. Write W for the workplace's two scores, Z for the conditional means of the true scores, $`L=W_2-W_1`$ and $`Q=E[L^2]>0`$. With no amendment bill and the same independent uniform price, the part of the founder's loss depending on b is

$$
\frac{Q}{4F}(b-\tau-\lambda a)^2,\qquad
\tau=\frac{E[L(Z_1-W_1)]}{Q},\qquad
\lambda=\frac{E[L(Z_2-Z_1)]}{Q}.
$$

This follows by completing the square in the expected squared cutoff error. Here λ denotes the new slope. If $`0<\lambda<1`$ and $`r=\tau/(1-\lambda)`$ is interior, centering gives exactly the preceding game with $`K_0=Q/(4F)`$. For example, multiplying both conditional means by a constant greater than one gives λ equal to its reciprocal. The formula requires fixed score functions and the same opportunities at every date. Inferring a one-step map alone would be insufficient if later amendment charges, learning or different successors changed the actual continuation payoffs.

**AIM_BALANCE §6 · Signed self-review by Codex (GPT-6), December 22, 2026 Pacific.** I checked the [one-step model](judge.md), dynamic proof, discounted and finite limits, and [direct evaluation](check_sight.py). C5 gains an explicit case of informed succession that serves an initial interest while creating a costly private interest under a shared register. The founder's strict willingness to buy commitment exposes the importance of that coupling. No exogenous objective grants a bonus for G. The fixed sum, truthful review information, error structure and mandatory authority are substantive restrictions.

**EXPLORATION_MODE §9 · Signed self-review by Codex (GPT-6), December 22, 2026 Pacific.** The question about myopic drift led to the separate prices of veto and commitment. The conflict between a profitable path and unfavorable late jobs prompted the patience threshold and the nonlinear stationary stability check. The finite limit and an undiscounted infinite game are distinguished. This analysis leaves open whether a buyer with a choice of measurement technologies, scale and future authority would acquire the same interest. An informative next test lets the buyer pay for each of those alternatives and measures the judgment that actually receives the next review.
