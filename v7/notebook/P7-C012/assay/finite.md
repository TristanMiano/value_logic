# What a few prices of review can tell us

P7-C012 · Codex (GPT-6) · [Changing a price](../routes/choice.md) · [First crossings](../routes/review/README.md)

**A finite list of noisy bids for information implies a sharp interval for the mean judgment.** Every lower and upper limit can be read from a triple of offers. This includes the case where we have never seen a bid on the object itself. It requires a common underlying problem across offers. The inferred mean need not be a probability of anything unless the payoffs and the agent's interpretation support that reading.

## The observation

A review will reveal a number $Z$ in $[0,1]$ with unknown mean $m$. For example, it might reveal the expected need for a lamp or how much the agent would pay for it. A private buyer can fix one of two working rules before seeing the news, or pay to choose after seeing it. Both operate under the same costs. The difference in their expected returns after the news is $w(Z-t)$, with known $w>0$ and chosen threshold $t$. The buyer optimizes under a common prior and counts the price linearly. Divide its bid for the timing advantage by $w$. The result is

$$
J(t)=\mathbb E[(Z-t)_+]-(m-t)_+.
$$

For example, let a chosen worker light whenever the fee is below its installed bid $x$, with the fee drawn uniformly on $[0,F]$ independently of news. If success is valued at $Z$, expected surplus is $(Zx-x^2/2)/F$. Give the choice between the two bids $t-u$ and $t+u$ inside $[0,1]$, with $F\ge 1$. Then $w=2u/F$. A fixed charge per reviewer is harmless only if it cancels in the comparison. A narrower pair reduces the raw price signal. A tunable but **finite** menu also works. Each extension from one bid to the next adds its own term $wJ(t)$ to the value of information, since the optimal rule accepts all increments up to a threshold. Adjacent differences identify the same quantities, with possible dependence in the measurement errors.

## Triple test

For distinct thresholds in increasing order, suppose $L_i\le J(t_i)\le U_i$ are closed intervals. Intersect with nonnegative values, merge repeated observations and add exact zeros at 0 and 1. Empty individual intervals already disprove the model. Start with the entire interval $[0,1]$ of possible means.

For **every** triple of observed thresholds $a<c<b$, put $\lambda=(b-c)/(b-a)$ and

$$
D=L(c)-\lambda U(a)-(1-\lambda)U(b).
$$

Ignore $D\le0$. Otherwise intersect the possible means with

$$
\left[a+\frac{D}{\lambda},\quad b-\frac{D}{1-\lambda}\right].
$$

**Proposition.** The result is exactly the set of means of laws satisfying the observed prices. If it is empty, at most two triples witness that fact. If nonempty, every point of the interval is realized by a law on the observed thresholds, including the endpoints 0 and 1. Additional shape restrictions on the unknown signal, or requiring common shocks across different price curves, can tighten the set.

**Proof.** For a proposed mean $m$, the call values $C(t)=J(t)+(m-t)_+$ must be convex in $t$. At $c$, the lower bound must lie below the chord between every pair of upper bounds straddling it. This requires

$$
D\le \lambda(m-a)_+ +(1-\lambda)(m-b)_+ -(m-c)_+.
$$

The right side is zero outside $[a,b]$. Inside it equals the smaller of $\lambda(m-a)$ and $(1-\lambda)(b-m)$. These are precisely the stated restrictions. A conflicting pair of interval endpoints, or one reversed interval, suffices to show emptiness.

Conversely take the lower convex hull of the upper call bounds. At any observed point its value is the minimum of the point itself and all chords spanning that point. One way to see this is to minimize a convex combination of heights holding the average location fixed. Two weights suffice at an extreme point. The triple tests put this convex line above every lower bound. It joins $(0,m)$ to $(1,0)$ and lies above $(m-t)_+$ by convexity of that lower function. Its slopes therefore increase from at least $-1$ to at most zero. Extend the slopes as $-1$ before zero and zero after one. The jumps, including those at the endpoints, are nonnegative masses summing to one. The resulting law has precisely those call values by integration of its tail, so its mean is $m$. This proves sharpness.

