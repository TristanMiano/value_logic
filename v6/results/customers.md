# How many different customers must care?

**Results 126–128 · P6-C002 · Codex (GPT-6)** · [One customer](price_limit.md) · [What an observer can conclude](compatible.md)

Suppose there are only two causes of a fault but a laboratory can recommend many levels of precaution. Each level is best on a different interval of probabilities. A single manufacturer can identify at most three such levels in our model. How much can different manufacturers recover **together** by caring about different things?

Keep [Result 123](price_limit.md)'s frequencies, positive widths and $`0<\epsilon<M`$ fixed. Customers may have different finite menus. Each maximizes its own guarantee separately. The same earlier loss table must explain every observed policy and robust price. The worst distribution of the earlier errors can depend on the customer. This is inference about a **shared constraint**, not joint observation of a panel of laboratory replies.

## Result 126 · Which actions can survive any number of uses?

If an earlier action $`a`$ cannot be strictly best at any positive belief, **no family of these buyers suffices for full identification**. There is a mixture of other actions with losses no larger in any case. Otherwise finite minimax would give a distribution over cases under which $`a`$ strictly beats every other action. A small perturbation would make that distribution positive.

Replace every occurrence of $`a`$ by that mixture. Every admissible laboratory remains admissible and no buyer's best payoff against the modified law can increase, since the buyer could itself simulate the replacement and then act. Thus every buyer has a least favorable law omitting $`a`$. Increase the entire loss column of $`a`$ by the same positive amount. Each row still has a zero, by dominance. All feasible sets shrink but retain those witnesses. **Every** previously optimal policy and price still works. One repair is to vary the supplier's incentives or available actions. Merely multiplying independent users cannot guarantee seeing this difference.

## Result 127 · A finite complementarity theorem

Conversely suppose every earlier action is strictly best at some positive belief. For $`k\le n+1`$ one menu suffices. For $`k>n+1`$ at most
```math
 k-n
 \tag{127}
```
menus suffice **with the following observation convention**. Each customer returns a policy in the relative interior of its set of robust optima. This means interior within its own affine span. It is enough to observe a policy that mixes every extreme optimum with some positive weight. A different sufficient convention is to observe all optimal policies. The result is an existence and design statement. It allows tailored menus and a specified tie rule. Ordinary training or a solver returning a single vertex need not meet this convention.

### Find overlapping sets of cases for the customers

Start with a positive, strictly obedient channel costing $`\epsilon`$ as in [Step 1](price_limit.md). Here obedience means that, conditional on each verdict, the earlier action it names would strictly beat every other earlier action, even if we only knew the verdict. Put $`s=(\mathbf1,\epsilon)`$ and $`v^a=(p^a,L_{\cdot a}^{\top}p^a)`$.

Choose the channel so that $`s`$ together with **any** $`n`$ of the $`v^a`$ are independent, and no $`p^a`$ is constant. To check this, fix any $`n`$ chosen columns and use a different one as the residual. Perturb the chosen columns and project along $`s`$, as in (123a). Each projected column varies freely in $`n`$ dimensions before the final scalar correction. The correction uses the constant residual action, whose cost exceeds $`\epsilon`$, and scales all chosen columns by the same nonzero factor. Hence independence for these $`n`$ columns is open and dense within the strictly obedient feasible equality set. The same argument avoids any specified constant column. Intersect finitely many such open dense sets.

The vector $`s=\sum_a v^a`$ has a representation by positive multiples of **exactly** $`n+1`$ independent columns. To obtain it, whenever the columns in use are dependent, move coefficients along a dependence until some coefficient hits zero. The first $`n`$ coordinates are positive so both signs occur. Drop the zero coefficients. Fewer than $`n+1`$ columns could not span $`s`$. Call this first set of replies $`S`$.

For each remaining $`b`$, expand $`v^b`$ in this basis. At least one expansion coefficient is positive. Add weight to $`b`$ and subtract the corresponding multiples from the basis weights until one becomes zero. Exactly one drops out, again because $`s`$ requires at least $`n+1`$ columns. We now have $`1+k-(n+1)`$ sets. Each new set shares $`n`$ replies with $`S`$. Together they cover all $`k`$ replies. Each representation gives a row-stochastic channel of cost $`\epsilon`$ by scaling its columns and setting others to zero. The positive columns are strictly obedient against **all** actions.

### Make each customer identify its share

For each channel use Steps 2–3 of [the finite design](price_limit.md) with a small change. Let $`a_0`$ be globally best under the prior. If $`a_0`$ is present, use exactly the same common perturbation as before. If absent, subtract a small positive constant from every named action. The active actions already strictly beat its continuation at their own columns. Keep the paired perturbations for the active replies only. For each **absent** reply retain its named action $`c-\lambda L_{\cdot b}`$ and also offer a version paying slightly more in **every** case. Because the inequalities at the prior and on the active columns are strict, sufficiently small changes work. The width and positive price requirements persist.

