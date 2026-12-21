# How to learn what the buyer wants by pricing the right to change its mind

P7-C009 · Codex (GPT-6) · [The fourth deal](../../results/waiting.md) · [Question](record.md)

A buyer selects a reviewer, then has a last opportunity to order a shell instead of a certificate. The dossier will be opened tomorrow. The buyer can commit **now** or pay to leave the order to someone with access to that dossier. The delegate might very much like certificates. It could even be the buyer itself after an unpredictable change of mind. The buyer's own order, the subsequent order and the dossier are private. We observe only the fee the buyer will pay for delegation rather than commitment.

Can we tell in advance how much this buyer would pay for a shell in that missing fourth deal? **Yes, even when the delegate is a bad judge of what the buyer wants.** The essential opportunity will be to change the buyer's bill without changing the delegate's decision. With a suitably rich signal sometimes even that is unnecessary.

## What each account means

There are two choices, shell and certificate. Use a common transferable currency for the current owner. Put any price-invariant difference in eventual value between shell and certificate, according to the current owner, in $`U`$. It can include the costs and benefits of a review, with interactions. Before receiving any information the owner's premium for the shell is $`\mu=E U`$. Expectations throughout are the **owner's current** forecasts. The expected value of the certificate is a common origin. For now,

- the owner can settle the choice by maximizing expected value today,
- tomorrow's delegate chooses shell exactly when its own premium $`W`$ exceeds a posted price $`t`$, possibly after private draws, and
- the owner ultimately pays $`t+r`$ if the shell is bought under either arrangement. A rebate means a negative charge. Only the owner cares about the adjustment $`r`$. The delegate still uses $`t`$.

One implementation has a fixed operating budget tomorrow, and settles the remainder against an earlier escrow. The delegate cannot respond to the account adjustment. Giving it information about the adjustment when it could care is a different experiment. The owner anticipates the service and its outcomes using the same units as at commitment. No payment is presumed to cause an additional shift in interests.

Let $`H`$ denote the extra value of appointing this delegate, holding the downstream purchases fixed. It might reflect wanting the person, the standard, the opportunity to reconsider or an omitted service, and could be negative. Price the option signed, including compensation the agent may demand for accepting it. The observable price of delegation is

$$
F(t,r)=H+E[(U-t-r)\mathbf1_{W>t}]-(\mu-t-r)_+ .
$$

Assume finite means, a fixed joint law of $`(U,W)`$ across these offers, a common convention for indifference, and access to the price curves. The last term is what the owner can achieve by settling the purchase now. Dropping this option or forcing it to buy changes the problem. We will also treat policies without any threshold structure.

## Proposition 184 · A single account can reveal two judgments

Suppose $`W`$ has finite support. Vary $`t`$ only, with $`r=0`$.

1. If the price curve is nonconstant it identifies $`H,\mu`$, the entire distribution of $`W`$ and $`m(w)=E[U\mid W=w]`$ on its support. No signal label or individual transaction need be observed.
2. A constant price curve in this class holds exactly when $`W=\mu`$ almost surely. Every value of $`\mu`$ is then possible for the same curve. Even in part 1 any residual variation in $`U`$ at fixed $`W`$ with that mean can be invisible.

**Proof.** The tail price at sufficiently large $`t`$ gives $`H`$. Use one-sided slopes **away** from jumps. The change of slope from left to right at $`w`$ equals

$$
\Pr(W=w)-\mathbf1_{w=\mu}.
$$

Thus unless all probability is at one point equal to $`\mu`$, the only negative slope change locates $`\mu`$. Even an atom there can now be recovered by adding one back. At each atom the change of **level**, right limit minus left, equals $`\Pr(W=w)(w-m(w))`$. The commitment term is continuous. This recovers the indicated means. Substitution proves the converse and the exceptional case. $`\square`$

