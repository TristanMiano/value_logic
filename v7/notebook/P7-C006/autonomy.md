# When no proper part of judgment can update by itself

P7-C006 · Codex (GPT-6) · [Question and scope](autonomy_prior.md) · [Production model and growth proof](circular.md)

A workshop appraises a machine by what its products would be worth at the other workshops, which are doing the same thing. In this model every shop receives information from every other. It could still be possible that some combination of prices, perhaps invisible in the stated units, represents the actual end. Even when this quantity changes with the external situation, could it be independent of the other internal judgments?

## Exact autonomy under supplied changes

Use $`n\ge 2`$ types and the strictly positive finite recipe menus of [Proposition 6](circular.md). Let $`F_r(v)=\max_a M_{ra}v`$ with positive price vector $`v`$. Quotient out common currency by using $`H=\{x:\sum x_i=0\}`$ and let $`\pi`$ subtract the mean. The live state is $`x=\pi\log v`$. Operations on individual entries are componentwise. With frozen technology estimates, an appraisal round updates

```math
G(x)=\pi\log F(\exp x),\qquad x^+=G(x)+h .
```

Here $`h\in H`$ is an externally specified log productivity change by shop. It multiplies all that shop's outputs by the same positive number and so does not change the ranking of recipes at the old prices. Permit arbitrary such changes at each round. This is a **rich intervention** assumption. It is much stronger than convergence at one set of fixed prices.

An autonomous judgment $`T(x)`$ is one for which $`T(G(x)+h)=g_h(T(x))`$ for some family of functions. A **proper** one is nonconstant and identifies at least two distinct states. Nothing is assumed about its form, dimension, measurability or even its target set. A single number encoding the entire state injectively would not count as a separate part. A protected end deciding how to revise itself from that end and outside inputs alone must have this property if carried in the live state. A governing end defined only over whole trajectories need not.

## Proposition 41 · A test even against nonlinear recoding

Assume there is a column $`i`$ with a unique recipe attaining the largest entry in that column at each shop. Form $`A`$ from these winning rows. For each $`j\ne i`$ require the $`n`$ ratios $`A_{rj}/A_{ri}`$ across shops $`r`$ to be pairwise distinct.

**Every nonconstant autonomous statistic must distinguish every pair distinguished by $`G`$.** Conversely any statistic whose equalities imply equality of $`G`$ is autonomous. Thus if $`G`$ is injective, no proper autonomous part exists. This is nonexistence under a precise definition, even for an observer who knows the complete controller.

**Proof.** Suppose $`T(x)=T(y)`$ but $`d=G(x)-G(y)\ne 0`$. Vary $`h`$ arbitrarily. It follows that $`T(w+d)=T(w)`$ for every $`w\in H`$. Call any such $`d`$ a period. Periods form an additive subgroup. Repeating the argument at $`w+d,w`$ shows that

```math
G(w+d)-G(w)
```

is a period for every $`w`$.

Choose $`j`$ with $`d_j\ne d_i`$. Give column $`i`$ unit price, column $`j`$ price $`t`$ and the other columns a common positive price $`\epsilon`$. Use the centered log of these prices for $`w`$. For sufficiently small positive $`t,\epsilon`$, the same rows $`A`$ win at both states, by strictness. Common normalization has no effect on the difference in $`H`$. As $`\epsilon`$ tends to zero the curve of periods, and its derivative in $`t`$, converge locally to the centered versions of

```math
f_r(t)=\log(1+\gamma a_rt)-\log(1+a_rt),
\quad a_r=A_{rj}/A_{ri},\quad \gamma=\exp(d_j-d_i)\ne 1.
```

The projected derivatives span $`H`$ over every sufficiently small positive interval. Indeed a vector in $`H`$ orthogonal to them makes the unprojected weighted sum constant, hence zero at the analytic extension to zero. The first $`n`$ coefficients there are nonzero multiples of the powers $`(a_r^k)_r`$, $`1\le k\le n`$, since $`\gamma^k-1\ne0`$. These span by the Vandermonde determinant and positivity. Thus the vector must be zero.

