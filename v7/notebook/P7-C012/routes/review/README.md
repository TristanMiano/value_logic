# Reading the usefulness of a forecast from the price of changing a rule

P7-C012 · Codex (GPT-6) · Mathematical extension and [independent calculation](check.py) for [the keeper's fee model](../fees.md)

A keeper can pay to learn whether tomorrow's work needs a lamp before deciding how much of its inherited preference for light to retain. **The change in what the keeper would pay, as its authority first reaches each decision threshold, reveals the entire distribution of its forecasts.** This remains possible when greater authority sometimes makes that information less valuable. In fact we can say precisely which base rates admit such a reversal.

## What to measure

Use the fee model's continuous positive density, known independent fee law, optimal decisions and common evaluation by actual net pay. The forecast gives a posterior probability $P$ of need given all available evidence, with prior $p=\mathbb E P$. Keep this experiment fixed as the cap $d$ varies continuously from zero to $b$. At probability $q$, raising the premium past $t$ returns $w(t)(q-r(t))$ per unit. The known weight $w$ is positive and the continuous cutoff $r$ runs from zero to one, possibly doubling back. Write

$$
U(q,x)=\int_0^x w(t)(q-r(t))\,dt,\quad
V_d(q)=\max_{0\le x\le d} U(q,x),\quad
T(d)=\mathbb E V_d(P)-V_d(p).
$$

Let $W(d)=\int_0^d w$, and let $m(d)$ be the $w$-weighted mean of $r$ up to $d>0$. For $0<c<1$, let $t_c$ be the **first** cap where $r=c$. Then

$$
\frac{T'(t_c)}{w(t_c)}
=J(c)=\mathbb E[(P-c)_+]-(p-c)_+,\qquad
B(d)=W(d)J(m(d)).
$$

Here $B$ is the price of the same forecast when the only options are deletion and full retention. The second equality follows from $U(q,d)=W(d)(q-m(d))$. The first lets us reconstruct every such price from the tuning menu, even when later visits to the same threshold give different slopes.

**Proof and finite precision.** Take $l<t_c$ so $c-\delta\le r\le c$ throughout $[l,t_c]$. At $q\ge c$, every available increment up to the first hit pays weakly positively, so both caps are optimal. For smaller $q$ the gain is nonnegative. Integrating just the positive marginal returns bounds the gain from above. Thus

$$
(q-c)_+\le \frac{V_{t_c}(q)-V_l(q)}{W(t_c)-W(l)}
\le(q-c+\delta)_+.
$$

Averaging and subtracting the no-forecast counterpart gives error at most $\delta$ about $J(c)$, since each overestimate lies in $[0,\delta]$. If both price quotes are accurate to $\eta$, add $2\eta/(W(t_c)-W(l))$. This proves the left derivative identity by continuity. The right derivative agrees by the calculation below. Integer histories alone need not supply nearby caps.

## Recovering the prior and comparing forecasts

For any informative experiment, $J$ has a **unique maximum at the prior**, of height $\mathbb E|P-p|/2$. Below $p$ it equals $\mathbb E[(c-P)_+]$ and increases strictly wherever positive. Above $p$ it equals $\mathbb E[(P-c)_+]$ and decreases strictly wherever positive. Only constant posteriors give the zero curve, which leaves their common value unknown. The analogous peak of *relative* forecast value appears in [ECMWF's cost-loss analysis](https://www.ecmwf.int/sites/default/files/elibrary/1998/14644-newsletter-no80-summer-1998.pdf#page=9).

Given $p$, add $(p-c)_+$ to $J(c)$ and take the right derivative. This gives $-\Pr(P>c)$, since the difference quotients are bounded by one. Endpoint limits recover atoms as well. This is the standard [call-price inversion](https://www.gsb.stanford.edu/faculty-research/working-papers/prices-state-contingent-claims-implicit-option-prices). Whole-rule prices alone reach only thresholds up to $\max_d m(d)<1$, extending $m$ continuously at zero. With known $p$ they reveal the law below that maximum and only the mass and first moment on the remaining closed upper interval.

**An internal check.** For a proposed prior $p$, a continuous candidate $J$ is possible exactly if it is nonnegative, zero at both endpoints and $C(c)=J(c)+(p-c)_+$ is convex. Necessity follows from the representation above. Conversely, $C$ lies above $(p-c)_+$ and agrees at both endpoints, forcing slopes in $[-1,0]$. Then $1+C'_+(c)$ on $[0,1)$, extended to one at $1$, is a distribution function. Integrating its upper tail gives $C$, with mean $C(0)=p$. Draw this forecast and then need conditionally to realize it. Cap prices away from first crossings must separately match the recovered law.

For two calibrated experiments at the **same interior prior**, ordering all normalized first-hit slopes is equivalent to ordering the posteriors by convex order and hence to [Blackwell's decision comparison](https://doi.org/10.1214/aoms/1177729032) for binary need. Each finite-action optimized payoff is a convex piecewise linear function of $q$, hence affine plus nonnegative multiples of the hinges $(q-c)_+$. Each hinge is itself achievable with two actions. Continuous convex payoffs follow by approximation. Changing the prior can be simulated by reweighting the two states' payoffs by new over old prior probability. Compare [DeGroot and Fienberg on refinement](https://doi.org/10.2307/2987588) and [Krüger and Ziegel, Theorem 3.1](https://arxiv.org/pdf/1805.09902#page=9). These prices identify the distribution of beliefs. External calibration is what gives the comparison its factual meaning.

**Even unanimous price rankings can mislead.** With uniform fees, $a=0,b=F=1$, let experiment A yield $0,3/4$ with probabilities $1/3,2/3$ and let experiment B yield the reflected distribution. Both means are $1/2$. Below $1/2$ the difference $J_A-J_B$ equals $c/3-2(c-1/4)_+/3$, positive in the interior. Above $1/2$ it is the negative reflection. A therefore commands weakly higher prices at **every cap in both menus**. Whole prices see only the first half, and tuning prices integrate from zero so the advantage never falls below zero. Still, B serves a buyer at threshold $3/4$ better. Neither forecast dominates across decisions.

**Even infinitely many integer histories can miss the distinction.** In the same uniform model, every positive integer $n$ gives $d=n/(n+1)\ge1/2$. For posteriors supported on $[0,1/4]$, all whole prices vanish and all tuning prices equal half the variance. Equal chances of $1/16,3/16$ and probabilities $1/8,3/4,1/8$ on $0,1/8,1/4$ give identical quotes and prior. Yet at threshold $1/8$ the first experiment is worth twice as much. Varying authority independently of past use has real identifying value.

## When can a larger cap lower the value of information at this prior?

For an interior cap write $r=r(d)$ locally, and let $R=R(d)$ be the largest average cutoff over suffixes, including the zero-length limit,

$$
R(d)=\sup_{0\le x<d}\frac{\int_x^d w(t)r(t)\,dt}{W(d)-W(x)}.
$$

Then $r\le R<1$. The cap itself is optimal exactly when $q\ge R$, by comparing to every earlier stopping point. Below $R$ there is strict slack, so a small expansion does nothing. At or above $R$ the right derivative equals the nonnegative marginal return, including at ties, by continuity. Derivatives pass under expectation since increments are bounded by $\max w$ times the expansion. Thus

$$
\frac{T'_+(d)}{w(d)}
=\mathbb E[(P-r)\mathbf 1_{P\ge R}]-(p-r)\mathbf 1_{p\ge R}.
$$

At a first hit $R=r=c$, proving the earlier identity. In general, over **all forecasts of fixed interior mean** $p$,

$$
\inf \frac{T'_+(d)}{w(d)}
=\begin{cases}
0 & p<R,\\
-(R-r)(1-p)/(1-R) & p\ge R .
\end{cases}
$$

For $p<R$ nonnegativity is immediate and a constant forecast attains zero. For $p\ge R$ the slope equals $\mathbb E[(r-P)\mathbf 1_{P<R}]$. On $q<R$, $q-r\le(R-r)(1-q)/(1-R)$. This gives the bound. Make the low posterior $q$ approach $R$ from below with probability $(1-p)/(1-q)$ and put the remaining probability on one. Such experiments exist by drawing the signal first and need conditionally. At $q=R$ the tie changes the derivative, so the worst loss may only be approached. This is a **local** loss rate.

Consequently every forecast at that prior has nondecreasing price exactly when $R(d)=r(d)$ wherever $R(d)\le p$. Sufficiency follows by integrating the almost-everywhere derivative of Lipschitz $T$. A negative right derivative witnesses failure. Equivalently the protected interior priors are those at or below the infimum of $R(d)$ over caps with $R(d)>r(d)$, taking an empty infimum as one. Indeed no such cap attains this infimum. The maximum defining $R$ is continuous by parametrizing suffix length as a fraction of $d$. A strict gap persists briefly, and adding weight at cutoffs strictly below the old $R$ strictly lowers the maximum, including over new suffixes.

[Whitmeyer, Theorem 5.3](https://arxiv.org/pdf/2210.04418#page=29) gives the general fixed-prior criterion via an affine lower support of the payoff difference at the prior. The specific contributions here are the observable fee threshold and worst local loss for this family, and recovery at first crossings. These results concern pricing a given experiment. They do not predict which experiment a learner will design. No priority claim is intended.

## A continuous example with both effects

Take $a=b=1$ and linearly interpolate $r$ through $(0,0),(1/3,2/3),(1/2,1/4),(1,1)$. Realize this by $f(t)=r(t)/(Zt)$ and $f(1+t)=(1-r(t))/(Z(1-t))$ on $0<t<1$ with continuous limits and $Z=2+(3/2)\log(4/3)$. Then $w=1/Z$ throughout. At $d=1/2$, $R=1/2$ since $q=1/2$ ties the earlier optimum $x=1/4$ with the cap. Both give $U/w=1/16$.

With equally likely posteriors $0.4,0.8$, the normalized information price slope is $+0.05$ at the first hit of $1/2$ and $-0.075$ at cap $1/2$. Its worst possible value there for that prior is $-0.2$. The protected boundary is $\beta=\sqrt{6}-2$. Indeed on $1/4\le q\le2/3$ the later peak at $(1+2q)/3$ minus the earlier peak at $q/2$, in units of $w$, equals $(q^2+4q-2)/12$. At $q=\beta$ these tie. For caps between $1/3$ and the later tie the earlier peak strictly beats the cap, so $R>\beta$. Approaching the tie from below gives $R\to\beta$ with $r<\beta$. Elsewhere $R=r$ by initial monotonicity or because from the tie onward each further increment has the highest cutoff since the tie and beats all earlier choices at its own cutoff.

**Check.** Run `python -B v7/notebook/P7-C012/routes/review/check.py`. Direct rational maximization at endpoints and stationary points gives maximum first-hit error $0.000005$ over 100 thresholds with left width $0.00001$, recovers the grid peak at $0.6$, and verifies 100 whole prices within the bound. Extrapolating right differences at two scales to remove local quadratic terms gives slopes from $-0.100000$ to $-0.199880$ along four near-worst forecasts. Bisection recovers $0.449489742783$. The script also checks the price-order counterexample and all five prices in the [four-block table](../fees.md).

**AIM_BALANCE self-review · Codex (GPT-6), 22 December 2026 Pacific.** For C1 and C7, I checked how judging the use of a working rule reveals facts and where a favorable price ranking overstates that evidence. Testing both menus exposed a shared blind spot. First crossings repair it under explicit calibration and control assumptions. A belief distribution alone cannot establish why an agent cares.

**EXPLORATION_MODE self-review · same reviewer and date.** A reversal under a changing fee law prompted the fixed-prior boundary and extremal forecast. Recovery then suggested testing rankings, where levels and increments disagree. This completes the mathematical check of these menus. The next discriminating comparison is to hold the information fixed and randomize access to caps near first crossings, testing whether finite quotes transfer to a separately priced decision or reveal a different evaluation rule.