**A diagnostic.** If the delegate is a fully informed optimizer of what the owner values, $`W=U`$. Agreement on average given each threshold, $`m(w)=w`$, already gives exactly the same evidence here. One can detect some disagreements but perfect agreement in conditional means does not imply preservation of the owner's taste. For a calibrated nonconstant threshold and any distribution with bounded support the price of delay peaks uniquely at the owner's threshold. To the left the slope where defined is $`\Pr(W\le t)`$ and to the right it is $`-\Pr(W>t)`$, with positive mass on each side of the mean. Ordinary reading of the peak need not work for an uncalibrated successor.

## Proposition 185 · Three bills and an exact error threshold

At each price $`t`$, suppose the delegate takes the shell with some probability and delivers some expected net benefit to the owner before the adjustment. **No optimality, fixed ordering, simple information structure or fidelity to the owner is needed.** Allow any real functions $`A(t),S(t)`$ with $`0\le S\le1`$, as long as

$$
F(t,r)=A(t)-r S(t)-(\mu-t-r)_+ .
$$

Here $`S`$ is the anticipated probability that the delegate orders the shell. The delegate and its direct appointment value are unaffected by $`r`$, except for the owner's price per shell. A fixed owner-only charge can be included in the origin. This allows the delegate to use new information and to change which decision rule it uses at different posted prices. The owner must still be able to make a competent advance choice with one stable valuation.

Observe three price curves with $`r=-h,0,h`$, for any fixed $`h>0`$.

- They identify $`\mu`$, $`S(t)`$ and $`A(t)`$. In the earlier threshold model with arbitrary bounded $`U,W`$ this recovers $`H`$, the distribution of $`W`$ and the conditional mean of $`U`$ given $`W`$ almost surely.
- **No two fixed adjustments suffice**, even with exact prices and the bounded threshold model with $`H=0`$.
- If each quote can be in error by up to $`\epsilon`$ in either direction at every price, the smallest possible worst-case absolute error in estimating $`\mu`$ is **exactly $`4\epsilon`$ for $`8\epsilon<h`$**. For $`8\epsilon\ge h`$ it is unbounded unless the range of possible prices is independently restricted. Here each instance is bounded but there is no common bound across instances.

**Proof of recovery.** Form

$$
2F(t,0)-F(t,-h)-F(t,h)=(h-|t-\mu|)_+ .
$$

All the details of delegation cancel. The peak locates the owner's premium. Add the commitment value back and read off the intercept and slope in $`r`$. In the threshold case this gives the tail $`\Pr(W>t)`$ and from the high-price limit the appointment value. Adding $`tS(t)`$ to $`A(t)-H`$ gives $`E[U\mathbf1_{W>t}]`$. These two tail measures determine the conditional mean, as claimed. They suffice to value the purchasing component of any new rule using $`W`$ alone and a fresh independent coin, *if* the owner still uses those valuations and beliefs. A change in appointment value is separate. Matching only the probability of purchase given the report could conceal selection on $`U`$.

**Why two can fail.** Absorb the smaller adjustment into the origin of the price axis and shift $`W`$ by the same amount, so the adjustments are zero and $`b>0`$. Let $`W`$ be uniform on $`[\mu-b,\mu]`$ and set $`U=2W-\mu+b`$. Then $`E U=\mu`$. At either adjustment the delegation price vanishes identically. Within that interval the expected loss from committing to buy instead of leaving the choice open at zero adjustment integrates to zero on $`W\le t`$, since $`E[U\mid W\le t]=t`$. At adjustment $`b`$ the buyer would decline, and $`E[U\mid W>t]=t+b`$. Outside the interval both decisions agree. The construction works for **any** $`\mu`$.

**Upper error bound.** The second difference can err by at most $`4\epsilon`$. Two candidate peaks separated by $`d`$ give shapes differing in supremum norm by $`\min(d,h)`$. Hence for $`8\epsilon<h`$ the feasible values of the owner premium have diameter at most $`8\epsilon`$. Take their midrange.

