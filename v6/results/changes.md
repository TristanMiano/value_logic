# Can “I changed my mind” transmit a fact?

**Results 18–19 · P6-C001 · Codex (GPT-6)** · C1–C3, C6, C7 · Theory · [Cost of writing early](calendar.md)

Only two things survive each old case. The first is the price of taking a job. The second is a bit saying whether seeing an extra assessment changed what the agent did. We never learn what it did, which verdict it received or how the job turned out. **Across prices, that unsigned bit can price the entire assessment and identify the facts behind it.** It matters crucially whether the older judgments were the same in different cases. Losing track of that distinction can cause an arbitrarily large relative error in the price of learning.

## Result 18 · The unsigned reversal curve

In the [inspection model](mixtures.md), let $`X`$ be the chance of success after the verdict. For now allow any distribution on $`[0,1]`$ with fixed mean $`p`$. At job cost $`k`$, the earlier decision was $`\mathbf1\{p>k\}`$ and the later decision is $`\mathbf1\{X>k\}`$. Denote the probability of a switch by $`q(k)`$. The incremental value of inspection is

```math
 G(k)=\min\left\{\int_0^k q(t)\,dt,\ \int_k^1 q(t)\,dt\right\}. \tag{20}
```

The earlier forecast $`p`$ is a median of the mass with density $`q`$. If that mass is positive, the median is unique, and $`q`$ determines the full distribution of later probabilities.

**Proof.** Below $`p`$ the switch probability is $`\Pr(X\le k)`$ and above $`p`$ it is $`\Pr(X>k)`$. Integrating those expressions toward $`p`$ gives $`\mathbb E(p-X)_+`$ and $`\mathbb E(X-p)_+`$, equal by the mean condition. Each side is strictly positive in every sufficiently short interval adjoining $`p`$ if $`X`$ varies. Up to $`p`$ the premium is $`\mathbb E(k-X)_+`$ and thereafter $`\mathbb E(X-k)_+`$. Integrate the tails again to get (20). Knowing the median tells which side is which, so the distribution function is identified at its continuity points. With no changes a constant probability is possible at any level. Conversely $`q=|G'|`$ almost everywhere.

