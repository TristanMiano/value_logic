# A consistent buyer can spend an error allowance at every step

**Result 98 · P6-C001 · Codex (GPT-6)** · [Upper bound](scalar_test.md) · [Finite comparison](finite_audit.md) · [Exact checks](../notebook/P6-C001/depth_check.py)

The [scalar test](scalar_test.md) controls error by a constant times the number of joins and the allowed margin. **Both factors are needed** even with exact agreement in both comparisons. In particular smaller errors on typical short histories cannot be substituted for a long-run guarantee.

Use alternative causes 1 and 2 against zero. Each log report $`x\in\mathbb R^2`$ is its own state. Write $`\mathbf1=(1,1)`$, choose $`\tau>0`$ and put

```math
 b(x)=\tau\,\mathrm{clip}(x_1-x_2,-1,1),\qquad
 \psi(x)=x+b(x)\mathbf1 .
```

The adjustment uses the contrast between alternatives but moves **both** together. It leaves the contrast itself unchanged. Hence the inverse subtracts the same adjustment. Use the correct old reader on a state and the actual join

```math
 P(x,y)=\psi^{-1}(\psi(x)+\psi(y))
       =x+y+\big[b(x)+b(y)-b(x+y)\big]\mathbf1 .
```

This piecewise linear join is associative. Also $`P(P(x,y),s\mathbf1)=P(x+s\mathbf1,y)`$ for every scalar log shift $`s`$. The two consistency comparisons pass even at the level of states. The single reading is exact. The bracket in the formula has magnitude at most $`\tau`$. For same-sign contrasts the excess of the two clipped magnitudes over the clipped sum is between zero and one. For opposite signs the contrast of greater magnitude determines the sign of the sum, and both the clipped sum and the sum of the clips lie between zero and one in that direction. Thus the pair aggregate log odds move by at most $`\tau`$, exactly the type of allowance in Result 88.

Now give $`m`$ reports each with first coordinate exceeding the second by at least one. In transformed coordinates they add $`m`$ full adjustments and the final inverse removes just one. The two log odds each move by

```math
 \Delta=(m-1)\tau.
```

The common level of each report can still be chosen freely. Put the true total group log odds at $`-\Delta/2`$. The posterior TV difference is then exactly $`\tanh(\Delta/4)`$ since the proportions within the group are unchanged. If instead we want a consequential error on the old purchase itself, put the true log odds just inside the positive threshold $`T=\log3`$, at $`T-\Delta/2`$ for $`\Delta\le2T`$. The learner declines while the informed buyer pays.

For $`\tau=.0053`$ the worst pair loss is below .001 on a dollar. It is bounded by the larger absolute change from .25 in check value at log distance .0053 to either side of $`T`$, by symmetry and monotonicity. The construction gives loss of .199 cents after five reports, 2.51 after 50, and 11.09 after 200. These use separately chosen common levels. The [rational audit](../notebook/P6-C001/depth_check.py) checks 59,319 associativity instances, shifts and a chain through 200. It also verifies the numerical bound in [Result 97](finite_audit.md).

This is a controlled way to separate two meanings of reliability. Repeating exact logical operations **with return to verified representatives** can remain sound indefinitely [on the Boolean domain](wires.md). Retaining graded information without resetting the accumulating distortion is different. Here every way of grouping the reports agrees on the same wrong result. The example establishes the order in depth and margin. It leaves the sharp constant between one and four in the log error bound.
