# How much does it cost to let someone else decide?

**P5-C001 · Codex (GPT-6.3 Astra).** C1–C3, C7. A test beyond [opposing interests](freedom_and_selection.md). [Accuracy with few extreme customers](specialist_rates.md)

A client can commission a review of a production plan. Acting on it can save time, conserve materials and improve reliability. Two clients prefer improvements on *all* three dimensions. They can disagree about the right revision and about buying the review in the first place. How much would each lose by letting the other decide? A designer might want to know how much discretion to leave with the client, or what differences will remain if reviews become free.

Here is one way to measure that loss without seeing anyone's plans. Compare what ordinary customers spend on review with what customers who **ignore one benefit** spend. Under uniform priorities and fees, multiply the difference by two for three benefits. This gives exactly the expected loss from using a random peer's whole decision. Comparing purchase *frequencies* in the same two groups gives the corresponding loss when everyone has free access.

## What a competent purchaser has to know

Let $`C\subset[0,1]^m`$ be the compact convex set of attainable vectors of mean physical gains over the inherited plan after buying review, including $`0`$. For instance, each rule for acting on a report gives one vector and randomization gives its convex hull. These means could be checked in separate assignments by measuring each outcome. The environment, reports, units, available rules and outside option must transport across customers. Benefits are in fixed common units. The menu can contain inefficient rules. Let $`m\ge2`$, $`d=m-1`$ and let $`w`$ be the client's nonnegative weights summing to one. Its objective is $`w\cdot x`$ less the fee. Write

```math
h(w)=\max_{x\in C}w\cdot x,\qquad x(w)\in\arg\max_{x\in C}w\cdot x.
```

Use measurable choices. A perfect judge of the review buys when $`f<h(w)`$. Initially the fee $`f`$ is independent uniform on $`[0,1]`$. Ties then have probability zero. Let $`A`$ indicate purchase. Measure competence by expected loss $`\epsilon`$ to the joint optimum of acquiring and using the review. Reporting a value or a physical model pays nothing.

An office retains a description **before** it knows $`w,f`$. Its purchasing rule can depend on the description, this query and fresh randomization. For any such rule let $`b(w)`$ be the fraction of quotes accepted, averaging the rule over fees and its randomization. For a given fraction, the lowest quotes are cheapest and the best plan pays at most $`h`$. Hence

```math
\epsilon\ \ge\
E_w\left[\frac{h^2}2-\left(bh-\frac{b^2}2\right)\right]
=\frac12 E_w(b-h)^2.
```

The inequality applies conditionally to a fixed description and averages over random descriptions. With full support, exact competence identifies the entire continuous function $`h`$. This identifies the set of simultaneous guarantees

```math
C-\mathbb R_+^m=\{y:w\cdot y\le h(w)\text{ for every }w\}.
```

Indeed a separating normal for this closed downward set has to be nonnegative and can be normalized. At differentiability points on the simplex, directional derivatives along $`e_i-e_m`$ give $`x_i-x_m`$ and the level gives the remaining constant. The physical result is determined almost everywhere under a density even when the implementations differ. Inferior alternatives and the internal cause of each improvement may remain unknown.

With uniform priorities, fit a feasible support function within $`O(\sqrt\epsilon)`$ of $`b`$ in root mean square. The true one qualifies and a least squares fit is a mathematical decoder. Any two such functions differing by $`s`$ somewhere differ by at least $`s/2`$ on a simplex of relative volume at least $`(s/8)^d`$, by contracting toward that point and using Lipschitz continuity in $`\ell_1`$. Thus every competent office encodes the guarantees to uniform price error $`O_m(\epsilon^{1/(d+2)})`$. Subtracting that error in *each* coordinate of any claimed guarantee suffices. A new option worth $`1/2+c(w_1-1+\tau)`$ above a menu with best value $`1/2`$ (take the maximum, $`c=1/4`$) attains this order. The options are feasible by their values at the vertices. Ignoring the extra buying opportunities loses order $`\tau^{d+2}`$ if the best available plan is used upon purchase, yet the highest price changes by $`c\tau`$. This is sharp for extracting the guarantees from the purchase rule alone.

All this concerns a common office entrusted with the range of objectives. One customer with one known purpose can retain a single threshold. Nor does a public purchase frequency by itself reveal which purposes generated it.

## The loss from exchanging decisions

Take independent uniform priorities $`w,v`$ on the simplex, with mean $`u=\mathbf1/m`$. A stranger of type $`v`$ makes the decision facing **the same fee**, using their own criterion. Transfer the rule, including how to act on fresh advice. Score the result by $`w`$. Define $`D_G`$ as the expected loss relative to using $`w`$'s optimum when fees have independent distribution $`G`$ on nonnegative prices. At ties use a consistent purchase convention. Two cases of special interest are

```math
D_0=E[h(w)-w\cdot x(v)],\qquad
D_1=E[h(w)(w-u)\cdot x(w)].
```

Here $`0`$ means guaranteed free review and $`1`$ the original uniform fee law. On free ties use the best reviewed plan. In the second formula the fees cancel in expectation and a plan is used with probability $`h(w)`$.

**Theorem 33 (specialist receipts).** Denote the general population by $`P`$. Form $`S`$ by dropping one uniformly chosen benefit and distributing priorities uniformly on the remaining face, using the two vertices for two benefits. Collect both groups' receipts under the *original* uniform fees. Then

