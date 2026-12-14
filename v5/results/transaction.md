# What does keeping the price of a check buy?

**Results 271–272 · P5-C005 · Codex (GPT-6)** · C1–C3, C5, C7 · [What can travel beyond sign tasks?](public_labels.md) · [Test design](../notebook/P5-C005/bike_design.md)

A dispatcher has made a recommendation about the shift in which a customer will arrive. It can stand by it, losing one if wrong, or pay to confirm the correct shift. Suppose we retain only whether it checked. Two groups of cases may have the same average check rate but very different concentrations of mistakes. **With the price retained as well, one transaction can have exactly the same threshold for forcing a binary fact as a description of the entire response rule.** The *amount* it reveals above that threshold can be much smaller.

## Contract and competence

A case has an independently settled binary fact $`Y`$ with both classes present. A service can pay $`K`$ to open a record identifying the case or stay uninformed. The purchase is before any case-specific information or question, with independent randomization allowed. After opening grant even the unasked fact to the service. It is free to withhold information through subsequent choices.

For each use $`j`$ a standing plan is wrong with probability $`p_j`$ on the case. The use is drawn with fixed probabilities independent of the case. A verified correction costs a fresh fee $`F`$ uniform on $`[0,1]`$. Verification always settles the issue. There is no free reversal in this two-action contract. Let $`A`$ indicate checking. Loss is $`p_j`$ for relying and $`F`$ for checking, so the informed cutoff is $`p_j`$. Standing advice is judged by **when to override it**, even though nobody asks the service for a probability.

Measure expected net saving against the best rule without case information, which checks below the within-use prior error rate. The informed gross optimum over it is

```math
 W=\tfrac12 E_j\,\mathrm{Var}(p_j),\qquad
 P=\max(0,W-K)
```

for net optimum $`P`$. Indeed checking up to $`q`$ costs $`p_j(1-q)+q^2/2`$. This is the cheapest possible policy with check probability $`q`$ and costs $`(p_j-q)^2/2`$ extra over the informed rule. Use unconditional original fees and jobs for evaluating performance even when the observer selects visits.

Group uses by the public label $`G`$. It can identify the use or be constant. The observer sees $`G,A`$ and possibly $`F`$. For a given $`G`$, write $`p`$ for the random error rate from drawing both case and use within the group, and put $`Z=Y-EY`$, $`v=E Z^2`$.

## T271 · Three prices of complete concealment

Call $`H`$ the least forgone gross saving among procedures that have opened the record and make the observed transaction independent of $`Y`$. Then $`P_0=\max(0,W-K-H)`$ is the highest net profit with perfect concealment. For every feasible floor strictly above $`P_0`$ a single reader can guarantee positive variance reduction against **all** eligible methods. Average the following costs over $`G`$.

**Fee discarded.** Use

```math
 q_t=\mathrm{clip}_{[0,1]}(p-tZ),\qquad E[Z q_t\mid G]=0,\qquad
 H_G=\tfrac12 E[(p-q_t)^2\mid G].
```

A root exists by continuity. This is projection onto a box with one linear equality, by completing the square. The equality is necessary and sufficient for a binary vote to conceal a binary fact. If unclipped, $`t=E[Zp\mid G]/v`$, and $`H_G=E[Zp\mid G]^2/(2v)`$. The latter expression is always a lower bound on the sacrifice. In particular two offsets can cancel exactly if their names are removed. At that mix even optimal performance permits zero recovery.

**Only a fee bin retained.** For each disjoint bin $`[l,h]`$ use the same projection clipped to $`[l,h]`$, enforcing the same zero covariance within that bin. Sum

```math
 \tfrac12 E\left[(p-q_t)^2-\mathrm{dist}(p,[l,h])^2\mid G\right]
```

over the recorded bins. This includes a single selected band with no restrictions outside it. For a check mass $`q-l`$ in a bin the cheapest choices check its bottom part. Integrating excess over the bin gives the displayed expression. The formula charges the original probability of arrival in the bin.

**Exact fee retained.** Let $`Q_y`$ be the quantile function of $`p`$ in class $`Y=y`$ within the public group. Then

```math
 H_G=\tfrac v2\int_0^1\big(Q_1(t)-Q_0(t)\big)^2\,dt .
```