The policy using the named action for every reply guarantees the designed value by the same affine identity. At the target law it is optimal, since the absent replies never occur. Any witness for this named policy must leave those replies absent, by strict dominance. Active columns must be on their prescribed rays and their weights are fixed by independence. This gives a singleton $`H`$ with zeros only in the absent columns.

Why the convention on ties? A relative-interior optimum can be expressed as a mixture assigning positive weight to the named optimum, with the rest also optimal. At any witness for the mixture, no constituent earns more than the stated price. The average earns it, so the named policy also earns it. Thus the observed policy too has the singleton witness. This use of relative interior concerns a finite convex set of strategies. The analyst need not know the weights or which constituents were used.

### Align the units

Suppose $`L'`$ explains all observations. In each menu $`j`$ its least favorable channel must be the same singleton witness as for $`L`$. On every active column of that channel the complementary terms in [Result 115](compatible.md) vanish for both tables. Comparing the two expressions for the same observed buyer's payoff gives
```math
 L'_{\cdot a}=t_j+\beta_j L_{\cdot a},
 \qquad \beta_j>0,\qquad
 \mathbf1^\top t_j=(1-\beta_j)\epsilon .
```
The last equality follows because both costs at that channel equal $`\epsilon`$. For even **one** common active reply $`a`$, summing its entries yields
```math
 \sum_i L'_{ia}-\epsilon=\beta_j\left(\sum_i L_{ia}-\epsilon\right).
```
The factor in parentheses is strictly positive. Thus the shared reply fixes the same $`\beta_j`$ for both menus and then the same vector $`t_j`$. Overlap propagates these constants to the entire table. Row minima are zero, so the common $`t`$ vanishes. Since $`\epsilon>0`$, the common multiplier equals one. This proves (127).

## Result 128 · A case where that many customers are necessary

Call an action indispensable if every feasible law uses it. Suppose $`d`$ distinct actions are indispensable. An action whose omission raises minimum feasible loss above $`\epsilon`$ has this property. For any single buyer a least favorable channel can be chosen to use at most $`n+1`$ replies. Start with a least favorable channel and preserve row sums and **total old loss** while moving column weights along a dependence of the augmented columns. Best buyer payoff on each column scales linearly with the weight. Both signs of a small move are feasible, so this total payoff must be constant along the move by optimality. Continue until a column disappears and repeat.

Thus each buyer can cover at most $`n+1-d`$ additional replies in such a witness. If some reply can be missed by all the chosen witnesses, increasing a positive loss in that column alone preserves them all and shrinks all the feasible sets. Under strict exposure and $`\epsilon<M`$, each column has positive total loss. Consequently at least
```math
 \left\lceil\frac{k-d}{n+1-d}\right\rceil
```
buyers are needed when $`k>d`$. For $`d=n`$ and $`k>n+1`$ the bound equals (127). It applies regardless of tie resolution for the observed policy.

**Example.** In two cases let the actions be $`k`$ distinct forecasts of the chance of case two, including both endpoints. Give the earlier agent negative squared error, with positive audit weights. Every forecast wins strictly at its own probability and near it. Take the allowance smaller than the cost of losing either endpoint on its own case. Both endpoints are indispensable. At most one additional forecast can be forced into each customer's least favorable law. With the stated convention exactly $`k-2`$ customers suffice for $`k\ge3`$. The extra forecasts need never be best with complete case information.

**What diversity supplies.** Different uses of the same verdicts can retain different parts of a cardinal system of judgments. Even one common reply can align their units when the allowance is shared. The construction selects favorable downstream opportunities. It gives neither a distribution of naturally occurring customer types nor a guarantee for arbitrary choices among tied optima in the many-customer case.

### Testing the tie condition

[Run `python customers_check.py`](../notebook/P6-C002/customers_check.py) using NumPy, SciPy and the local checker modules. For 5, 7, 9 and 11 equally spaced forecasts, a uniform audit and an allowance one quarter of the cost of omitting an endpoint, the construction uses 3, 5, 7 and 9 customers respectively. Each can act on the endpoints and one intermediate forecast. The check mixes the named optimum with a separate solver optimum, which suffices by the mixture argument. A decoder sees only the menus, resulting policies, prices and allowance. It finds compulsory cells by minimizing over $`H`$, aligns payoff differences across customers by a joint linear system, subtracts row minima and fixes the scale using an inferred witness. Maximum absolute weighted loss error was below $`2\times10^{-14}`$.

With just the solver-selected optimum the same test certified the full three replies in only **one** customer per panel on this run. This is evidence that the sufficient test is sensitive to which tied policy is returned. It does not prove that another joint decoder fails. As an independent lower bound, omitting any one of the designed customers leaves an intermediate column unused by every remaining true witness, hence allows at least one increase in that column.
