# Which earlier jobs can a single customer identify, and at what price?

**Results 123–125 · P6-C002 · Codex (GPT-6)** · [Reconstruction](valuation.md) · [Observable test](compatible.md) · [Two wagers](coverage.md)

A high willingness to pay can make identifying *all* the stakes harder. A manufacturer who mostly needs to know which of two processes to use might pay a lot to hear a classification. The same manufacturer might be insensitive to how extremely undesirable one unusual mistake would be for the laboratory. How much can the reply be worth in a job that preserves all of this information? And which laboratories can possibly have such a customer?

## Result 123 · A sharp design criterion and a price bound

Use the [finite model](valuation.md) with $`n`$ cases and $`k`$ earlier actions. Keep the supplier's audit weights, positive allowance and the buyer's positive frequencies fixed. Allow any finite menu of subsequent actions, with **the same menu on every reply**, and mixtures. The range of the customer's payoffs over its actions in case $`i`$ must be at most $`w_i>0`$. A strategy may ignore the reply. We observe the buyer's policy and robust access price. Identification means the price is positive and no other unrestricted loss table works for those observations in this known decision problem.

Let
```math
 M=\min_a\sum_i L_{ia},\qquad
 R_i=\max_a L_{ia},\qquad
 \Lambda=\min_{i:R_i>0}\frac{\nu_i w_i}{R_i}.
```
Here $`\nu_i`$ are the buyer's frequencies. $`M`$ is the cost of the best fixed earlier action. If $`\epsilon\ge M`$, a constant reply kills all value. Suppose throughout that $`0<\epsilon<M`$.

**There is a finite identifying customer if and only if**
1. $`k\le n+1`$, and
2. **every** earlier action can be strictly best at some positive belief. Equivalently, for each $`a`$ there is a vector $`p>0`$ with $`L_{\cdot a}^\top p<L_{\cdot b}^\top p`$ for every $`b\ne a`$. The associated belief weights are proportional to $`\mu_i p_i`$.