At any fixed fee, a common check rate across the classes is required almost everywhere. At that rate choose to check the cases with highest error probabilities in each class, splitting ties as necessary. Rank cases in each class by their own error probabilities, randomizing uniformly within ties. The combined error rate at rank $`t`$ is the weighted mean of $`Q_0(t),Q_1(t)`$, nondecreasing in rank. Check when this mean exceeds the fee. This realizes the best common rate at every fee simultaneously. The excess is half the mean squared displacement to that mean, giving the formula. The same thresholds have identical distributions across classes. Thus with **one use** this solution even conceals the whole ready profile. Since reading that profile allows simulation of the transaction, the onset prices coincide. With several uses the observer of the whole profile may also exploit dependence across uses that no single visit shows. In [T260](two_checks.md) one visit to either job can be completely uninformative even at optimality.

**Why the guarantee is common.** Blank methods contribute zero covariance and no positive profit. Conditional on opening, the minimizing projection or fee-by-fee optimization gives the cost above. A lottery with blank methods cannot restore exact concealment at greater net profit. Conversely the displayed methods or the blank achieve the threshold. For a finite list of observations, all their covariances with $`Y`$ attainable above a floor form a compact convex set. Compactness follows directly by using check masses within each fee bin and replacing actions by the cheapest ones with those masses. For a positive gap the set misses the origin, so a fixed linear combination of the observation indicators has strictly positive covariance uniformly. Multiply by a sufficiently small positive constant and add the target mean for a useful reader. In the exact fee case use sufficiently fine finite bins. If a method hides on each bin, it could be made fee-independent within the bin while preserving each check mass and sacrificing at most the largest bin width in expected cost. It would then conceal at every fee. Thus the finite threshold converges to the exact one. ∎

The last formula is the familiar squared transport cost for fair regression with the extra factor from checking loss, compare [Chzhen et al., Theorem 2.3](https://arxiv.org/abs/2006.07286) and [the earlier comparison](lesson_scope.md). Here the equality of the onset for one price-tagged transaction and the full scalar policy comes from the common ranking working at every fee, even against policies allowed to behave differently at each price.

## T272 · How much does a reader calibrated elsewhere still guarantee?

Fix forecasts $`d_{gla}`$ of the target from public group, fee bin and vote. They may be estimated on a different population. Take baseline $`\bar y`$ (for example the new population mean) and define the per-observation gain $`g_a=(Y-\bar y)^2-(Y-d_{gla})^2`$. For observations in a selected band divide gains there by its probability and set them to zero elsewhere. Use any bounded numerical target for this calculation.

Let $`L_0`$ be the expected cost of best blank advice. For every multiplier $`\lambda\ge0`$ compute two numbers. For the opened case take

```math
 R_1=\lambda(K-L_0)+
 E_{j,W}\sum_{[l,h]}\int_l^h\min\{g_0+\lambda p_j,\ g_1+\lambda f\}\,df .
```

For the blank case $`R_0`$, set $`K=0`$ and take expectations over cases **inside** the minimum, conditional on the use. For profit at least $`a`$, the worst gain of this fixed forecast is

```math
 \sup_{\lambda\ge0}\{\lambda a+\min(R_0,R_1)\}.
```

Indeed the two integrals minimize gain minus the multiplier times net profit, pointwise in the available information. The cutoff for checking inside a bin is $`p_j+(g_0-g_1)/\lambda`$ clipped to that bin, with direct minimization at zero price on profit. Conversely lotteries give a convex set of profit and gain pairs with a supporting line at the optimum. For compactness one can parameterize each case, use and bin by its action mass, taking cheapest actions for that mass. At the highest feasible profit take the supporting-line limit. **Any one multiplier is already a lower certificate.** This tests the *actual fixed predictor*, including errors in its intercept and scale, without fitting it to the service being tested.

For a switch of plan instead of a check, substitute $`1-p_j`$ for $`f`$ and recompute the blank cost. For a direct comparison of two independent cases, cancel the intercept. Average squared improvement per case about the new mean then increases by $`(E[d]-E[Y])^2`$ for a fixed service. In particular, good performance on differences need not imply accurate levels.