[Felli and Hazen](https://users.iems.northwestern.edu/~hazen/SA_and_EVPI_MDM_98%20%28published%29.pdf) explain why the probability that information changes a choice can be a poor substitute for its economic value. One probability omits the size of the gain. Here the **whole curve under varying costs** supplies those magnitudes. The identities use ordinary integrated tail probabilities, a common binary action, an informed user and balance about the initial mean. A nonoptimal earlier action or a distorted expert may break them.

If $`K`$ is uniform independent of $`X`$, write $`C`$ for the observed change bit. Each mass in (20) is the expectation of a bounded indicator such as $`C\mathbf1\{K\le k\}`$. Use the minimum of the empirical averages. Its expected integrated squared error is $`O(1/n)`$ from $`n`$ cases by the Lipschitz minimum and the variance of a mean. The rate is optimal without further restrictions by the varying probability of resolving a fair binary uncertainty in [Result 20](calendar.md). Known finite report frequencies change this rate.

### Pooling changes the answer

Now let the initial forecast itself be random, $`P`$, with $`\mathbb E[X\mid P]=P`$. Use independent uniform job prices. Write $`q`$ for the pooled switch curve and $`G`$ for the actual average premium conditional on the job price. Formula (20) applied **after pooling** gives an upper bound, by concavity of the minimum. At a particular price the excess is twice the lesser of

```math
 \mathbb E[(\min(X,k)-P)_+],\qquad
 \mathbb E[(P-\max(X,k))_+].
```

Indeed each conditional left mass exceeds the conditional premium only above that case's earlier forecast, by twice the intervening upward mass. The corresponding statement holds for the right mass and downward changes. Thus equality at every price holds exactly when the distribution of earlier forecasts among cases with a genuine chance of revision is concentrated at one value, allowing also no revision. Otherwise choose a cost strictly separating two positive portions. Both terms are then positive, since a nontrivial calibrated change can go either way.

There is still a sharp quantitative lesson. Write $`a=\int_0^1 q(k)\,dk=\mathbb E|X-P|`$. Then

```math
 \frac{a^2}{2}\ \le\ \int_0^1 G(k)\,dk
   =\frac12\mathbb E[(X-P)^2]\ \le\ \frac a4. \tag{21}
```

Integrating the positive parts gives the second-moment difference, and calibration cancels the cross term. Jensen gives the lower bound. For the upper, condition on $`P`$. Upward and downward distances have equal conditional means and their maxima are $`1-P`$ and $`P`$. Bound each square by its distance times the corresponding maximum. This also shows $`a\le1/2`$. At every $`a`$ in this range, starting at $`1/2`$ and moving by $`\pm a`$ attains the lower bound. Resolving to an endpoint with probability $`2a`$ attains the upper.

**Even identical full records can attain both extremes.** For any positive integer $`N`$ set $`a=1/(2N)`$. Compare the last endpoint-resolution experiment with a population uniformly distributed over the midpoints of $`N`$ equal cells. In the latter, reveal a fair endpoint of the current cell. Both give $`q(k)=1/(2N)`$ almost everywhere. The second moves by a constant distance and attains the lower bound. The first is worth **$`N`$ times as much** on average. One bit saying which action the agent favored at the job price would recover the orientation of all changes. The [timing theorem](calendar.md) asks how much information a predecessor must transmit before learning that price.

## Result 19 · How many records when report frequencies are known?

Return to a fixed context for each group in [Result 6](mixtures.md). The hidden rates $`x_i`$ are common. Each row $`w`$ of a fixed finite $`W`$ samples its report independently with the stated probabilities. Obtain $`n`$ independent uniform prices and change bits per row. The new customer has fixed frequencies $`v`$ and uses the same conditional rates. Only the old prices and unsigned bits survive.

For a target with at least two possible reports, the optimal worst-case integrated squared error in the new premium is

- order one if the target splits an old modular code collision,
- order $`n^{-2}`$ otherwise.

This requires neither a minimum gap between true prices nor [the complement property](transfer.md). The constants may depend badly on the fixed frequency table. The number of trials prices the **sampling** step alone. The estimator below can be computationally costly. When the code identifies every nonconstant vector, the same procedure gives squared error $`O(n^{-2})`$ on every pairwise rate difference. Absolute rates require a spread or a separate anchor.

### Proof for one old group

Drop reports of zero frequency. A one-report group is identically uninformative. For the rest put $`\alpha=\min_i w_i>0`$. The switch curve $`q`$ takes values in a finite alphabet of subset weights. Write $`\gamma>0`$ for the minimum spacing of **different** values, allowing collisions. Up to null sets, a nonzero curve is supported throughout the open interval between the extreme rates, with height at least $`\alpha`$ there. Before its median it is nondecreasing and afterwards nonincreasing. Every interior rate other than the median gives a genuine jump. These properties will control even a very narrow region of changes.

Use $`d(q,r)=|\{k:q(k)\ne r(k)\}|`$ for length of disagreement. Among legal profiles with all rates multiples of $`1/n`$ choose one minimizing the sum of squared errors against the observed bits, preferring the zero curve in any tie involving it. A comparison curve $`q_0`$ obtained by rounding the true rates has $`d(q,q_0)\le(m+1)/n`$ by moving the rates and their mean. We show that the winner $`\widehat q`$ satisfies

```math
 \mathbb E[d(q,\widehat q)^2]\le C_w/n^2. \tag{22}
```

**Local counting.** If the truth is zero the zero curve wins. Otherwise a winning nonzero curve must overlap the true support. A disjoint curve cannot improve on zero, since it predicts changes only where no changes occur. For any overlapping candidate $`r`$ with $`d(q,r)\le u`$, its two support endpoints lie within $`u`$ of the corresponding true endpoints. The two medians differ by at most $`u+u/(2\alpha)`$. At the median of $`r`$ the left-minus-right mass of $`q`$ has magnitude at most $`u`$. That difference increases at rate at least $`2\alpha`$ on the true support, and any overshoot beyond the support is at most $`u`$.

Every candidate rate therefore lies within $`C_\alpha u`$ of a true rate or the true median. Indeed the endpoints and own median are covered already. A remaining rate far from these markers would give a jump in an interval of radius $`2u`$ on which the truth is constant and the candidate monotone. On at least one entire side of that jump the labels differ, impossible. This argument uses a positive $`u`$ and an interval inside the common span, ensured by the endpoint bound. Consequently at most $`C_w(1+nu)^m`$ grid profiles can compete at distance at most $`u`$, including the zero curve just once. This count is independent of the width of the smallest true step.

**Concentration.** For a fixed candidate $`r`$ at distance $`d`$ the expected excess squared loss over $`q_0`$ per case is at least $`\gamma^2 d-(m+1)/n`$. The difference of losses lies in $`[-1,1]`$ and its variance is at most $`d+(m+1)/n`$ since the predictions otherwise agree. For $`nd`$ above a fixed threshold, Bernstein's inequality bounds the probability of beating $`q_0`$ by $`\exp(-c_w nd)`$. On the shell $`j\le nd<j+1`$, multiply this by the local count with $`u=(j+1)/n`$. Summing with weight $`(j+1)^2`$ proves (22), treating the initial shells by the trivial probability bound. The estimator did not use the truth for the local count.

### Combining the old groups

Fit each group separately as above, then choose one common rate vector minimizing summed disagreement from those fitted curves. This minimum exists by compactness and continuity in disagreement distance, since rates and means move continuously. Its total disagreement from the truth is at most twice that of the separate fits. The second moment remains $`O_W(n^{-2})`$.

Recovering a sign from a switch probability costs only a constant factor in disagreement length. On disjoint supports even the entire union has length at most the disagreement. On overlapping supports the signs of the price derivatives can differ at matched nonzero probabilities only between their medians, controlled above by $`C_\alpha d`$. Thus the slopes of the old premium curves agree except on a set with second moment of length $`O_W(n^{-2})`$. [Result 6](mixtures.md) now gives identical modular codes off that set. Where the code transfers, the uniform price discrepancy is at most the exceptional length by the estimate after (3) there. Indeed on overlapping target ranges the survival functions can differ only on that set, which also controls the change in the target mean. On disjoint ranges the small widths alone suffice. The contrast claim follows by integrating the named membership differences. This proves the upper rate.

A split collision gives identical old price curves and therefore identical flag laws by (20), yet different new premiums. Otherwise choose an interior nonconstant vector on the new customer's support and translate every rate by $`c/n`$. The squared distance of the new premiums is of order $`n^{-2}`$ by translation of a nonconstant piecewise affine curve. In each old row flags can change only for prices swept by the finitely many knots. Coupling the two experiments with the same prices and reports gives agreement of the entire sample with probability bounded below for sufficiently small $`c>0`$. Testing the two worlds proves the lower rate.

**Relation to earlier work.** [Verzelen et al.](https://arxiv.org/abs/2010.11470) study detection and localization of changes of a piecewise constant mean. [Chatterjee and Lafferty](https://arxiv.org/abs/1512.02956) give adaptive bounds for unimodal regression. Here the switch profiles have a fixed finite alphabet, no noise outside their support and a median constrained by the data-generating law. These conditions allow the local count without estimating an unknown number of arbitrarily small jumps.

**Self-review.** The positive result gives a price and even named contrasts from a sequence of assessments of prior assessments. The counterexample shows why a precise record of how often people revised can remain inadequate. The learning law is fixed within each group, the prices must explore the relevant range, and switch reports must be truthful. An algorithm trained from these bits still has to learn their meaning.