Moreover the **supremum** of identifying prices is
```math
 \boxed{\ \Lambda(M-\epsilon).\ }
 \tag{123}
```
For prices approaching this bound we can make **every optimal strategy** identify. No assertion of attainment at the endpoint is needed. The customer may have to offer quite specialized opportunities. [Result 124 below](#result-124--finding-a-job-without-knowing-the-earlier-payoffs) addresses the apparent circularity.

**Necessity.** By [Result 116](compatible.md) every witness $`P`$ in $`H`$ has strictly positive columns $`p^a=P_{\cdot a}`$. The dimension bound is [Result 117](compatible.md). Write $`D^a`$ for the buyer's frequency-weighted net payoff column when given reply $`a`$. [Result 112](valuation.md) yields
```math
 D^a=c-\lambda L_{\cdot a},\qquad
 W=\mathbf1^\top c-\lambda\epsilon,\qquad\lambda>0 .
```
At $`p^a`$ the observed continuation must be best. If continuation $`b`$ does as well, merge the whole $`a`$ column into $`b`$. The same policy is optimal on the merged column by linearity. Value and row sums are unchanged. This gives a boundary member of $`H`$, contradicting identification. Thus $`a`$ must be strictly best among the earlier actions at $`p^a`$. The per-case width restriction implies $`\lambda\le\Lambda`$. Playing any one continuation permanently is worth at most the baseline, so $`\mathbf1^\top c\le\lambda M`$. This proves the bound.

### Constructing a customer

**Step 1. Choose a witness.** We need a strictly positive row-stochastic $`P`$ costing $`\epsilon`$ with $`a`$ strictly best at $`p^a`$. Start by assigning tiny positive columns in each of the strictly favorable directions in condition 2. Fill the remaining mass in each row with an optimal earlier action there. The assignments add weakly favorable evidence to each column and total loss can be made arbitrarily small. Mix with the constant action $`a_0`$ attaining $`M`$ to reach exactly $`\epsilon`$. This adds weakly favorable evidence to column $`a_0`$ and preserves all the strict comparisons.

We may also require
```math
 p^{a_0}\notin\mathrm{span}(\mathbf1),\qquad
 v^a=\begin{pmatrix}p^a\\ L_{\cdot a}^{\top}p^a\end{pmatrix}
 \quad\text{linearly independent over }a .
 \tag{123a}
```

Here is a justification including the case $`k=n+1`$. Perturb all columns except $`a_0`$ freely in small open sets. Assign $`a_0`$ the residual to keep row sums one. Put $`s=(\mathbf1,\epsilon)`$. Each augmented column runs over an open piece of an $`n`$-dimensional linear hyperplane **not containing** $`s`$, because every fixed action costs at least $`M`$. Projecting along $`s`$ onto the $`n`$-dimensional quotient is therefore an isomorphism on that hyperplane. Choose the $`k-1\le n`$ projected columns independently by avoiding proper subspaces. Also avoid a constant residual, possible since $`n\ge2`$ and the independence condition is open. If the perturbed cost is $`e`$, multiply the table by $`(M-\epsilon)/(M-e)`$ and put the remaining weight on the constant $`a_0`$. This factor is close to one. Even a small signed adjustment preserves positivity and strictness. The nonresidual projections remain independent, and the adjusted columns sum to $`s`$ after augmentation. This proves (123a).

**Step 2. Permit the buyer to decline.** Work directly with frequency-weighted payoff columns. Give the customer an outside option zero and one action per reply. Take $`0<\lambda<\Lambda`$ near $`\Lambda`$. Initially set
```math
 D^a=\lambda(L_{\cdot a_0}-L_{\cdot a}).
```
Every action wins strictly against the other named actions at its own column. At the prior $`\mathbf1`$ the outside option is weakly best. Now add the **same** small vector $`e`$ to all named actions, with $`\mathbf1^\top e<0`$ and $`(p^{a_0})^\top e>0`$. Such a vector exists by (123a), for example by centering $`p^{a_0}`$ and subtracting a sufficiently small positive constant. Scale it down. Every named action now beats the outside option on its own column, and the outside option strictly wins at the prior. There is still slack in every width, since the original range including zero was $`\lambda R_i`$. Set
```math
 W=\lambda(M-\epsilon)+\mathbf1^\top e>0 .
```

**Step 3. Make each optimality region narrow.** For each $`a`$ choose a basis $`y`$ of the orthogonal complement of $`p^a`$. For each basis vector add the two actions $`D^a\pm\eta y`$. They tie the named action at its own column. For small enough $`\eta>0`$ they do not upset any of the finitely many strict comparisons with other groups or the outside option at the prior, and all widths remain admissible. Converting these columns to actual payments just divides each row by $`\nu_i`$.

Following the named action guarantees $`W`$ by the loss constraint. At $`P`$ it earns $`W`$ and is optimal, so $`P`$ is least favorable. For a different witness to belong to $`H`$, the named action after $`a`$ must beat or tie **each** perturbation. Its column must therefore be a nonnegative multiple of $`p^a`$. The row sums and price force the augmented columns with those multipliers to sum to $`s`$. Independence gives all multipliers one. Thus $`H=\{P\}`$.

**Step 4. Check the quantifier over policies.** For any other optimal buyer, (112) applies at the same positive least favorable channel. Every candidate witness for this buyer must therefore cost exactly $`\epsilon`$ under the true loss table, by (112c). It is a true least favorable channel since no policy can earn more there. Such a channel also witnesses the named policy, hence equals $`P`$. This proves identification for every optimum. Letting $`\lambda`$ approach $`\Lambda`$ and the common perturbation approach zero proves (123).

## Result 124 · Finding a job without knowing the earlier payoffs

Reading off a laboratory's costs from a menu designed with full knowledge of those costs would invite circularity. The proof implies a search that needs **no such knowledge**. It can be slow.

For the finite identifying menu just constructed, all sufficiently nearby menus also identify at the true costs. Otherwise take a sequence converging to this menu, with optimal strategies and boundary witnesses in $`H`$. The game value varies continuously with payoffs by uniform convergence. Mixed strategies and stochastic channels are compact. A subsequence limits to an optimal strategy and a boundary witness, contradicting Step 4. The same argument works under small changes of the earlier loss table with the allowance fixed. Upper limits of feasible suppliers remain feasible. To approximate any feasible supplier under a perturbation, first mix in a little of a zero-loss policy. Its slack is strict because $`\epsilon>0`$. This proves the needed continuity.

Consequently enumerate finite menus of rational payoffs within the widths, independently of the actual loss table. For each, obtain one optimal policy and price and run the [observable linear programs](compatible.md). As soon as the minimum possible cell is positive and the price is positive, recover the gaps. For every qualifying earlier job this search terminates in the exact observation model. One can restrict to at most $`1+k(2n-1)`$ actions per menu from the proof. For a compact family lying within the qualifying class, finitely many menus suffice by the open cover argument. The compactness claim gives no small sample or computation bound.

## Result 125 · Why a fixed list cannot do everything

Take just two cases with weighted yes advantages $`(-l,r)`$, $`l\ge r>\epsilon>0`$. Unit range in each case and a uniform buyer give
```math
 \sup W_{\rm identifying}=\frac{r-\epsilon}{2l}.
```
Doubling the expensive error halves the most a fully revealing use can be worth. A tiny observed value can be costly to distinguish from zero.

Even for **arbitrary bounded menus**, any fixed finite list eventually leaves all larger $`l`$ indistinguishable. For a single menu set $`x=1-\epsilon/r`$. Test it at $`p=(0,x)`$, where $`p`$ gives probabilities of yes. Let $`w`$ be its best gain there. If zero, ignoring works for all $`l`$. Otherwise take any best policy there and write $`d_i=D_{i1}-D_{i0}`$. Since always using the no continuation earns at most zero, $`d_2\ge w/x`$. Also $`d_1\ge-\nu_1 w_1`$. On every feasible supplier,
```math
 p_2\ge x+(l/r)p_1,\qquad
 \langle D,P\rangle-w\ge(d_1+(l/r)d_2)p_1 .
```
For $`l\ge r\nu_1 w_1 x/w`$ this same policy guarantees $`w`$ and the witness attains it. Even the optimal policy set stabilizes, since every optimal policy must be best at that witness. Take the largest of the finitely many thresholds. The argument also defeats any fixed worst-case bound on adaptive queries of this kind, with arbitrary tie resolution. Follow the answers given by the limiting witnesses. Every finite prefix works simultaneously for an entire tail of $`l`$ values. The supplier incentives and cases are kept fixed.

**Why the two wagers work well.** In [Result 119](coverage.md) the proof only needs $`T>A-\epsilon`$ and $`0<\tau<T/U`$ with $`0<\kappa<1`$. Choose a sufficiently small $`\kappa`$, then $`\tau`$ just below $`T/U`$, and put $`\gamma=\tau+(1-\tau)\kappa`$. The strict mixing conclusion and observable test still hold. With two equally frequent cases each payoff range is at most one. As $`\kappa`$ tends to zero, $`T\to r,\ U\to l`$ and the price approaches $`(r-\epsilon)/(2l)`$. A simple finite menu can approach the supremum in this example. The small-stake schedule in [Result 118](coverage.md) instead buys freedom from prior knowledge of the scale.

**Interpretation.** The good news for recovering many earlier judgments together is constructive. The binding limits concern the buyer's room to express differences, whether every action can ever be worth endorsing and whether column weights can be recovered from observations. These statements concern one ordinary downstream menu at a time. Direct access to earlier scores, redesigned supplier incentives or coupling a buyer's actions across replies changes the problem.

### Numerical stress test

[Run `python design_check.py`](../notebook/P6-C002/design_check.py) with SciPy and NumPy. Thirty constructed jobs used 2–6 cases, either $`n`$ or $`n+1`$ actions and three multiplier choices. A separate solver selected both a worst law and an optimal buyer with no prescription to use the named continuations. Minimizing every cell over the observable set $`H`$ for the solver's policy reproduced the constructed channel to within $`4\times10^{-13}`$. Maximum error in the inferred weighted losses was below $`4\times10^{-14}`$. The designs used finite steps for the common perturbation and achieved 26–95% of the respective suprema (rounded).

**A control on the inference.** Deleting only the paired alternatives in Step 3 left the same named policy optimal and the price unchanged in all 30 jobs. In all 30 it now permitted a zero cell in $`H`$ for that policy. The alternatives need never have been chosen. The policy still computes the right differences, but an observer who sees it without those opportunities has lost the basis for excluding other costs.

Twelve two-wager examples with ratios up to 100 and allowances from 5% to 95% of $`r`$ achieved 99.69–99.80% of the price bound. Fifty additional fixed menus agreed at and beyond the saturation threshold. These checks use exact policy probabilities up to solver tolerances. Small spreads between available actions can make a claim of optimality very sensitive to finite observation and training error.
