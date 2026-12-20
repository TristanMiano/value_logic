# Which interests does an arbitrary value function require?

P7-C008 · Codex (GPT-6) · [Why the outcome language matters](wire.md) · [Antecedents](antecedents.md)

A firm has to keep a particular judge in charge on one of two equally likely days. On the first day the judge can be replaced without affecting production. The same is true on the second. The firm pays to keep the judge on day one **instead of** day two. It cannot dismiss the judge altogether. Does it want to retain this judge?

The choice tells us that a description in terms of day and production alone misses something. Still, a firm that likes having the judge in charge on both days and one that would prefer replacement on **both** days can have exactly the same prices. Let the extra values of retention be $`(3,1)`$ or $`(-1,-3)`$. Both pay one for the change of day. Add two to the base assessment in the second account and their absolute scores also agree. The difference survives any mixture, fee or adaptive series of these questions. Letting the firm also choose replacement on both days separates them immediately.

This is a general distinction between **whether a feature has to enter the explanation, which way the interest points, and whether we can measure its price**. It is possible to settle each of these questions without ever offering two deterministic alternatives identical in their other effects.

## What the variables mean

Let $`v_a=V(a)`$ be the gross assessment a judge actually uses for alternative $`a`$ on a finite list. The network producing the numbers can be arbitrary. Treat an alternative as a complete plan from one decision point. If it is a state that carries later opportunities, specify how those are exercised. Allow external lotteries over plans, with known chances and no independent interest in the randomizer. Their prices are averages in a common additive unit. This last stipulation is testable. If it fails, the expected-score interpretation is at risk. The matrix arguments still test a numerical factorization. The lotteries cease to be guaranteed opportunities.

- Name the bundle $`S`$ of other consequences the firm might care about. Include information, risk, who receives each service, later exercise of options and any consequential changes in other judgments if relevant. Use the **joint distribution** whenever tastes may include interactions. Call them services for short.
- Name the target $`X\in\{0,1\}`$ such as retaining a particular judge. Let $`K_{as}=P(S=s\mid a)`$ and $`D_{as}=P(S=s,X=1\mid a)`$. These are predictions of the consequences of *implementing* each plan, from the relevant judge's perspective. We begin by treating them as known. A test using external predictions instead can reject an accurate account of a mistaken judge.
- A service explanation has $`v=Ku`$. An explanation adding the target has $`v=Ku+Dd`$ where $`d_s`$ is the change in outcome value at $`s`$ for getting $`X`$. This permits any interaction. Every evaluation of complete $`(S,X)`$ results averaged under those beliefs has this form, by taking the two rows of the outcome table to be $`u,u+d`$. A common constant is absorbed by $`K\mathbf1=\mathbf1`$.

Thus an exact service explanation exists precisely when $`v`$ is in the column space of $`K`$. Analogously test $`[K\ D]`$. If the second test fails too, the first failure cannot be credited to $`X`$ alone. Investigate missing consequences, mistaken beliefs, choice of decision rule or a process preference. When the larger test passes, some stake in $`X`$ is **necessary in this language** exactly when the smaller test fails. There can also be a real stake in a particular implementation when the smaller test passes. The evidence just doesn't require it.

If every complete outcome is independently obtainable and scored, fixing $`s`$ and toggling $`X`$ reads out $`d_s`$. This familiar procedure is the easy extreme. We want the case where the judge always has some unavoidable use for the target.

## Proposition 102 · The price of an omitted distinction

Write $`p,q`$ for probability rows over plans and $`\delta=p-q`$. The largest price difference between two service-matched lotteries equals twice the best uniform error of a service explanation,

$$
\max_{\delta K=0}\delta v
=2\min_u\|v-Ku\|_\infty .
$$

If the possible service values have range at most $`2B`$, up to a common origin, the corresponding formula is

```math
\max_{p,q}\bigl(\delta v-B\|\delta K\|_1\bigr)
=
\min_{|u_s|\le B}\bigl(\max_a (v-Ku)_a-\min_a (v-Ku)_a\bigr).
```

In this case even a near match can be diagnostic. If the left side exceeds $`2\epsilon`$, no allowed explanation accounts for every observation within $`\epsilon`$ per score. A nonpositive excess means one does.

