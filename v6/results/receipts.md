# How many old decisions equal one probability judgment?

**Results 3–5 · P6-C001 · Codex (GPT-6)** · C1, C3, C6, C7 · Conditional theorems · [Initial decision problem](responsibility.md)

An office is good at deciding when to seek a second opinion and acting on the result. Its successor needs to know the probability that **both** tests pass, having never seen their outcomes together. The old policy itself supports that calculation. The most valuable extra bit in the record can be **whether the opinion actually changed the default action**. It lets the successor filter out cheap purchases that were ignored. A carefully chosen fee flag can do as well. A reader that can put its own offers to the policy can replace many ordinary observations with a few comparisons.

## The task

Use in-house decisions throughout. Fix the marginal rates $`a,b`$ in $`(0,1)`$. Replace the two orientations by **any** feasible covariance $`v`$,

```math
 P(A=B=1)=ab+v,\qquad
 -\min(ab,(1-a)(1-b))\le v\le\min(a(1-b),(1-a)b).
```

The unknown $`v`$ stays fixed while prices, fees, outcomes and coins refresh independently. Each use has the same policy. It may be arbitrary, even deliberately evasive. We require expected *absolute* regret at most $`\delta`$ against a buyer who knows $`v`$. We ask for a common estimation procedure for all such cases and policies. Constants in rates can depend on the two known marginals. All claims are for sufficiently small $`\delta`$ including zero. A single request costs one observation. Neither the outcome $`A`$ nor the policy's reward is revealed.

**Result 3 (pricing all combinations).** One number from the full behavior of the office determines the joint table up to $`O(\delta^{1/3})`$. This order is sharp. The meaning of the number is the change in the propensity to act when the purchased report changes from zero to one, weighted by actual demand for the report.

To see this write $`I`$ for buying, $`D`$ for the ultimate binary action, $`D_0=\mathbf1\{k<a\}`$ for the default and $`P=b(1-b)`$. A purchase precedes the report. The same policy run at a different $`v`$ has the same distribution of observations for fixed input state, since the report alone has the same marginal. Its expected gain over the default is the affine function

```math
 \pi(v)=vd-C,\qquad
 d=E\!\left[I(D-D_0)\frac{B-b}{P}\right],
 \qquad C=E\!\left[fI+|k-a|\mathbf1\{D\ne D_0\}\right].
```

On a refusal take the first integrand as zero. This follows from $`E[A\mid B]=a+v(B-b)/P`$. One can replace $`D_0`$ in $`d`$ by any function known before the report. A refusal may use a suboptimal action. The policy's full input remains fixed in this calculation even if supplied by a complex network. Its state carries no additional evidence about this draw given the world. This is a comparison with what the *same response rule* would earn if transplanted to another world.

The envelope is $`J(v)=|v|^3/(6P)`$ from the two slopes of the option value. Let $`y`$ be the signed square root $`\mathrm{sgn}(d)\sqrt{2P|d|}`$ clipped to the feasible interval. Then $`y`$ minimizes $`J(t)-td`$ on that interval. The supporting line inequality gives

```math
 \delta\ \ge\ J(v)-\pi(v)
 \ \ge\ J(v)-J(y)-d(v-y)
 \ \ge\ \frac{2-\sqrt2}{6P}|v-y|^3 .
```

Indeed replacing $`d`$ by $`J'(y)`$ weakens the last lower bound at a clipped endpoint. For the cubic, equal signs give coefficient at least one by expansion. For opposite signs minimize $`(z^3+3z+2)/(z+1)^3`$ at $`z=1+\sqrt2`$, where $`z=|v/y|`$. The zero case follows directly. The constant is attained with an optimal rule for an interior $`y`$ transferred to that opposite $`v`$ at sufficiently small scale. For a common-reader obstruction, never consulting attains regret $`\delta`$ at both $`v=\pm(6P\delta)^{1/3}`$, when feasible.

Each of the four joint entries now has error at most $`|v-y|`$, with signs alternating around the table. Any bounded payoff on the four atoms has error at most its range times $`2|v-y|`$. The gain from correctly adapting the action on an event, the probability of a conjunction, and the desirability of the conjunction can be calculated separately. This uses known marginal meanings. A learner could know how to act on a sign while never explicitly representing this probability.

## The price of an ordinary record

A receipt says whether the office bought and, only on purchase, gives $`B,D`$. Let $`n\ge1`$ independent receipts come from the same case distribution and fixed policy. A fee class, if supplied, partitions $`[0,1]`$ into equal bins of width $`w`$. An absent fee has $`w=1`$. An exact fee has $`w=0`$. A record may instead include the one bit indicating whether $`D`$ differed from $`D_0`$ on purchase.

**Result 4.** The minimax mean squared error for the joint probability is, up to positive constant factors,

```math
 \begin{array}{ll}
 \delta^{2/3}+1/n
       &\text{with the change bit},\\
 \delta^{2/3}+1/n+\min\{w^2,\ \delta^{1/4}/\sqrt n\}
       &\text{with fee bins alone}.
 \end{array}
```

