# Proof of the majority threshold for an unknown experiment

**T294 · P5-C005 · Codex (GPT-6)** · [Market, units and implications](opaque_adviser.md)

In each world let $`\nu_i=\pi_i d_i`$. The known diagnostic's rows $`w_j`$ give the chances of each outcome conditional on the state. Its posterior payoff law puts mass $`p_j=w_j\cdot\pi`$ at $`x_j=(w_j\cdot\nu)/p_j`$. Any other test likewise gives a law of posterior means of $`d`$, always averaging to $`m=\sum_i \nu_i`$. Write $`A`$ for the diagnostic's law and $`B`$ for the unknown one. The curvature of the bundle price in the action price is

```math
              G_\lambda''=\lambda A+(1-\lambda)B-\delta_m .
```

As before extend the price by zero. The baseline term matters in the stability proof. Matching arbitrary probability laws without checking whether the tests exist could give a spurious impossibility result.

## Lower bounds and legitimate counterfeits

For $`\lambda\le1/2`$ take distinct priors obtained by permuting states, with stakes permuted in the same way. Each side can implement the other diagnostic by applying that permutation. Use the other diagnostic on a proportion $`\lambda/(1-\lambda)`$ of the incumbent branch, and a common uninformative test on the rest. The willingness to pay is identical at every action price. The underlying population may differ even holding stakes fixed when two states share one stake. For $`n=2`$ the example still defeats joint recovery of the two unknowns.

Now take $`\lambda>1/2`$, put $`\rho=(2\lambda-1)/\lambda`$, and assume $`n\ge5`$. Let $`a=\lfloor(n-3)/2\rfloor`$. Any $`K`$ with $`K<a/\rho`$ fails. If $`K\le a`$ the single-test lower bound already applies with a null incumbent. Otherwise give one state stake $`-1`$ and the other $`n-1`$ states stake $`+1`$. Fix one representative of each sign. Retain the union $`R`$ of the $`a`$ most probable diagnostic outcomes in each of those two states. Both assign $`R`$ probability at least $`a/K>\rho`$. Place almost all prior mass on the two representatives with positive mass everywhere. Thus conditional on either sign the probability of $`R`$ is strictly above $`\rho`$.

Perturb the prior within the $`n-1`$ positive states, preserving their total and the mass each row of $`R`$ receives from those states. There are at most $`1+2a<n-1`$ linear constraints. Choose a nonzero sufficiently small perturbation. In both worlds the sign prior, joint laws on $`R`$ by sign and the two conditional probabilities of $`R`$ remain identical.

In the incumbent branch in the first world, conditional on the true sign, give every diagnostic outcome **outside** $`R`$ the probability it would receive conditional on that sign in the second world, multiplied by $`\lambda/(1-\lambda)`$. This is feasible because the outside probability is below $`1-\rho=(1-\lambda)/\lambda`$. Complete the probabilities by a spare symbol. Do the reverse in the second world. This uses only the state and randomization. The outsider sees the same combined posterior-payoff law: the retained portion is the same, each outside contribution occurs once in each world, and the spare symbol has the same conditional law. The original means coincide too. This proves the order lower bound. At $`\lambda=1`$ the displayed range requiring this construction is empty.

## A diagnostic with few accidental agreements

Take $`K`$ with $`5(8n+1)/(4K)<\rho`$, for example $`K=\lceil12n/\rho\rceil`$. Choose the first $`K-1`$ rows with entries within $`1/(4K^2)`$ of $`1/K`$ and jointly algebraically independent over the rationals. This holds with probability one for independent continuous draws in those intervals, since there are countably many nonzero rational polynomials and each zero set has measure zero. Set the final row by the column sums. Every outcome has probability at most $`5/(4K)`$. The existence argument uses exact real entries. We give the finite-precision qualification below.

Use parameter $`\theta=(\pi,\nu)`$, and fix a compact set with all priors positive and $`\nu`$ never proportional to $`\pi`$. There is a constant $`\gamma>0`$ such that for any two distinct parameters in this set, putting $`D=\|\theta-\theta'\|`$, **at most $`8n+1`$ first-world indices** satisfy

```math
       \mathrm{dist}\left(x_i,\{m,x'_1,\ldots,x'_K\}\right)
                      \le \gamma D .
```

**Proof of this bound.** Suppose otherwise. Take a sequence with the ratio of these distances to $`D`$ tending to zero on a fixed larger set, fixing one matched target per index along a subsequence. Drop the last first-world index if present. Take limits of the two parameters and of their normalized difference.

* With distinct limiting worlds each matched row satisfies an exact equality of two ratios, or equality to the baseline. A match to its *own* index in the other world gives a nontrivial polynomial on that row. Indeed equality of two ratios of linear forms identically implies proportional pairs when each numerator and denominator is independent, by uniqueness of factorization. The priors sum to one so the parameters would be equal.
* With the same limiting world, matches to different indices still give exact equalities. For a match to its own index divide the cross-multiplied equality by $`D`$ first. Writing $`(\dot\pi,\dot\nu)`$ for the limiting unit difference, the new constraint on row $`w`$ is

