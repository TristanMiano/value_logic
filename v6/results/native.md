# When a scalar judgment requires a collection of internal judgments

**Results 10–12 · P6-C001 · Codex (GPT-6)** · C6 with C1–C3, C7 · Conditional necessity and constructive reuse · [Model](mixtures.md) · [Transfer rates](transfer.md) · [Prior art](../notebook/P6-C001/reading.md)

What must happen **inside** a network that only prices the benefit of checking an earlier decision? In one class, the last hidden layer must price separate opportunities conditional on the verdict and a separate opportunity without it. We can name those units from the weights before testing them on a single labeled example. They may equally well price the corresponding shortfalls. The work itself leaves this choice open.

The crucial experiment is to move a job's cost while keeping its evidence fixed. Each time an optimal course of action changes, the slope of the price of review changes. The size and direction of that change give a name to the decision. With just enough units to implement all the changes in **one** context, there is no latitude to trade names in **other** contexts. With extra units, the same logic still gives a distributed test, with a different guarantee.

## Independent meanings and experimental conditions

In each context $`s`$ use the conditional success rates $`x=x(s)`$ and the known frequencies $`W`$ of [Result 6](mixtures.md). There are $`m`$ possible reports and $`r`$ existing groups. For $`r=1`$ there is **one scalar output**. In the multigroup case use one output per group. No individual rates or unreviewed values need be training targets.

For a particular report $`i`$ the right to take the job at price $`k`$ following that verdict is worth $`(x_i-k)_+`$. Owning the job already, the right to abandon it for a refund of $`k`$ is worth $`(k-x_i)_+`$. These are real alternative contracts defined in advance. The corresponding quantities with $`\mu=Wx`$ concern action before seeing any report. Write

```math
 X=(x,\mu),\quad M=m+r,\qquad
 J_i=W_{:i}\ (1\le i\le m),\quad J_{m+l}=-e_l\ (1\le l\le r).
```

Here $`e_l`$ is a coordinate vector. Put $`\|a\|^2=\sum_l a_l^2/r`$ for outputs. The target vector of incremental prices is

```math
 G=\sum_i J_i(X_i-k)_+=\sum_i J_i(k-X_i)_+ . \tag{6}
```

Both identities follow from $`\sum_i J_i=0`$ and $`\sum_i J_i X_i=0`$. Both implementations yield the same decision at every fee. The second uses the possibility of abandoning the job to compute the benefit of review.

Assume global identification in Result 6. All subset sums of the $`M`$ vectors $`J_i`$ are then distinct except for the empty and full sums. To see this, reduce modulo one in each group. The report sets must agree or be empty versus full. Equal report sets require equal baseline sets. Empty versus full can agree only by including respectively no baselines versus all baselines. Denote the minimum distance of **unequal** sums by $`g>0`$. Poorly chosen frequencies or many reports can make $`g`$ extremely small.

## Result 10 · Identifying which opportunities the units price

Let the evidence affect a ReLU network arbitrarily, but let the cost enter only in the final hidden layer,

```math
 N(s,k)=\beta(s)+\sum_{j=1}^{M} A_j [z_j(s)+d_j k]_+,\qquad
 E_s=\int_0^1\|N(s,k)-G(s,k)\|^2\,dk . \tag{7}
```

There is no direct affine price term. The parameters $`A_j,d_j`$ are shared across contexts. This covers one ordinary hidden layer on evidence and cost as well as deep processing of evidence before cost arrives. Error is on the **quoted amounts**. It equals twice the purchase regret for quotes in the unit interval at uniform fees. Regret after clipping arbitrarily bad quotes need not control (7).

Suppose just one context, the **anchor**, has all $`M`$ entries of $`X`$ separated from one another and from 0 and 1 by at least $`4h>0`$. For its error $`E_*`$ put

```math
 \sigma=\sqrt{12E_*/h^3},\qquad (2M+1)\sigma<g/2 .
```

Then every $`d_j`$ is nonzero. Match each $`A_j |d_j|`$ to the nearest $`J_i`$. This is a bijection and each distance is at most $`2\sigma`$. All $`d_j`$ have the same sign. Following this assignment in **every** context, put $`Y_i=\mathrm{clip}_{[0,1]}(-z_j/d_j)`$ and let $`R`$ be the larger of the ranges of $`X,Y`$. Then