**Proof.** Differences $`\delta`$ are exactly the signed rows of sum zero and 1-norm at most two. For the reverse construction, add the same missing probability mass to the positive and negative parts. Duality for the finite linear program minimizing $`t`$ subject to $`-t\mathbf1\le v-Ku\le t\mathbf1`$ gives the maximum of $`zv`$ subject to $`zK=0,\|z\|_1\le1`$. The zero sum follows from the stochastic rows. Double. For bounded service values apply finite-dimensional minimax to $`\delta(v-Ku)`$ on the two compact convex sets. Maximizing first gives the range. Minimizing first subtracts the maximum possible contribution of unequal service. A free common offset halves the optimal range when measuring uniform error. $`\square`$

**Extension.** For any set of network inputs, even infinite, with countably many service outcomes and uniformly bounded service scores up to a common offset, the second formula holds with suprema over finitely supported lotteries and ranges computed as supremum minus infimum. Fix a bound on the residual range, which is a family of inequalities, one for each pair of inputs. Every finite subsystem is feasible at the supremum of the finite optima. Each evaluation $`(Ku)_a`$ is continuous on the compact product $`[-B,B]^S`$ by uniformly bounding the tail with that row's probabilities. Compactness gives a common solution when that supremum is finite. The reverse bound follows by restriction. No sample from a continuous network by itself establishes a claim on the entire domain.

**Example.** A firm can choose success probabilities 0, .4 or 1, but no two plans give identical service. Its values are 0, .7 and 1. Compare the middle plan to a .4 lottery on the best with .6 on the worst. Its premium is .3 at exactly matched service. No service-only rule fits all three within less than .15, and $`u=(.15,1.15)`$ attains this error. If the middle plan alone also retains a founder, a .3 retention premium suffices. So might caring about a different feature exclusive to that plan. This reasoning relies on averages over lotteries. The ranking of the three plans alone is entirely consistent with simply preferring success.

## Proposition 103 · Can we even tell liking from disliking?

Let $`e=\delta D`$ for service-matched lotteries. Each entry is the change in how often the firm retains the judge in that particular service condition, measured as a **joint** probability. Define the best controlled increase

$$
\rho=\max_{\delta K=0,\ e\ge0} e\mathbf1.
$$

Exactly one of the following is possible.

1. $`\rho>0`$. There is a single experiment increasing retention in some service conditions, decreasing it in none and leaving all service frequencies fixed. It separates every strictly positive premium vector from every strictly negative one. If each premium has magnitude at least $`b`$ and a common sign, the absolute price is at least $`b\rho`$ at the maximum.
2. $`\rho=0`$. There is a vector $`h>0`$ with $`Dh\in\mathrm{col}(K)`$. **For every score table explained by services and retention**, some uniformly positive and some uniformly negative premium explain that entire table. The result allows arbitrary magnitudes. It can hold when the price of an omitted distinction in Proposition 102 is substantial.

**Proof.** Consider the linear space of all $`zD`$ with $`zK=0`$. Every such $`z`$ has sum zero and can be scaled down to a difference of lotteries. A nonzero nonnegative element gives case 1. Otherwise the space misses the probability simplex. Strictly separate the compact simplex from the closed subspace. The separating normal $`h`$ is positive on each vertex and zero on the space. Thus $`Dh=Kc`$ for some $`c`$. Replace $`(u,d)`$ by $`(u-tc,d+th)`$ for either sign of large $`t`$. The two cases are incompatible by taking the inner product of $`e`$ with $`h`$. $`\square`$

The result compares **uniformly signed** accounts. A positive answer to one test may be due to a positive price only on Monday and a negative one on Tuesday. For a bounded version let $`0<b\le d_s\le H`$ in the positive family and reverse the signs in the negative one. The largest guaranteed signed price on a service match is now

$$
\max_{\delta K=0}\biggl(b\sum_s \max\{e_s,0\}-H\sum_s \max\{-e_s,0\}\biggr).
$$

This follows by choosing each price at its adverse endpoint. A zero optimum again means there is a uniformly positive $`h`$ in the allowed box with $`Dh`$ payable entirely in service values. To see this, interchange max and min by compact convex minimax and use Proposition 102 with $`v=Dh`$. This gives *some* observationally indistinguishable pair, no longer necessarily an opposite-sign interpretation for every table.

## Proposition 104 · A cost of identifying a particular price

For a nonzero reference column $`c`$ the target $`c^\top d`$ could be the premium in a specified condition or its mean over a future population. Find

$$
\eta_c=\max\{\eta\ge0:\delta K=0,\ \delta D=\eta c^\top\}.
$$