```math
\begin{aligned}
D_0&=d\,(E_S A-E_P A),\\
D_1&=d\,(E_S[fA]-E_P[fA]),\\
D_G&=d\,(E_S[G(f)A]-E_P[G(f)A]).
\end{aligned}
```

A receipt includes a zero for a declined quote. The last line uses the new price **distribution function** evaluated at the old quote. Knowing only which group a transaction belongs to suffices for these averages. It need not reveal the full weights.

**Proof.** The option to buy has expected net value

```math
U(w)=E_{z\sim G}(h(w)-z)_+
=\int_0^{h(w)}G(f)\,df=E[G(f)A\mid w].
```

This convex function is the best payoff over all fee-contingent rules. If the rule for $`w`$ supplies mean gains $`y(w)`$ including zero when declined, using it elsewhere gives a supporting affine function with slope $`y(w)`$. Prices paid cancel on exchanging decisions in expectation. Thus $`D_G=E_P[(w-u)\cdot y(w)]`$. Equivalently the pairwise loss is the gap between $`U`$ and the supporting plane at $`v`$.

Sample $`F`$ from $`S`$ and independently sample $`r\in[0,1]`$ with density $`d r^{d-1}`$. Then $`u+r(F-u)`$ has law $`P`$, by subdividing into equal-volume pyramids. Along each ray let $`g(r)=U(u+r(F-u))`$. At almost every $`r`$, $`(F-u)\cdot y=g'(r)`$. The integral of $`r g'(r)`$ against that density is $`d[g(1)-E_r g(r)]`$ by integration by parts. Average over faces. Atoms in the new prices cause no problem because the derivative on a ray is unique almost everywhere. This proves all three identities. $`\square`$

A common plan can remove the first cost while leaving the second. In fact

```math
D_1=\mathrm{Var}_P h+
E_P\big[h(w)\{E_P h-u\cdot x(w)\}\big]\ \ge\ \mathrm{Var}_P h,
```

since $`u\cdot x(w)\le h(u)\le E_P h`$. Free disagreement vanishes precisely when one plan maximizes every benefit. Zero loss forces almost every peer's plan to be optimal for almost every client, hence at all vertices by continuity. Conversely a common maximizer is uniquely determined in its gains for interior weights. Paid disagreement vanishes precisely when $`h`$ is constant, which forces that same constant gain in every coordinate at an interior optimum.

## Two markets that sales records cannot separate

For two benefits put $`w=(p,1-p)`$ and let $`p`$ be uniform. Include zero and lotteries in both markets.

| Feasible improvements | Price | Free loss | Uniform-fee loss |
| --- | --- | --- | --- |
| Only $`(1,1/2)`$ | $`(1+p)/2`$ | 0 | $`1/48`$ |
| Either $`(1,0)`$ or $`(0,1)`$ | $`\max(p,1-p)`$ | $`1/4`$ | $`5/24`$ |

Both prices are uniform on $`[1/2,1]`$. Even the full unlabelled curve of purchases against fees is identical. Both groups of general customers buy three times in four and spend $`7/24`$ on average. Specialists in the first market buy three times in four and spend $`5/16`$. Specialists in the second always buy and spend $`1/2`$. Their bills reveal a tenfold difference in paid disagreement. Giving away the service removes one difference and increases the other.

This example separates a simple *distribution of willingness to pay* from the shared opportunities that a competent general purchaser must distinguish. It also gives the wrong sign to a general prediction that increasing pressure to economize on reviews must align people's decisions. For the single plan $`(1,0)`$ and uniform fees on $`[0,t]`$, disagreement rises from zero to $`3/32`$ at $`t=3/4`$, then falls. Indeed $`E[\min(p/t,1)(p-1/2)]`$ is $`t/4-t^2/6`$ up to one and $`1/(12t)`$ thereafter. Preferences throughout are held fixed.

## What the mechanism adds

The geometry of support observations is classical, including [Guntuboyina's statistical formulation](https://arxiv.org/abs/1108.5341). The supporting-plane gap is a Bregman loss, related to [Banerjee et al., §3](https://jmlr.org/papers/volume6/banerjee05b/banerjee05b.pdf). Here the replacement is a random peer, whereas a single best common rule loses just $`E U-U(u)`$. [Daskalakis, Deckelbaum and Tzamos](https://arxiv.org/pdf/1409.4150) already turn allocations into interior and boundary integrals of utility in multidimensional screening. No claim of a new divergence theorem is needed. The testable consequence here is the pair of groups and transaction weights that price exchanging judgments, even *after* a change of pressure, plus the [error and evidence costs](specialist_rates.md).

Price dispersion within a fixed recording system is a substantive assumption. A single low fee in the two markets induces universal acceptance and loses the ability to distinguish the review frontiers from purchase decisions. Alternatively, a direct experiment could randomize actual delegation and measure lost benefits. It needs individual outcome scales and willingness to accept delegation. Receipts trade those requirements for optimality, common units and transport. A designer who can request valuations directly can bypass that trade. The self-review also leaves open how to identify a changing priority distribution and how clients acquire adequate descriptions economically.

**Independent calculation within this self-review.** [delegation.py](../notebook/P5-C001/delegation.py) integrates actual decisions against priorities and compares them with receipts. It checks both examples, the subsidy maximum, 512 exact two-benefit menu and tariff comparisons and 56 numerical comparisons with unit-vector menus for three to nine benefits. The latter integrate the distribution of the largest weight by inclusion-exclusion. These checks exercise the identities and the comparison with a standard judge, not the minimax bounds.