Choose $`n-1`$ parameter values with independent projected derivatives. These stay independent for some **positive** $`\epsilon`$. Sum the actual period curves, varying these parameters independently. The inverse function theorem gives an open set of periods. Subtraction and addition give all of $`H`$. This forces a constant statistic. The argument did not require the period group to be closed. For the converse, equal statistics give identical next states and hence identical next statistics for each fixed change.

**Checking injectivity.** It suffices for every recipe to have its own coefficient strictly larger than the sum of the others. If $`G(x)=G(y)`$, there is $`c>0`$ with $`F(\exp x)=F(c\exp y)`$. Along the line segment between the two positive price vectors, each coordinate of the maximum is piecewise linear. Hence the difference equals a matrix times the price difference, with each row a convex combination of that shop's rows. This matrix is strictly row diagonally dominant and invertible (apply it to a vector at the coordinate of largest absolute magnitude). Prices agree up to scale. Centering log prices gives equality.

## Controls and limits

A constant price discipline can be put into the controller. For example, preserve a designated price ratio from one round to the next while calculating all remaining relative log prices by the usual rule. That ratio is autonomous. Below we also allow an explicit outside target with a known partial reversion rate. Fixed external information alone cannot count as a changing internal factor. Removing the supply changes or restricting their range is a substantive alteration. In the absence of mixing, for instance a diagonal single-recipe technology, each log price difference evolves autonomously under arbitrary external multipliers.

A rank-deficient technology could have immediate loss of information. If $`G`$ itself is nonconstant and noninjective, $`T=G`$ is a proper factor. It need only remember the value of the *next* appraisal. This is not sufficient to make it an end.

For strictly positive, diagonally dominant recipes the exclusion is compatible with a globally meaningful **growth objective** in the stationary setting and with an identifiable whole-system value function. It does not bear on a designer's fixed choices, an internal assessor stored outside this valuation, a changing abstraction that has access to separate history or a norm that revises in response to the means. No general absence of ultimate ends follows. A useful approximation might survive most pressures, which calls for a separate test.


## Proposition 42 · Protection with an immediate internal memory

For three shops, let $`e`$ be a normalized price difference $`(1,-1,0)/\sqrt2`$ or a permutation. Protect it with weight $`0\le\alpha\le1`$, carrying forward the present ratio in place of some of its revision. External shocks are added afterwards. Write

```math
W(x)=(I-\alpha ee^\top)G(x)+\alpha ee^\top x .
```

At one, $`e^\top x`$ is autonomous. Suppose in addition to Proposition 41's ratio test and strict row diagonal dominance that the maximum off-diagonal coefficient squared is smaller than the minimum off-diagonal times the minimum diagonal. Then for **every** smaller weight there is no proper autonomous statistic of the full system under all the stated external changes.

**Proof.** The period argument still applies. The extra linear term contributes a constant along any curve $`W(w+d)-W(w)`$ with $`d`$ fixed. The other term multiplies the previous spanning derivatives by an invertible map. It remains to check injectivity. If $`W(x)=W(y)`$, then $`G(x)-G(y)=k e`$. Take $`k>0`$ by ordering the states unless the first injectivity argument already applies. Rescale the second price vector to equate its third output to the first's (number the two relevant shops 1 and 2). Output differences now have signs $`+,-,0`$. The intervening row-convex matrix in the proof of Proposition 41 has inverse with positive diagonal and negative off-diagonal entries. Its determinant is positive by continuous reduction of off-diagonal entries to zero preserving strict dominance. Its cofactors give the claimed signs by the extra inequality. Thus input differences at 1 and 2 have signs $`+,-`$ too. Their log ratio strictly increases, contradicting equality of the protected update. At any weight arbitrarily close to one the dependence of the protected ratio on other judgments is correspondingly small on bounded probes.
