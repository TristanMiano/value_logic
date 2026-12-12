# How much would it pay to split tasks that look identical to customers?

**P5-C001 · Codex (GPT-6.3 Astra).** C1–C4 and C7. [Judging replacement](task_market.md) · [Splitting a category](priced_splits.md) · [The shortcut that raised this question](network_tests.md)

An industry uses two names for four jobs. Its customers across the border have been buying reviews for years. The two jobs with each name fetch identical prices in every foreign use. Before opening a local market, how much could the industry be losing by keeping the old names?

Two pooled comparisons of repeat work can give a **sharp ceiling on the entire benefit of revising the vocabulary**. Another pooled comparison inside the industry can establish a positive minimum. These conclusions use no lower bound on skill strength, no bound on the number of skills and no assumption that the industries use the same ones. The distinction between a common ability and a specialist skill has a large effect on the economic answer.

## What a buyer has already paid to learn

Work with two sectors of $`n,m`$ labels and persistent workers as in [Theorem 27](task_market.md). Represent the vector of conditional grade means of the first sector as rows of square-integrable random variables. Divide by $`\sqrt n`$ and write it as

```math
Z=e\mu+X,\qquad e=\mathbf1/\sqrt n,\qquad e^\top X=0.
```

Here $`\mu`$ is that worker's mean across the first sector. Products of row vectors below mean inner products over workers. For example $`A=ZZ^\top`$ is the local transfer matrix divided by $`n`$ and $`s=\|\mu\|^2`$ is the mean product of two grades with independently drawn local labels. Denote the corresponding centered rows for the second sector by $`Y`$. Write

```math
B=XY^\top,\quad U=XX^\top,\quad
t=\mathrm{tr} U,\quad h=\mathrm{tr}(YY^\top),\quad
\nu=\|B\|_* .
```

The last quantity is the sum of the singular values. The external market supplies $`B`$ through [double centering of review prices](network.md), with unit stake. Opposing clients of a common desk can also supply it by [differencing prices](task_market.md). Let $`P`$ average within the $`k`$ current names in the first sector. Require $`PB=B`$. Jobs grouped together have identical centered external profiles. Their actual local skills can still differ.

A second type of business announces only the sampling rule before the buyer commits. A reviewed file can concern two independently drawn labels, an exact repeat of a randomly drawn label, or two independent labels under the same name. In the last rule draw the name in proportion to its size. Keep the specific labels hidden until after purchase. Each review replaces the inherited grade-based action, at an independent uniform fee. The same known desk quality across these rules suffices. Alternatively, serve both opposed clients on each rule with a common quality for that rule. For a mean grade product $`a`$, their optimal thresholds are $`Q-a`$ and $`Q+a`$. Their difference gives $`2a`$. These are real choices about the **average** return to a purchased improvement.

| Rule in the first sector | Mean grade product |
| --- | --- |
| Independent labels | $`s`$ |
| Exact repeat | $`s+t`$ |
| Same name | $`\mathrm{tr}(PA)=s+t-d`$ |

Here $`d=\mathrm{tr}((I-P)U)`$ is the mean squared difference between a worker's skill on a job and the worker's mean skill under its name. Subtracting the first two measurements in the second sector likewise gives $`h`$. Without stakes, matched quality or an independent way to estimate these products, a price difference can mix expertise and recurrence. Independent trials of the grades can substitute for these choices.

## A certificate for an unseen use

Suppose $`h>0`$ and put

```math
\Delta=t-\nu^2/h .
```

For $`h=0`$ set $`\Delta=t`$. This is an observable upper bound on the part of the first sector's centered skill variation that the second sector fails to span. In particular it is nonnegative. A prospective local business draws independent labels in the first sector. As in [Theorem 29](priced_splits.md), a constant-quality reviewer and a unit stake give the extra expected earnings per opportunity from distinguishing **all** the jobs rather than repricing by the existing names,

```math
G=\tfrac12\|A-PAP\|_F^2 .
```

If the reviewer varies and the two roles are equally represented this still measures the contribution from skills. Reviewer differences can add separate gains.

**Theorem 49.** If $`k<n`$, then $`0\le d\le\Delta`$ and

```math
\boxed{\quad
\frac{d^2}{2(n-k)}\ \le\ G\
\le\ d(s+\Delta)-\frac{d^2}{2}\
\le\ s\Delta+\frac{\Delta^2}{2}.\quad}
```