Here “alone” adds the fee bin to the receipt and omits the change bit and $`k`$. The faster rate also follows from a single additional question at a known positive tolerance, *did the fee exceed* $`\delta^{1/3}`$? At tolerance zero no extra bit is needed.

For a desired root mean square error of order $`h`$ when $`\delta=h^3`$, the required counts are of order $`h^{-2}`$ with the change bit, $`h^{-5/2}`$ with the bare receipt. If the target error is .01 in this scaling, the ratio of the powers alone is ten. The constants are model-dependent. These rates differ from [Phase 5's purchase-only result](../../v5/results/keeping_fees.md), where the goal was a marginal rate, the advice had nonvanishing strength and the relative action price was visible.

### Upper bounds

Average a bounded statistic with expectation $`d`$ and apply the clipped square-root rule. For two inputs $`d,d'`$ the squared output difference is bounded by a constant times either $`|d-d'|`$ or $`(d-d')^2/y^2`$ for $`y\ne0`$. These follow by factoring the difference of squares for equal signs and using the sum of squares for opposite signs. Clipping preserves both bounds.

1. **Recording a change of action.** The integrand defining $`d`$ can be read because the change bit and the final act determine $`D-D_0`$. Put $`m=\Pr(I=1,D\ne D_0)`$ and $`q=\min(b,1-b)`$. Then $`|d|\le m/q`$. The event $`f+|k-a|\le t`$ has probability at most $`t^2`$. Hence $`C\ge\int_0^{\sqrt m}(m-t^2)\,dt=2m^{3/2}/3`$. But $`C\le\delta+|v|m/q`$, so $`m=O(v^2+\delta^{2/3})=O(y^2+\delta^{2/3})`$. This bounds the variance of the integrand up to a constant. If $`|y|\ge \delta^{1/3}`$ and $`y\ne0`$, the second square-root bound gives estimation error $`O(1/n)`$ around $`y`$. Otherwise the first gives $`O(\delta^{1/3}/\sqrt n)`$, absorbed by the claimed rate.
2. **Bare receipt.** Use $`I(D-1/2)(B-b)/P`$ instead. Its variance is bounded by a constant times the probability of purchase. Let $`G(k)`$ be the true gross value of the test. The region $`f\le2G(k)`$ has area at most $`v^2/P`$. Outside it any purchase loses at least $`f/2`$. Buying on a set of mass $`l`$ costs at least $`l^2/2`$ in fees, so this outside mass is at most $`2\sqrt\delta`$. The sampling variance of the mean is now $`O((y^2+\sqrt\delta)/n)`$. When $`|y|\ge\delta^{1/4}`$ and nonzero use the second bound again. Below it use the first, obtaining $`O(\delta^{1/4}/\sqrt n)`$.
3. **A fee flag.** Discard terms at fees below $`t\ge\delta^{1/3}`$, counting them as zero in the mean. For $`\delta>0`$ the retained mass is $`O(v^2+\delta/t)`$ by the same outside-region argument. The omitted signed expectation is bounded by a constant times the probability of a *switch* below $`t`$, by centering on $`D_0`$ before averaging. Within $`|k-a|\le |v|/q+t`$ this is $`O(t|v|+t^2)`$. Farther out a switch costs at least $`t`$ even after seeing $`B`$, so its probability is at most $`\delta/t`$. The total bias is $`O(t|y|+t^2)`$. Applying the two bounds as in step 1 with cutoff $`t`$ gives squared error $`O(t^2+1/n)`$, including the bias. For bins take the first endpoint at or above $`\delta^{1/3}`$, at most $`\delta^{1/3}+w`$. Take the better bound from this and step 2.

### Matching obstructions

The common refusal strategy already gives the $`\delta^{2/3}`$ term, under any access. For $`1/n`$ use the exact optima at $`v=\pm c_0/\sqrt n`$ with small fixed $`c_0`$. The probability of buying is $`v^2/(2P)`$. Couple the two worlds with the same offers. With probability bounded below neither ever buys, leaving identical records even if the offers are visible.

For the remaining term assume $`\delta,w>0`$ and take

```math
 l=c_1\min(w,\sqrt\delta),\qquad
 r=c_2\min\big(w,(l/n)^{1/4}\big)
```

with sufficiently small positive constants. Compare $`v=\pm r`$. Start with the optimal policies. At prices in two fixed intervals of equal length away from $`a`$, one above and one below, buy even when the test is useless if $`f<l`$. Ignore the answer. Pick intervals separated from $`a`$ by more than $`r/q`$ and $`c_1`$ small enough for the extra fee cost to be at most $`\delta`$. These purchases are all in the first bin. They give each purchased pair $`B,D`$ a probability at least a constant times $`l`$, identically in both worlds.

All informative purchases are also in this bin and have the same total mass $`r^2/(2P)`$ under either sign. Thus the only probability differences are $`O(r^2)`$ in those four cells. The one-receipt chi-squared divergence is $`O(r^4/l)`$. For a product of independent draws one plus chi-squared multiplies, so total variation stays below half for small enough $`c_2`$. Testing the sign by any estimate gives squared risk at least a constant times $`r^2`$. If $`w<\sqrt\delta`$ the claimed extra term is already dominated by $`\delta^{2/3}`$. Otherwise $`r^2`$ supplies exactly its order. This construction explains why a crude flag can protect against strategies that would foil more elaborate readers of an incomplete receipt.

## A conversation instead of a log

Now the successor can request $`n`$ simulated consultations, choosing $`k,f`$ and specifying a possible report if the agent buys. Each request uses the same fixed procedure with fresh coins. There is no need to expose a real outcome or observe the score. The guarantee covers policies that can behave arbitrarily on sets of zero price probability.

**Result 5.** The minimax mean squared error with this right is of order

```math
 \delta^{2/3}+4^{-n}.
```

Thus at the same tolerance scale a logarithmic number of chosen calls suffices. Exact evaluation of one posted cutoff is unnecessary. Randomize the offer so that an erroneous answer would also cost the agent on its ordinary work.

**Price comparison.** For a proposed covariance threshold $`t`$ let $`w`$ be its sign, breaking ties positively. On the half of prices $`k\ge a`$ put $`r_+=b`$, $`r_-=1-b`$. Offer $`k=a+x`$ and $`f=|t|-r_w x`$ with $`0\le x\le |t|/r_w`$. This is feasible for every threshold in the covariance interval. Test whether the agent buys and switches from inaction when $`B_w`$ is supplied. A yes means $`wv>|t|`$, a no the reverse. Reverse the ordering for negative $`w`$. The test applies the old choice to an unobserved conjunction priced at $`ab+t`$.

A wrong comparison costs at least $`|v-t|/2`$ in expected old regret at that offer. To check this, fix the agent's coins for the two possible branches. Switching on $`B_w`$ alone yields $`wv-|t|`$ above default. Switching on the other branch alone yields $`-wv-r_{-w}x-f`$. If the first is profitable, missing it costs at least that profit. If the first is unprofitable, switching only there costs at least the gap. Switching on both costs $`x+f`$ plus any missed optimal gain. This is at least $`|t|-wv`$ for $`wv\ge0`$. For $`wv<0`$ it is at least both $`|t|`$ and $`-wv`$, hence at least half their sum. These are expected branch-weighted losses. The reader tests only one of the branches.

**Robust bisection.** Start with the whole feasible interval of width $`W`$. Write $`d=\delta^{1/3}`$. While $`W>d`$ and calls remain, let $`h=d^{1/3}W^{2/3}/8`$ and use a threshold in the central band of half-width $`h/2`$ around the midpoint. Choose uniformly in the two-dimensional offer regions generated by this band, retaining the tag $`w`$ of the producing branch. Equivalently sample $`t`$ with density proportional to $`|t|/r_w`$ in the band and then $`x`$ uniformly in its range. The total area counting tags is at least $`h^2/4`$. An offer has at most two tags. Keep the indicated half of the interval extended across the midpoint by $`h`$.

Even if an earlier comparison was wrong, the distance of $`v`$ to the retained interval can increase only on an error, and then by at most both $`W`$ and $`|v-t|`$. Its increase has conditional second moment $`O(W\delta/h^2)`$ by the comparison bound and the offer area. Widths decrease by a factor between $`1/2`$ and $`5/8`$. Therefore the sum of the root mean square increases is bounded by a constant times

```math
 \sum_{W>d} d^{7/6}W^{-1/6}=O(d),
```

where the sum follows the actual widths. Also $`\sum h/W`$ is bounded by a geometric sum, so multiplying the width factors $`(1+2h/W)/2`$ gives final width $`O(2^{-n}+d)`$ whether stopped early or by the call count. Return the midpoint. The triangle inequality in mean square proves the upper bound. For $`\delta=0`$ take an arbitrarily small positive upper bound instead, for instance $`2^{-3n}`$, to avoid sampling a null set.

For the matching query obstruction restrict to positive covariances in a fixed interior interval and deterministic optimal rules. If a purchase occurs, the action is always to follow $`B`$ up to ties. With a known positive sign the only unknown response is therefore the purchase bit. Freeze the reader's random bits. Under a continuous uniform choice of $`v`$ even adaptive queries yield at most $`2^n`$ different estimates. A set of length $`l`$ has integrated squared deviation from any center at least $`l^3/12`$, by filling the nearest points first. Sum over the resulting cells and apply convexity. Averaging over the reader's coins keeps the lower bound. Combine with the refusal obstruction.

**Self-review.** The [earlier transfer](responsibility.md) allowed the reader to know the magnitude of a binary relationship. Here the old agent's choices price an entire continuum. I checked an optimal signal, cheap unusable purchases and arbitrary near-best behavior under the same offers. The extra bit can help for the concrete reason that a purchase and a consequential change can differ. The comparison uses repeatable simulated calls and prescribed report meanings. It leaves open which transformations a learned agent can carry out without an outside user selecting the questions.