**Example.** At thresholds .25, .50 and .75 suppose the normalized prices are 0, .08 and 0. Only the central triple is needed for the sharp limits .41 and .59. Both are attainable. With independent error bounds .01 on all three prices the limits widen to .37 and .63. All zero quotes are compatible with every constant judgment. They also allow varying judgments confined to an unsampled gap. A flat price schedule on a few tests does not establish that the signal is worthless.

## Where to ask if precision is exact

Let $h_i=t_i-t_{i-1}$ be the gaps including the boundary gaps. Restrict attention to exact panels with **at least one positive quote**. The worst possible diameter of the interval just proved has supremum

$$
\max_i(h_i+h_{i+1}).
$$

Indeed, $J$ increases strictly where positive to the left of the mean and decreases strictly where positive to its right. On the left it equals $\mathbb E[(t-Z)_+]$ and on the right $\mathbb E[(Z-t)_+]$. A largest positive sampled price therefore brackets the mean between its neighboring thresholds. Conversely put a small positive quote just there and zero everywhere else. The nearest neighbors give the tightest restrictions, tending to both neighbors as the price tends to zero. Such prices are feasible by the proposition.

For $r$ gaps the infimum of this worst diameter is $1/\lceil r/2\rceil$. Group adjacent gaps in disjoint pairs, bounding any leftover gap by the same maximum. For even $r$, equal spacing attains the bound. For odd $r\ge3$, take the even-indexed gaps to zero and the odd ones nearly equal. Narrow pairs can be very poor with measurement error. This design result concerns normalized, exact bid levels and makes no guarantee of detecting a positive price in the first place.

## How noise limits the entire curve

Suppose we instead have *all* normalized quotes within error $\eta$. Require each candidate law to have peak $J(m)\ge H>0$. The peak is half the mean absolute deviation and is at most $m(1-m)$ by replacing each draw with its mean-preserving lottery on zero and one. Hence $H\le1/4$. The worst possible separation between two compatible means is exactly

$$
\min\left\{\sqrt{1-4H},\ \frac{\eta}{H-\eta}\right\}
$$

where the second bound is omitted for $\eta\ge H$.

**Proof.** The peak bound gives the first restriction. For means $p<q$, distance $s=q-p$, the two curves are convex on either side of their own peaks. Each therefore lies below the straight tent from zero through its own peak to zero. At $p$ the first curve minus the second is at least $J_1(p)-J_2(q)p/q$. At $q$ the reverse difference is at least $J_2(q)-J_1(p)(1-q)/(1-p)$. Their average bounds the sup distance below by

$$
\frac{Hs}{2}\left(\frac1q+\frac1{1-p}\right)\ge\frac{2Hs}{1+s}.
$$

Compatibility puts that distance at most $2\eta$. Equality is attainable for each feasible separation with $p=(1-s)/2$ and $q=1-p$. At either mean $m$, mix the constant forecast at $m$ with the lottery on zero and one of mean $m$, assigning the latter weight $H/[m(1-m)]$. The curves are exactly the two straight tents of height $H$, so their midpoint supplies common noisy data. This is a worst-case identification limit, **not** a sampling interval. Without a positive peak condition the constant laws alone give diameter one.

## Relation to established work

Call interpolation and sharp bounds from incomplete prices are established methods. Compare [Davis and Hobson](https://warwick.ac.uk/fac/sci/statistics/staff/academic-research/hobson/publications/range.pdf) and [Bertsimas and Popescu](https://www.mit.edu/~dbertsim/papers/Finance/On%20the%20relation%20between%20option%20and%20stock%20prices-%20a%20convex%20optimization%20approach.pdf). Here only the *increment over acting before the news* is observed. The prior used in that subtraction is itself unknown. The triple formula, observation design and noise extremizers answer that more specific question. These are derivations for this project with no assertion of first discovery.

[Reconstruction and numerical checks](hull.py) compare the triple formula with linear optimization over one cell at a time. Of 256 finite tests, 179 were feasible with matching endpoints and constructive witnesses, 77 rejected under both methods. A further 80 checks attained the noise separation. The implementation uses floating point, ignoring positive chord violations below about $2\times 10^{-14}$, so the equivalence for exact reals is the mathematical statement.