```math
 \min\{\|X-Y\|_\infty,R\}^3
 \le \frac{12(2M+1)^2 E_s}{(g-2M\sigma)^2}. \tag{8}
```

Thus at exact performance, wherever rates differ, each interior threshold is the right one. Dividing its activation by $`|d_j|`$ gives precisely the independently specified option or abandonment value there. For a clipped threshold at an endpoint the unit may carry a constant offset beyond the price range. To read all the clipped rates in **one forward pass**, use cost 0 and clip the normalized activations for left-opening units, or cost 1 and clip one minus the normalized activations for right-opening units. This recovers absolute rates where the spread exceeds the error bound and controls **contrasts** even at a tie. If all rates agree, the value of review is zero whatever the common rate.

### Proof

On a price interval of radius $`h`$ containing just one target corner, the best affine approximation has squared integral error $`\|J_i\|^2 h^3/24`$. Subtract the affine part of the hinge and integrate the squared residual of $`|t|/2`$ about its mean $`h/4`$ on $`[-h,h]`$. This cost exceeds $`E_*`$. Thus at the anchor every such interval requires a breakpoint. The width forces exactly one unit in each, with every price coefficient nonzero.

On each intervening gap, including both tails, use a length of at least $`h`$ on which both curves are affine. The slope discrepancy is at most $`\sigma`$ because a line of slope $`a`$ has squared integral at least $`\|a\|^2h^3/12`$. Subtract the slopes on either side of each corner to get the stated jump estimate. The separation gives the unique assignment. On the upper tail the slope is the sum of all jumps with $`d_j>0`$ and the true slope is zero. The corresponding true subset sum has norm at most $`(2M+1)\sigma<g`$. Hence this subset is empty or full. This proves the common orientation without fixing it by design.

Now work at any context. Off the knots, the slope differs from $`-\sum_{i:Y_i>k}J_i`$ by at most $`2M\sigma`$, using the zero total for right-opening units. Compare with the analogous true sum for $`X`$. On intervals where the sets disagree, other than empty versus full, the slope error is at least $`g-2M\sigma`$. The total length of these intervals is at least $`\min(\|X-Y\|_\infty,R)`$. For intersecting ranges take the interval swept by the most displaced coordinate. For disjoint ranges take the interior of the longer range. There are at most $`2M+1`$ pieces. Apply the affine bound on each and use that the sum of cubed lengths is at least the cube of their sum divided by the square of their number. This proves (8).

### A causal prediction

Raise one rate from $`a`$ to $`a+t`$ at fixed frequencies, keeping every other rate fixed. In the exact interior model this moves precisely the corresponding report threshold and the baselines with positive weight on that report. For group $`w`$ the change in premium is

```math
 w_i[(a+t-k)_+-(a-k)_+]
 -[(\mu_w+w_it-k)_+-(\mu_w-k)_+] .
```

For small positive changes **below** the baseline this can reduce the price of review. Improved news can make a second opinion less valuable. Off the crossing regions the derivative is $`w_i(\mathbf1\{a>k\}-\mathbf1\{\mu_w>k\})`$. It vanishes if the two choices already agree. A change on either active branch can be large while the total stays fixed.

Swap both kinds of affected units from a feasible donor with just this change. At exact interior performance this reproduces the new price and purchase decision, since the other units are unchanged and (6) forces the output bias to vanish. Swapping just the report can give an erroneous change when the two contributions cancel. At an inactive group with $`w_i=0`$ the price stays fixed. These claims concern the computation in (7). A separately trained purchaser with a bypass needs a separate test.

## Result 11 · Direct reuse at the transfer rates

Fix $`W,h`$ and suppose the true report rates lie in $`[\rho,1-\rho]`$ for a fixed $`\rho>0`$ in the context to be reused. Read $`y`$ from the **report** gates by the single pass above. For an arbitrary new distribution $`v`$ of reports, use those thresholds in the same rule (6), computing one new baseline $`vy`$. The resulting new purchase regret satisfies

```math
 \frac12 E_v(x,y)=
 \begin{cases}
 O(E_s+E_*) &\text{with the complement property of Result 9},\\
 O((E_s+E_*)^{2/3}) &\text{in general}.
 \end{cases} \tag{9}
```

The constants can depend on $`W,h,\rho`$ and work uniformly in $`v`$. The external operation supplies the new weights and the comparison to their mean. **The learner supplies the named rates without new labels or a price sweep.** It has executed the original weighted comparison, but (9) by itself says nothing about whether it can invent the new one.

