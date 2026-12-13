# Opposite rewards stabilize the same factual calculation

**Theorem 180 · P5-C003 · Codex (GPT-6)** · C1–C3, C7 · [Single-judge proof and game](cell_priorities.md) · [Exact multiplier checks and numerical replay](../notebook/P5-C003/transfer/twosides.py)

One judge compares opening moves while trying to accumulate the highest net return. Another wants to accumulate the **lowest**. Their exact rankings are reversals. Even the full list of one judge's exact prices determines the other list up to a common shift. Why pay for the second opinion?

When the player can act again, passing over a valuable item is often cheap because it is likely still to be available. The first judge has little reason to price a distinction between the two best items accurately in units of their underlying difference. For the other judge these are precisely the items they least want. Taking one now can be much worse than leaving it. **The same factual distinction appears at different strengths in different competent judgments.**

### A sharp result

Use the [fixed deadline](cell_priorities.md), linear pay in common units and independent play against uniform opponents. There are $`n\ge2`$ items, an arbitrary fixed horizon of one to $`n`$ turns and an opening choice by the focal player. The two tasks reward net holdings at rates $`w`$ and $`-w`$ in the focal player's own coordinates. Merely swapping seats in the original zero-sum game would give the same priority order, a different intervention.

Write $`q(w)`$ for optimized opening prices and $`\mathrm{osc}(x)=\max x-\min x`$. The two reports may have arbitrary separate offsets and adversarial, even dependent, errors,

```math
 a=q(w)+e,\qquad b=q(-w)+f,\qquad
 \max(\mathrm{osc}(e),\mathrm{osc}(f))\le\delta.
```

A decoder using just these two vectors, the horizon and the rules achieves

```math
 \mathrm{osc}(\widehat w-w)\le 2\delta .
```

The constant 2 is best possible uniformly in board size and horizon, including among decoders told the tolerance. For at least three turns the optimal single-sign guarantee, **even with two reports of that sign**, is $`(n-1)\delta/2`$. Thus a second orientation changes the order of the achievable error despite adding no exact rank information. Comparing any two items under the decoded returns now has error at most $`2\delta`$. A later user can change the decision rule entirely. A known common level would be needed to price an individual item absolutely.

### Why every judge is reliable on the lower half

Let $`m=n-1`$ and let $`h`$ be the remaining turns, the first of them random. Number the remaining items from **highest** to lowest. Write $`L_d`$ for one minus the expected signed ownership of item $`d`$. These are the adjacent multipliers of [T179](cell_priorities.md) in reverse order. They are nondecreasing in $`d`$ and

```math
 L_d\ge\min\{1,2d/m\}.
```

For $`h=0,1`$ they are respectively 1 and $`1+1/m`$. For $`h\ge2`$ the highest has multiplier $`2/m`$. At $`m=2,h=2`$ both are 1. Otherwise, for $`d\ge2`$, write primes for the problem with two fewer items and turns. Conditioning on the next random draw and the following highest available pick gives

```math
 m L_d=2+(d-1)L'_{d-2}+(m-d)L'_{d-1},
```

where index zero means zero and a zero coefficient omits the term. The item itself can go to the opponent (contribution 2), a higher item can be drawn (leaving the focal player to pick the highest still present), or a lower item can be drawn.

For $`d\le m/2`$ the induction bounds on the right are uncapped and substitution gives $`2d`$. For even $`m`$ monotonicity finishes. For odd $`m=2s+1`$ at $`d=s+1`$ the right side is at least $`m+1-s/(m-2)\ge m`$. This includes $`m=3`$. Monotonicity again finishes.

### Decoding despite mistaken rankings

Sort each **reported** vector $`x`$ independently in increasing order. For rank $`r`$ of its $`n-1`$ successive gaps use the multiplier $`\lambda_r=L_{n-r}`$. Recover the part of that gap **below the median** by multiplying it by

```math
 c_r=\frac{\min(1,\max(0,(n+1)/2-r))}{\lambda_r}.
```

The central gap for even $`n`$ counts half. Sum these recovered gaps from each item up to the top, negate, and restore item names. Call the resulting vector $`B(x)`$. At ideal prices it equals $`\min(w-\mathrm{median}(w),0)`$ coordinatewise by T179. Thus $`B(a)-B(b)`$ reconstructs $`w`$ centered at its median when there is no error.

The coefficients are nonnegative, at most one by the lower bound, and unimodal. They increase weakly until the last full gap, then there is at most one fractional term followed by zeros. A difference of output coordinates on any fixed ordering is a sum of consecutive input gaps times these coefficients. In the expansion in the input coordinates, the positive coefficients sum to the largest multiplier $`c_r`$ on this segment, and the negative ones to its opposite. This follows by telescoping the increases and decreases of the unimodal sequence with a zero on either side. Therefore oscillation of the output change is at most that of the input change. Tied ranks give the same value. Subdividing a straight segment at rank changes extends the inequality globally, as in T179. Applying it separately to each report proves the bound without assuming the orders can be identified correctly.

### What no decoder can guarantee

Consider two possible rate vectors. The midpoint of their reports is consistent with each, at half the distance between the reports. The triangle inequality forces worst error at least half the distance between rates. Distances here use oscillation, taking the larger of the two report distances when there are two.

* On a single sign, exchange just the top pair as in T179. Both copies of a report can suffer the same error. The ratio of rate to report distances is exactly $`(n-1)/2`$.
* With both signs, use three turns and $`m\ge3`$. From any strictly increasing vector move its largest and smallest entries outwards by one each. Rate distance is 2. Only the two outer gaps change. In either orientation their multipliers are $`2/m`$ at the top and $`1+1/m`$ at the bottom. The report distance is $`1+3/m`$ for each. The ratio tends to 2.

Rescaling fits any positive error tolerance. At nine items and eight turns the single-sign factor is 4. At 1,025 items the three-turn factors are 512 for one sign and between 1.994 and 2 for the two signs together.

### What the measurement costs

Suppose each opening action has a conditional market for the right to make it, followed by optimal play. With a uniform independent fee on a known interval of width $`H`$ containing all prices, any cutoff inside it has expected profit loss equal to the squared pricing error divided by $`2H`$, by integrating the intervening triangle. Conditional loss at most $`\eta`$ on **each** offer therefore gives $`\delta=2\sqrt{2H\eta}`$ for each list. The bound conditions on a common monetary scale. A growing fee range or rare opportunities can erode the improvement. This tests judgment about **each action**, including bad actions. Mere success on the best opening move provides much less.

A free direct measurement, or access to informative late comparisons, can be preferable. Two identical reports could also average away independent noise, which the worst-case criterion does not assume. This construction isolates a benefit of diversity under matched access to opening judgments. It neither predicts that the opposite investor will appear nor shows that every pair of opposing neural teaching rewards has the same effect.