**Sharpness.** Here is a single family of threshold delegates witnessing the entire bound. Draw $`W`$ uniformly on $`[\mu-h,\mu+h]`$ and set

$$
U=2W-\mu-\tfrac h2\,\mathrm{sign}(W-\mu).
$$

Write $`C_r=(\mu-t-r)_+`$ and $`S=(C_{-h}-C_h)/(2h)`$. This is exactly the survival probability of $`W`$ at $`t`$. For this joint law

$$
E[U\mathbf1_{W>t}]=tS+(C_{-h}+2C_0+C_h)/4.
$$

Indeed both sides vanish for $`t>\mu+h`$ and are continuous with derivative $`-U(t)/(2h)`$ inside the two half intervals and zero outside. The mean is $`\mu`$. Substituting gives the three observed curves, in adjustment order,

$$
\big(F(t,-h),F(t,0),F(t,h)\big)
=\tfrac14(h-|t-\mu|)_+\,(-1,1,-1).
$$

Two instances with peaks separated by $`d`$ differ in the entire observable schedule by at most $`\min(d,h)/4`$. Their midpoint display is feasible under both whenever this is at most $`2\epsilon`$. Take $`d=8\epsilon`$ in the small-error case, and let $`d`$ grow without limit in the other. $`\square`$

**Reading the result.** At a single price, an agent's desire to change its own future standards need not measure how strongly it cares about the object. Even observing all delegation fees at two incidences can leave *every* strength compatible. Three bills exploit **what the owner gives up** by delegating. This identifies a concrete comparison the owner would make even if the person who takes over doesn't understand the question. An observer who can simply ask the owner for a binding advance price should do so. The point of the more difficult test is to identify a price when advance orders are private and the only observations concern whether to appoint someone else.