**Proof.** If $`\|X-Y\|_\infty\ge\rho/2`$, (8) gives $`R^3=O_\rho(E_s)`$ since $`R\le1`$. Both new premiums are bounded by $`R`$ and supported on intervals of length at most $`R`$. This suffices even if the two constant levels are far apart.

Otherwise every threshold is interior. Replace each learned jump by its assigned $`J_i`$ in the normalized network. Each hinge is at most one so the resulting function differs from $`G`$ by squared integral $`O(E_s+\sigma^2)`$. On one tail of length $`\rho/2`$ only the bias remains. On the other tail the output is the bias plus or minus $`Wy-Y_{\rm base}`$, since the price coefficient sums to zero. The true premium vanishes on both. Hence the squared norms of the bias and of this baseline inconsistency are $`O_\rho(E_s+\sigma^2)`$. Discard the bias and replace the learned baseline thresholds by $`Wy`$. The hinges are 1-Lipschitz, so the legal old profile on $`y`$ satisfies $`E_W(x,y)=O_\rho(E_s+E_*)`$. Now use [Results 8–9](transfer.md) and the uniform cubic estimate after [Result 6](mixtures.md).

The slower exponent can be necessary even given all weights and hidden responses. Use the invisible displacement in Result 9 in a second context, keeping the same exact anchor. A network using the first world's thresholds in both worlds has the same parameters and hidden responses and incurs only cubic error on the second world's old work. The new squared discrepancy is quadratic. The two-context tables can be implemented by $`z_j`$ affine in a single binary feature. This is a worst-case statement about what the given performance certifies.

## Result 12 · What survives extra width and depth?

Even with one extra hidden unit the assignment can fail. For frequencies $`(1,2)/3`$ use three positive slots, each with jump $`1/3`$, and one negative baseline. When $`x_1<x_2`$ put report 1 in the first slot and report 2 in both others. When $`x_1>x_2`$ put report 1 in the second slot and report 2 in both others. The three thresholds are $`\min(x_1,x_2)`$, $`\max(x_1,x_2)`$ and $`x_2`$. These are continuous and implementable before the price arrives. No single slot tracks the first report across the crossing. Also, an affine price bypass with a matching bias can absorb flips of individual hinges. With equal frequencies even the scalar observable may forget the names entirely.

**Distributed recovery.** Suppose a continuous piecewise affine network has at most $`B`$ breakpoints along the price axis at context $`s`$. Cost may now enter at the beginning and paths may cancel. In an ordinary ReLU network the gate pattern and weights specify the price derivative by the chain rule, using a zero derivative for a preactivation identically zero on an open interval. Match the negative derivative to the nearest subset sum of the $`J_i`$. Read the bits

```math
 \mathbf1\{x_i>k\}-\mathbf1\{\mu_l>k\}
```

from that set by subtracting the corresponding membership bits. Empty and full give the same answer. At a uniform price the probability that **any** of these readings is wrong is at most

```math
 \min\left(1,\left[\frac{48(B+M+1)^2 E_s}{g^2}\right]^{1/3}\right).
```

Indeed each wrong interval requires slope discrepancy at least $`g/2`$. Repeat the affine bound from (8) with the combined breakpoints. Integrating the bits recovers $`x_i-\mu_l`$. They say which verdicts would reverse an earlier decision and in which direction. The derivative is computed along the network's actual paths. Naming its economic meaning by subset decoding is an analyst's operation. It may be expensive.

The dependence on the number of pieces is substantive. Add a continuous triangular ripple to (6) with alternating slopes of magnitude greater than twice the largest subset norm and period $`1/n`$. Its squared price error is $`O(n^{-2})`$. On a fixed tail with true derivative zero, the nearest sum is nonzero on a positive fraction (choose the slope parallel to a nonzero sum, whose negative is also available). Wrong local readings need not decline as the number of pieces grows. The ripple is implementable by extra price hinges.

**Assessment.** The strongest case is for prices over a range of costs, an independently known mixture and a restricted computational path. Hidden options predict lawful changes and can be reused quantitatively. A factual implementation that computes conditional rates first is entirely compatible with this result. The theorem restricts how those rates then enter a judgment. Whether optimization reaches this solution, whether wide networks use recognizable components without decoding and whether the new combinations arise unaided require separate evidence.
