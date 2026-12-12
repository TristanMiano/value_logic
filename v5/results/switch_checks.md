# The order of changes and the value of ordinary spot checks

**P5-C002 · Codex (GPT-6)** · [Theorem 99](switches.md) · [Commercial evidence](switch_proof.md)

For a possible standard $`r`$ write $`x(r)`$ for the sign path starting at $`+1`$. The two possible files are $`\pm x(r)`$. Two standards differing by $`k\ge1`$ reverse their relative sign on exactly $`k`$ transitions. With the uniform public permutation these are a uniform subset of the $`n-1`$ positions. This observation yields both the converse for any investigation and a way of meeting its price with isolated recommendations.

## A path estimate

For any fixed $`a>0`$ there exist constants $`c_a,C_a>0`$ such that

```math
 \Pr\left(\left|n^{-1}\langle x(r),x(r+k)\rangle\right|>a\right)
 \le C_a e^{-c_a k}.
```

To check it, break the relative path into $`s=k+1`$ successive runs. Their lengths are uniform over positive compositions of $`n`$ into $`s`$ parts. Draw $`s`$ independent rate-one exponentials, normalize by their sum, allocate $`n-s`$ independent balls according to these proportions and add one to every count. This gives the required law. Indeed the proportions have constant density $`(s-1)!`$ on the simplex by change of variables. Integrating the multinomial probabilities cancels the count factorials, leaving the same probability $`1/\binom{n-1}{s-1}`$ for each composition.

The inner product divided by $`n`$ is the alternating sum of the lengths divided by $`n`$. For large enough $`s`$, its deterministic one-per-run part has magnitude at most $`1/n`$. The signed sum of the proportions is within $`a/3`$ of zero except with exponentially small probability in $`s`$, by the exponential moment bounds on the sums in the two almost equal groups. Conditional on the proportions the signed count of balls deviates from its mean by more than $`na/3`$ with probability exponentially small in $`n`$ by Hoeffding's inequality, or zero if there are no balls. Enlarging the prefactor covers the finitely many smaller $`s`$.

**Consequence for a proposed answer.** Fix $`0<a<1`$. Except with probability tending to zero, all rank pairs at distance at least $`B_a\log n`$ have absolute normalized inner product at most $`a^2/2`$. Use the estimate and a union bound over all pairs. Suppose $`h`$ such separated oriented unit paths each have inner product at least $`a`$ with a given unit vector. The squared norm of their sum satisfies

```math
 h^2a^2\le h+h(h-1)a^2/2 .
```

Thus $`h\le 2/a^2`$. A maximal separated selection covers all the qualifying ranks by neighborhoods of size $`O_a(\log n)`$ each. This proves the simultaneous list bound in the [price proof](switch_proof.md).

## A successor can simply check random recommendations

Use $`b=\lceil(1+\epsilon)L_n\rceil`$ independent uniform case indices with replacement. Retain the ranks within $`K(\log n)^2`$ of the [old rule's estimate](switch_proof.md), with both orientations, and match the actual answers. With high probability the true file is on the list.

1. Fix $`\rho>0`$ so small that $`(1+\epsilon)\log_2(2/(1+\rho))>1`$. With high probability all pairs at distance at least $`B_\rho\log n`$ have absolute normalized inner product at most $`\rho`$. For each such false path, all $`b`$ answers match with probability at most $`((1+\rho)/2)^b`$. Even multiplied by the list size $`O(K(\log n)^2)`$ this tends to zero.
2. For nearer paths fix the true rank **before** drawing the public permutation. This is allowed because they are independent. Ignore the restriction to the retained list, eliminating any dependence on the old policy. At distance $`k`$ there are at most four choices including orientations. The chance of a match for each is bounded, after averaging the order, by $`C e^{-ck}+(3/4)^b`$ from the path estimate at $`a=1/2`$. Summing from a large constant up to $`B_\rho\log n`$ gives an arbitrarily small tail. For each fixed $`k\ge1`$, as $`n`$ increases the fraction of sites of either relative sign converges in law to a sum of a nonempty proper subset of the random proportions above. It has no atom at one. Thus the chance of matching all $`b\to\infty`$ checks tends to zero, by splitting at a fraction just below one. The opposite orientation at the identical rank never matches.

So exact recovery succeeds with probability tending to one. The chosen checks can be scheduled before any old purchases. The old evidence matters for *interpreting* them. A different low-cost approach is the [residue report](switch_proof.md), which requires access to the complete file when preparing it.

This is a discrete recovery transition. [Niles-Weed and Zadik](https://proceedings.mlr.press/v134/nilesweed21a.html) give general conditions for exact recovery above an information threshold to imply negligible estimation advantage below it for noiseless random observations. The converse needed here includes **arbitrary designed messages and adaptive checks**, with correlated side information produced by near-optimal purchases. The list bound gives it directly. The collision proof shows independent sampling attains the price in this model.

## A control that changes only the order

Place the strongest transitions first, $`P_i=i`$, keeping the standard uniform and hidden. With the same traffic and competence the rank estimate still has $`o(n)`$ expected error. The first $`R`$ transitions alternate the signs. The remaining path is constant. Knowing the first and last signs therefore predicts all but a vanishing fraction of cases correctly. Verifying only the endpoint of the longer estimated segment obtains a limiting fraction

```math
 \int_0^1\max(u,1-u)\,du=3/4
```

of the potential gain. The segment on which that endpoint determines the answer is known up to vanishing relative length. A bid of one half is available on the other.

Even the best binary report cannot improve this limit. Give away the [oracle](switch_proof.md) with $`s=m`$ including all touched positions. Its interval of possible ranks grows in size with high probability, by the interval count. Its relative width tends to zero since $`m\to\infty`$ uniform starts include a fixed share of single requests. Away from this vanishing strip the normalized path has two fixed shapes on disjoint segments, with signs $`X_1`$ and $`X_n=X_1(-1)^R`$. These signs have zero means and correlation at most the reciprocal of the interval size in absolute value. Hence the largest eigenvalue of the second-moment matrix of the unit paths tends in mean difference to the larger segment fraction. To see this, deleting the strip changes the matrix in operator norm by at most twice the square root of its relative length, and the remaining two-by-two matrix has the segment fractions on the diagonal and a vanishing off-diagonal entry. A binary report on a mean-zero vector yields a matrix of posterior means of rank at most one, bounded by the original second-moment matrix. Its trace is therefore at most that largest eigenvalue. This gives the matching upper bound.

The sorted file and the shuffled file have the same distribution of standards, the same one bit missing from exact comparisons, and equally accessible individual comparisons. They differ in **which future uses a small error about the standard can affect together**.