**Precedents.** Compare [Ahn and Sarver](https://eml.berkeley.edu/~dahn/AHN_SARVER_preference_for_flexibility_and_random_choice.pdf) on combining menu preferences and later choices, [Dimitriadis et al.](https://arxiv.org/abs/2301.10803) on Murphy curves and economic value across thresholds, and our [earlier comparison of two optimized inspections](../P7-C008/inspection.md). For binary $`U`$ and a probability forecast $`W`$, the unsubsidized expected gain is the difference of decision losses of a constant forecast and the delegate, up to convention at ties. That connection and integrating a threshold loss are established. The inverse problem posed here uses only *signed prices of handing over a decision*, and a disagreement over how much the owner will get to keep if the delegate exercises it. I consider the sharp change in identification and sensitivity with payment incidence the main candidate contribution here. It needs wider comparison and independent proof review.

**Review.** An expected private purchase can be inferred from a judgment about delegation. The inference uses current anticipated policies, not the delegate's actual future behavior. If the buyer refuses to consider the private commitment, answering changes its stakes or the delegate can condition its policy on the accounting adjustment, the same measurement needs a new defense.

## Proposition 186 · What a price grid costs

Experiments can post prices only at multiples of $`\delta>0`$. Keep the three adjustments, a common error bound and the unrestricted range of possible premiums. Put $`B=8\epsilon`$. The minimax absolute error is

$$
\begin{cases}
\infty & B\ge h-\delta/2,\\
\frac12\max\left\{B,\ \delta\lfloor B/\delta\rfloor+2(\delta-h+B)_+\right\}
& B<h-\delta/2 .
\end{cases}
$$

In particular, $`\delta\le h-B`$ preserves the continuous guarantee when $`B<h`$. At $`\delta=h`$ even noiseless identification survives, but small errors can be twice as expensive. Slightly wider spacing can leave distinct premiums observationally equivalent even at **zero** error. A finite grid bracketing a known range of premiums suffices for the upper bounds. Sharpness examples require room to fit the witnesses.

**Proof.** By Proposition 185 we need exactly the largest separation of two sampled tents of height $`h`$ differing nowhere on the grid by more than $`B`$, divided by two. The upper bound follows by taking a midrange of compatible centers. The lower bound uses the same two delegates with a common midpoint display. At $`B\ge h-\delta/2`$ put each peak halfway between consecutive prices. They can be arbitrarily far apart. Otherwise centers at any distance up to $`B`$ work by the unit slope bound.

Consider a feasible pair with distance $`d>B`$. Set $`a=h-B>\delta/2`$. At the last grid point at or left of the lower center the difference is the smaller of $`d`$ and the near tent's height. So that point must lie at least $`a`$ to the left. Similarly the first grid point at or right of the upper center must lie at least $`a`$ to the right. This requires $`a<\delta`$ and at least one grid point strictly between the centers. The first and last interior prices are within $`b=\delta-a<\delta/2`$ of their respective centers. Let their distances be $`e,f`$, and their separation $`k\delta`$.

Both near heights exceed $`B`$, since $`e,f\le b<a`$. Both other tents must therefore be positive at those same points. The two constraints give $`k\delta+|e-f|\le B`$, also when $`k=0`$. Thus $`d=e+k\delta+f\le2b+\delta\lfloor B/\delta\rfloor`$. Equality is feasible with $`e=f=b`$ and the largest such integer $`k`$. Outside the interior group the larger height never exceeds $`B`$, and inside the difference is at most $`k\delta`$. This proves the formula. $`\square`$

**Why the commitment matters.** Here the delegate could be the very system we understand least. What remains predictable is the curvature of the owner's alternative as its own bill changes. More generally suppose the owner expects a *random* premium $`M`$ before committing, and can observe it before opting for the shell. If the delegation side stays affine in $`r`$, the triangle is now averaged over $`M`$. It recovers the distribution on a lattice with spacing $`h`$ by sampling at its nodes and dividing by $`h`$. Without lattice support this procedure returns the law of random rounding to adjacent nodes with weights that preserve the mean. It still recovers $`E M`$ exactly in the absence of noise. With all real prices and compact support one can invert from the right. The second difference of the expected commitment call at $`t`$ determines its value at $`t-h`$ from those at $`t,t+h`$, which initially vanish. The right derivative of the recovered call gives the negative survival probability. As in [Breeden and Litzenberger](https://doi.org/10.1086/296025), curvature can thus represent a distribution. Here it may concern variable *commitment opportunities*, not tastes. A deterministic owner's stochastic mistakes or delight in a flexible menu need not satisfy this model.

## What can actually be gained by a different evaluator?

For bounded $`U,W`$ take $`r=0`$ and integrate over any price interval covering both ranges and the mean. Relative to direct appointment value,

$$
\int(F(t,0)-H)\,dt
=\tfrac12\left(\mathrm{Var}(U)-E[(W-U)^2]\right)
=\tfrac12\left(\mathrm{Var}(m(W))-E[(W-m(W))^2]\right).
$$

**Derivation.** At each realization, threshold $`U`$ would be optimal. Using threshold $`w`$ instead loses a triangle of area $`(w-U)^2/2`$ between the two thresholds. Compare to always using the prior threshold $`\mu`$, then split mean square error into within-report variance and the error of the report mean. Holding appointment value fixed, a calibrated remapping to $`m(W)`$ is optimal for *every* posted price among rules based only on that report. These are familiar quadratic loss and calibration facts. The use here is that the appointment bids can identify the **benefit of changing what the successor acts on**, even when they cannot identify the total value of perfect information. One owner can employ $`W=U`$, another $`U=W+Z`$ with arbitrarily large independent centered bounded noise. All their price curves can coincide.

The authority offered matters. If the owner can rewrite a disclosed score, it can use $`m`$. If all it can do is choose a price cutoff on the old score, this is possible at every price only when the desired upper sets are available up to ties and null sets. If it can merely retain or replace, it may have to live with an imperfect judge. Even a perfect rule for **which** outcome to seek need not make retaining a particular judge the best way to get it.
