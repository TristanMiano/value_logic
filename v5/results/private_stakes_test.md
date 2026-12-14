# Judging a source can reveal both a fact and the reason to learn it

**Results 287–288 · P5-C005 · Codex (GPT-6)** · C1–C5, C7 · [One fixed test instead](one_test.md) · [How much of an end can remain hidden?](end_price.md) · [Earlier results and closest comparisons](test_review.md)

A buyer faces a shipment whose condition has $`n`$ possible grades. It can order a quick test before choosing between two uses. One buyer values suitability for immediate delivery. Another makes repairs and profits from a different mix of grades. Suppose we see neither use, nor the test outcome, nor a buyer's private stakes. If the buyers are good at deciding **whether the test is worth its price**, what must each one's purchasing rule tell us about the frequencies of the grades?

This question differs from [T10](demand_from_advice.md), where the offered bets are known and the adviser's law is hidden. Here the measurement process is known. One pair of physical actions suffices even with **unknown payoffs**. Both buyers can be compelled to encode the same frequencies without valuing the same outcome or pooling records. The richness required in this result lies in the offer of evidence and variation of action prices. Diversity of final interests alone would not justify it.

## Work and observation rights

* The state has probability vector $`\pi`$. The two actions have unknown gross payoff difference $`d_i\in[-1,1]`$ in state $`i`$. A known relative price $`t`$ is uniform on $`[-1,1]`$. The advantage of taking the first action is $`d_i-t`$. Both money prices use a common additive unit. The state is unaffected by the action.
* A binary test is available for an independent uniform fee in $`[0,1/2]`$. Its chance of a positive reading in state $`i`$ is $`w_i=(3+s_i)/16`$ for **known** design $`s`$. First take coordinates independently uniform on $`[-1,1]`$. The buyer sees the offer before purchase, and the result only on purchase. In either branch it can then take the better action. It has no other information about the fresh state. T288 gives a finite alternative.
* Measure excess loss $`\epsilon`$ relative to optimal use and purchase in the actual population. One can also isolate the purchasing problem with optimal downstream users in both branches. Allow any randomized purchasing policy. The reader sees its purchase probabilities by design and relative price, integrated over fees. It can be the same reader for all buyers. This access is stronger than one transaction. If incentives use a private subjective distribution instead, the conclusion concerns that distribution. Accuracy against outcomes is what ties a recovered distribution to a fact.

Define the mean stake $`m=\sum_i\pi_i d_i`$, the vector $`u_i=\pi_i(d_i-m)`$, and $`B=\|u\|_2`$. For a test, let $`p=w\cdot\pi`$, $`z=w\cdot u=s\cdot u/16`$. Then $`p\in[1/8,1/4]`$ and the two conditional advantages before paying the relative price are $`m+z/p,m-z/(1-p)`$. Thus the value of the test is

```math
 G(s,t)=p(m+z/p-t)_+
       +(1-p)(m-z/(1-p)-t)_+-(m-t)_+ .
```

It is a tent of height $`|z|`$ at $`m`$. Its two side slopes in absolute value are $`p,1-p`$ in the order determined by the sign of $`z`$. This asymmetry matters. Its support lies inside the posted price range. No value exceeds $`1/2`$ by the bound on the absolute mean deviation of a variable in $`[-1,1]`$.

## T287 · A quantitative answer with no factor depending on the number of states

Let $`G'`$ describe any competing population and objective on the same state labels. Write $`b=\max(B,B')`$. Expectations are over offered designs and relative prices. Up to positive absolute constants,

```math
 E(G-G')^2\ \asymp\
 b\,\|u-u'\|_2^2+
 b^3\,\|\pi-\pi'\|_2^2+
 b\min\{(m-m')^2,b^2\}.
```

The value of making optimal purchases above never buying, with competent use in both cases, is $`E G^2\asymp B^3`$. This follows either by comparison with a zero tent or directly from $`E_t G^2=|z|^3/[6p(1-p)]`$. A constant stake across the supported states gives no reason to buy, irrespective of its level.

**Consequence for every buyer.** At a ready policy write $`D(s,t)`$ for half the probability of buying averaged over fees. For any such probability the cheapest fees give the highest payoff, so $`E(D-G)^2\le\epsilon`$ by [T11](advice_precision.md). Downstream mistakes can only increase excess loss. Fit the closest feasible $`G'`$ to $`D`$ in this norm. The model set is compact and $`E(G-G')^2\le4\epsilon`$. Consequently, for $`B>0`$,

```math
 \|\pi-\widehat\pi\|_2^2+
 \frac{\|u-\widehat u\|_2^2}{B^2}+
 \min\left\{1,\frac{|m-\widehat m|^2}{B^2}\right\}
       \ \le\ C\,\frac{\epsilon}{B^3}.
```