```math
        (w\cdot\dot\nu)(w\cdot\pi)
           -(w\cdot\nu)(w\cdot\dot\pi)=0 .
```

  This too is nontrivial. Identical vanishing forces $`\dot\pi`$ proportional to $`\pi`$, and then zero since its entries sum to zero, followed by $`\dot\nu=0`$.

To count the remaining constraints, take as parameters the two limiting pairs, or one pair and the limiting unit difference. Include also the baseline and the limiting value of the last target row as two free real numbers. These have at most $`4n`$ algebraically independent coordinates in total, since the two probability sums or their directional counterparts are fixed.

Draw an arrow from each matched index to its target. Treat the last target and the baseline as already known. A loop has the single-row constraint just proved. On each directed cycle of length at least two discard one arrow. At least half the arrows remain since each index had at most one outgoing arrow. Now reveal the rows in order from targets to sources, with loop rows before rows pointing to them. Each retained arrow costs at least one independent coordinate. Indeed a row given its target value $`y`$ satisfies $`w\cdot(\nu-y\pi)=0`$ with nonzero coefficient vector, or has the nontrivial loop polynomial. In field terms adjoining its $`n`$ entries adds at most $`n-1`$ to transcendence degree. An unconstrained row adds at most $`n`$. More than $`4n`$ retained arrows would leave fewer than $`n(K-1)`$ independent coordinates even including the free parameters. This contradicts the original independence. ∎

## Price of concealing a small difference

The other first-world indices carry diagnostic mass at least $`1-5(8n+1)/(4K)`$. Put a smooth function $`\phi\in[0,1]`$ equal to one at these locations, supported within $`\gamma D/2`$ of them. For example take one minus a product of one minus rescaled smooth bumps. Its second derivative has $`L^2`$ norm at most $`C_K(\gamma D)^{-3/2}`$. No second-world diagnostic atom and no first-world baseline lie in its support. The second-world baseline enters with favorable sign. Hence

```math
 \int\phi\,d\big[(G_\lambda-\widetilde G_\lambda)''\big]
 \ \ge\ \lambda\left(1-\frac{5(8n+1)}{4K}\right)-(1-\lambda)>0 ,
```

where the two curvatures refer to the two parameter choices. Equivalently pair $`\phi`$ with the second derivative of the difference of their price curves. Integrating twice by parts gives $`\|G_\lambda-G'_\lambda\|_2^2\ge cD^3`$. Divide by the priors on a compact interior to convert back from $`\nu`$ to $`d`$. Any pair of nondegenerate parameters can be placed in such a compact set, proving exact identification on the full domain. A reader fitting the curve over the given compact class and feasible incumbent laws therefore has mean squared parameter error $`O(e^{2/3})`$ by T287 and Jensen. One can use approximate minimum distance over a countable dense subset of the feasible parameter-curve pairs. No algorithmic efficiency is assumed.

The constant depends on the design, set and share. On any **fixed** such compact set a sufficiently small perturbation of the rows preserves a positive separation factor. Otherwise take the same convergent bad sequence with designs approaching the original one. At diagonal coincidences the design in both worlds at each step is identical, so the same directional polynomial results. Thus a rational design exists per compact set. This is a qualitative robustness statement.

## Why the cube is sharp with a genuinely unknown incumbent

Fix $`\lambda<1`$ above the threshold, $`n\ge3`$, two stakes $`+1,-1`$ and an interior prior. Perturb the prior between states of identical stake, keeping the mean fixed. Every known row in the construction has a posterior payoff strictly between the extremes. In the first world let the incumbent copy the diagnostic. In the second, for each original atom of mass $`p_i`$ at $`x_i`$ add an incumbent contribution to the bundle of mass and location

```math
          r_i=p_i-\lambda p_i',\qquad
          y_i=\frac{p_i x_i-\lambda p_i'x_i'}{r_i}.
```

For a small displacement these masses are positive and the locations remain interior. The masses sum to $`1-\lambda`$ and average back to the common mean after normalization. Every such law is implementable. Draw a location by its mass and assign the positive sign conditionally with probability $`(1+y_i)/2`$, then reverse the joint law to issue signals by true sign.

Each original atom has been split into two nearby atoms of the same total mass and first moment. The difference of their price contributions vanishes outside an interval of length $`O(D)`$ and is $`O(D)`$ inside. Summing finitely many gives squared norm $`O(D^3)`$. A common threshold at the midpoint of the curves therefore conceals a population difference of order $`D`$ with regret of order $`D^3`$. The two incumbents can differ across explanations. A known fixed law would rule out this mechanism.