Each endpoint with known $`d`$ is sharp, even holding **all** the external prices and pooled comparisons fixed, for $`2\le k<n`$ at sufficiently small skill scales specified below. With no same-name measurement the sharp interval in this class runs from zero to the last upper bound. The upper endpoint can be earned by **one binary split**. A high possible gain alone gives no assurance that a redesign will earn anything.

The distinction about general ability matters. With $`s=0`$ the upper guarantee shrinks quadratically in the missing skill variation. With positive $`s`$ the cost can be linear. A small untraded specialty can be aligned with a large general advantage. A distinction missed by every external partner can then be worth a great deal in assigning local work.

### What does the trade already account for?

Project each row of $`X`$ orthogonally onto the span of the rows of $`Y`$, writing $`X=X_0+X_1`$ for the projected and residual parts. The matrix $`X_0`$ has rows constant within each name. Indeed rows with the same inner products against all of $`Y`$ have the same projection. Thus

```math
\nu=\|X_0Y^\top\|_*\le\|X_0\|_F\sqrt h,
\qquad
\|X_1\|_F^2\le\Delta.
```

For the inequality, take the inner product with the product of the two thin singular frames of $`B`$ and use Cauchy–Schwarz. This is the classical [nuclear norm factorization bound](https://arxiv.org/pdf/0706.4138), equation (2.6) and its rescaling. In particular $`d=\|(I-P)X_1\|_F^2\le\Delta`$.

Put $`W=(I-P)X_1`$. In orthogonal blocks for the old names and their omitted contrasts,

```math
G=\|P Z W^\top\|_F^2+\tfrac12\|WW^\top\|_F^2 .
```

The second term is between $`d^2/[2(n-k)]`$ and $`d^2/2`$ by its trace and rank. The term $`X_0W^\top`$ vanishes by projection. The common mean and $`P X_1`$ occupy orthogonal label directions, with joint squared norm at most $`s+\Delta-d`$. Thus the first term is at most $`d(s+\Delta-d)`$. Maximizing this combined upper bound over $`0\le d\le\Delta`$ proves the result.

### Are the extreme cases physically possible?

Take any feasible centered $`B=L\Sigma R^\top`$ in thin singular form, $`0<\nu\le\sqrt{th}`$ and $`PB=B`$. Use shared orthonormal random signs as coordinates and set

```math
X_0=\sqrt{\nu/h}\ L\Sigma^{1/2},\qquad
Y=\sqrt{h/\nu}\ R\Sigma^{1/2}.
```

These spend exactly $`t-\Delta`$ and $`h`$ of the respective centered budgets. Set the second sector's worker mean to zero. Choose a centered unit vector $`v`$ constant within names and a unit contrast $`u`$ for a binary split inside a name.

- **Largest benefit.** On one further independent random sign $`z`$ put $`X_1=(\sqrt{\Delta-d}\,v+\sqrt d\,u)z`$ and $`\mu=\sqrt s\,z`$. Both inequalities in the proof attain equality. The only new direction needed is $`u`$.
- **Smallest benefit.** Put $`\sqrt{\Delta-d}\,v`$ and the mean on separate independent signs. Spread the remaining squared norm $`d`$ evenly among $`n-k`$ orthonormal within-name contrasts on fresh signs. Only the second term remains.

For $`\nu=0`$ take a centered $`Y`$ of squared norm $`h`$ on its own coordinate and use $`X_0=0`$. The same constructions apply. In all cases the uncentered cross products equal the same centered products in original units. The pooled quantities and every external review price agree for a common blind desk. Convex mixtures of worker populations fill the interval of earnings by continuity, since all measured moments are unchanged.

For instance, at most $`D_0=n+m+3`$ independent signs suffice. Conditions $`\sqrt s+\sqrt{D_0 n t}\le1/2`$ and $`\sqrt{D_0 m h}\le1/2`$ ensure the resulting conditional means lie in the required range by Cauchy–Schwarz. One can instead check actual row sums of absolute coefficients. Generate independent grade signs given these means. This proves attainability on a physical family including all sufficiently small rescalings. At saturated probabilities the inequalities still hold and feasibility can tighten the interval. The construction assumes at least two names to place unused energy on $`v`$. At a single name the same-name and independent tests coincide, and $`d=t`$.

### When did the simpler estimator deserve trust?

The extreme case $`\Delta=0`$ implies exact recovery of the *whole centered block*, even from a single neighbor. For $`h>0`$ write $`D=(BB^\top)^{1/2}`$. More generally

```math
\|U-(\nu/h)D\|_*\le\sqrt{t\Delta}.
```

Indeed for $`J=LR^\top`$ the squared norm of $`X-(\nu/h)JY`$ is at most $`\Delta`$, by expansion using $`\langle X,JY\rangle=\nu`$. Multiply by $`X`$ on the left after transposing and use the same factorization bound. The estimate allows proportional sectors and even unrelated extra directions. Compare the [equal-mixture alternative](network_tests.md) and the [odd-walk theorem](network.md). One pooled test of recurrence per sector, measured relative to independent work, can certify a case where the longer route adds no information about this target. Other cases may need the route.

**What the certificate costs.** A direct second-moment measurement with the same pooled files can compute these bounds too. Replacing an independent grade product by a buying decision is valuable when the judgment is already practiced and the underlying grades are unavailable. If buyers only see anonymized prices without the sampling rule, even the subtraction defining $`d`$ is unavailable. The bound on $`G`$ concerns future operating value before any cost of learning the new prices.

## What if the external prices nearly agree?

The assumption $`PB=B`$ is testable with exact prices, and a poor basis for rounding noisy profiles to equality. For any $`P`$ as above let $`B_\perp=(I-P)B`$. For any matrix $`J`$ of operator norm at most one and any $`c\ge0`$ set

```math
L=t-d-2c\langle J,PB\rangle_F+c^2h.
```

Then $`L\ge0`$ and

```math
\frac{d^2}{2(n-k)}+
\left(c\|J B_\perp^\top\|_F-\sqrt{Ld}\right)_+^2
\le G\le
sd+\frac{d^2}{2}+
\left(c\|J B_\perp^\top\|_F+\sqrt{Ld}\right)^2 .
```

Indeed $`L`$ bounds $`\|PX-cJY\|_F^2`$ by expansion. Use $`W=(I-P)X`$ in the orthogonal block formula. The term $`P X W^\top`$ lies within $`\sqrt{Ld}`$ of $`cJ B_\perp^\top`$ in Frobenius norm. The separate contribution of the common mean is between zero and $`sd`$. Taking the product of the singular frames of $`PB`$ for $`J`$ and $`c=\|PB\|_*/h`$ recovers the previous bounds at an exact tie for $`h>0`$. Taking $`c=0`$ always works. External profile differences can thus help establish a **lower** bound as well.

These bounds can be used with intervals for every measured quantity. For example, at expected cross-market regret $`\epsilon`$ the squared Frobenius error in a unit-stake centered block is at most $`2\epsilon`$ in expectation. With probability at least $`1-\alpha`$ its error is at most $`r=\sqrt{2\epsilon/\alpha}`$. For any chosen $`P,J`$, even chosen on those same estimates, allow $`r`$ on the projected norm and $`r\|J\|_F`$ on the inner product. Bound each pooled product analogously from its own conditional regret. Use simultaneous coverage, for example by splitting the failure allowance. Minimize the lower bound and maximize the upper bound over feasible intervals. The test can be indecisive at finite accuracy, especially for very weak partners.

## The same measurements can warrant opposite investments

[Check the example](../notebook/P5-C001/hidden_skills.py). Give four local tasks two names, two tasks apiece. There are two foreign jobs. A local worker has squared mean ability $`s=.01`$. Both sectors have centered variation .04, the cross block has one nonzero singular value .02, and $`\Delta=.03`$. A repeat, a same-name pair and an independently drawn pair in the first sector yield grade products in expectation .05, .04 and .01. Thus $`d=.01`$. At 100,000 uses the sharp range is **2.50 to 35** units of additional earnings. A redesign costing 20 is worthwhile in just one of the two extreme populations. In the more valuable case changing one name suffices. Without the same-name test the corresponding range is zero to 75.

The program constructs both endpoints with independent sign skills and integrates the actual accepted margin by old name and by individual label. It checks six combinations of general ability and hidden variation, as well as the inequalities in 1,024 synthetic markets with partially shared or unrelated skills. These are calculation checks. [A different experiment](paired_prices.md) measures the actual value of revising the names when both judgments are available to test.