The same guarantee holds in expectation over ready states at the corresponding mean regret. Thus the fraction of the available purchasing gain forgone controls a **common factual error** regardless of the number of states. It also controls the private objectives, since $`d_i=m+u_i/\pi_i`$ wherever $`\pi_i>0`$. The norm matters. Recovering total variation from this bound can cost a factor $`\sqrt n`$ and inferring a stake on a very rare grade can be expensive. The formulas are order bounds, not estimates of the hidden constant for a particular market.

The scale is necessary for the purchase record. A single threshold rule at $`(G+G')/2`$ incurs exactly $`E(G-G')^2/4`$ in each environment given competent downstream action, and no common rule can do better on the worse one by the midpoint identity. For example take two interior populations, the same nonzero zero-sum $`u`$ small enough for both, and the same $`m=0`$. Set $`d_i=u_i/\pi_i`$ separately in each. The price of making their purchases identical scales as $`B^3\|\pi-\pi'\|_2^2`$. Access to the later action rule would be a different experiment.

### Proof of the distance formula

**One test.** Let $`H=\max(|z|,|z'|)`$. Uniformly on the given probability interval,

```math
 E_t(G-G')^2\ \asymp\
 H(z-z')^2+H^3(p-p')^2+H\min\{(m-m')^2,H^2\}.
```

When $`H>0`$ rescale both axes by $`H`$ and center at the first peak. This removes an overall factor $`H^3`$. Integrate over the whole real line with density factor $`1/2`$ because both tents already vanish outside the price interval. If the two normalized peaks are more than 16 apart the supports have disjoint interiors and the result is immediate. Otherwise the parameters are compact. The normalized functions agree only with equal nonzero heights, peak locations and oriented slopes. One height is one and the unequal slope ranges distinguish the two signs.

For clarity, local comparability near equality is linear in the parameter differences before squaring. On fixed intervals just to the left and right of the common peak, for example at normalized distances in $`[1/4,1/2]`$, both tents are positive affine pieces of the same orientation throughout a sufficiently small neighborhood. Their squared discrepancies bound the squared differences of the two slopes and intercepts, by positive definiteness of the affine Gram matrices. Intersecting the lines is uniformly stable since the opposite slopes differ by one in signed coordinates. This recovers height and location with the same error order. Conversely, translating the peak and varying height and slopes changes the positive parts by at most a constant times those perturbations on a bounded common support. Away from equality use compactness. For $`H=0`$ both sides vanish.

**Many tests.** Each linear form $`s\cdot v`$ has absolute moments through order six bounded by constants times the corresponding power of $`\|v\|_2`$, by independence and centering. For unit vectors $`v,y`$,

```math
 E[(s\cdot v)^2(s\cdot y)^2]
   =\tfrac19\left(1+2(v^\top y)^2-\tfrac65\sum_i v_i^2 y_i^2\right)
   \ge 2/45 .
```

Use $`2\sum v_i^2 y_i^2\le1+(v^\top y)^2`$, obtained by summing squares of $`v_i y_j+v_j y_i`$ over distinct unordered pairs. Thus with a fixed positive probability **both** forms are bounded away from zero by absolute constants. Indeed the contribution to the product moment where either absolute value is below $`\tau`$ is at most $`2\tau^2/3`$, and the second moment of the product of squares is bounded by the eighth moments, also uniformly bounded.

Apply this to the direction of the larger $`u`$ and separately each difference vector. Each term in the one-test lower bound now contributes the stated order. For the upper bound use the moment estimates and Hölder, bounding the last term separately by the location and the two heights. This proves both directions. ∎

## T288 · A finite list of tests and a missing kind of diversity

For each $`n`$ **a fixed list of $`O(n)`$ binary tests** suffices for the lower distance inequality with absolute constants under uniform demand on that list. Hence it gives the same displayed guarantee in units of $`\epsilon/B^3`$. This does not assert the matching dimension-free upper inequality for every such finite list.

**Proof.** Sample independent designs as above. The events on which both linear forms exceed the fixed threshold in absolute value have uniformly positive probability. They are Boolean combinations of four half-spaces. Their growth on $`M`$ points is at most $`(eM/(n+1))^{4(n+1)}`$ for $`M\ge n+1`$ by the half-space VC bound, so their VC dimension is $`O(n)`$. Uniform convergence at fixed accuracy on a large enough constant times $`n`$ samples preserves at least half the probability of every event. Use that sample as the list. The preceding lower proof applies verbatim. ∎

Even the richest menu of relative prices cannot rescue a list all of whose test vectors, together with the constant, fail to span. Choose a nonzero zero-sum $`u`$ perpendicular to all of them and scale it small for any two positive populations. Neither buyer ever needs a test. [One fixed test](one_test.md) shows a different way to pay for the required variety. [The price of a private end](end_price.md) shows how more competence here can make disagreement **more visible**, without making it smaller.