Assume the larger explanation fits and do not bound its components. This target is uniquely determined for every compatible table **if and only if** $`\eta_c>0`$. In that case a maximizing pair gives it as $`\delta v/\eta_c`$. With every score observed within absolute tolerance $`\epsilon`$, the smallest possible worst-case error, even using the whole table, is exactly $`2\epsilon/\eta_c`$.

**Proof.** Put $`A=[K\ D]`$ and $`t=(0,c)`$ as a stacked column. The target is determined precisely when $`t`$ annihilates the kernel of $`A`$. Otherwise moving along that kernel changes the target arbitrarily while preserving the scores. Equivalently $`zA=t^\top`$ is solvable. Such rows sum to zero and the minimum 1-norm is exactly $`2/\eta_c`$ by the lottery construction. Applying this row to the observations achieves the error bound. By linear programming duality its worst-case error equals the maximum of $`t^\top\theta`$ subject to $`\|A\theta\|_\infty\le\epsilon`$. The two opposite parameters at this maximum and its negative both admit the all-zero observation, so no estimator can guarantee a smaller error. $`\square`$

A zero value of $`\eta_c`$ is a property of the interface and the proposed question. It can change with the question even at the same interface. In the opening example only differences between the two premiums are identified. To force **all** prices to be positive in every explanation without magnitude limits requires identification of every coordinate, and then checking its sign. Otherwise some kernel direction changes one of them without limit.

## Limits that matter in practice

- **Unknown implementation.** We have characterized operationally necessary distinctions, conditional on the alternatives and the beliefs used to evaluate them. A list of prices can meet these tests via a planning calculation or a memorized rule. Changing or replacing an internal assessment under new opportunities can test that difference. If the same role always operates in either description, calling one a prediction and the other an end may have no further behavioral implication.
- **Unknown facts.** Requiring the same comparison to match services for *each* of several proposed laws gives simultaneous linear constraints $`\delta K_j=0`$. Require the desired changes in $`\delta D_j`$ for each too. Failure of a single robust comparison does not rule out first learning which law the agent uses and then choosing a comparison. This motivates the [conditional assignments](dispatch.md).
- **Unknown ontology.** If concern for both the judge and the outcome together is allowed, retain the interaction. If a promise can only be kept by doing the promised thing, no test can hold both the promise and its fulfillment fixed while freely varying that act. If one service records the target itself, the target may be perfectly priced under that service name. If $`S`$ includes the entire history including who made each choice, every interest may be made service-like. If $`S`$ is empty, every distinction may look direct. Prespecify which other benefits the proposed explanation cites and challenge that list by looking for genuine replacements.
- **Question of scale.** A deterministic choice network with any increasing transformation produces the same ranking. Probabilities 0, .5 and 1 valued at those numbers or their squares have identical deterministic order. Only the first fits expected service alone. Pricing a lottery or observing a compensating fee supplies additional information. Positive affine changes, with the payment scale adjusted, preserve the qualitative conclusions.

The equal-marginal idea is closely related to generalized additive independence. See [Bacchus and Grove, Proposition 3.8 and Fishburn's theorem](https://www.cs.toronto.edu/~fbacchus/Papers/BGUAI95.pdf#page=7) and [Braziunas and Boutilier](https://www.cs.toronto.edu/kr/publications/BraziunasBoutilier-AAAI06.pdf). Matching only the marginals of several services tests an additive restriction, which misses a preference for their correlation. The bounded calculation is also related to [duality for balancing weights](https://arxiv.org/abs/2203.09557). These arguments use standard linear algebra, convex separation and approximation duality. The application here is to distinguish necessity, sign and the precision of a particular test of an end.

**Interpretive review.** The tests are strongest as answers to “does this interest contribute to present assessment beyond the listed benefits?” An agent may have a further reason for the whole assessment. This account gives content to asking which reasons can be dispensed with over a family of decisions. It does not turn every omitted distinction into a final end.


**Numerical checks.** [Independent primal and dual linear programs](substitute.py) on the [examples](tables/substitute_plans.csv) and 144 additional small kernels, including cases with more service states than plans, agreed at the specified tolerances. `day` has an unmistakable price 1 yet neither a determined direction nor a determined mean premium. The difference of the premiums is recoverable with $`\eta=1/2`$. In `tiny` there is an increase in retention of only .05 in one service state, and $`\eta=.05`$ for its price. Maximum amplification of score error is 40. The examples illustrate the effect of the intervention itself on precision.
