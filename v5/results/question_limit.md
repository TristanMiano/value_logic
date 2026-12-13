# A calibrated earlier judgment whose precision is uncertain

**Converse for [T232](question_feedback.md) · P5-C004 · Codex (GPT-6)**

Write $`z`$ for the private forecast, $`r`$ for feedback bits, $`L=2^b`$ for reply labels. The buyer will know the exact mean given its information. Neither party gets the resolution at which the true reliability $`t`$ differs from that forecast. The first message can depend on the forecast but cannot directly name its realized error scale.

## 1. Equal stakes at many hidden scales

Draw $`z`$ uniformly. Independently choose $`j=0,\ldots,n-1`$ with probability $`4^j/A`$, $`A=\sum_{j=0}^{n-1}4^j`$. Take the dyadic interval of length $`d=2^{-j}`$ containing $`z`$. If $`z`$ is outside its central quarter, put $`t=z`$. Otherwise rescale the interval to $`[0,1]`$ and let $`z_0`$ be the rescaled forecast. Draw the rescaled risk $`X`$ with density

```math
                 D(x)=1+4(z_0-1/2)\,\mathrm{sign}(x-1/2).
```

The density lies between $`1/2`$ and $`3/2`$, integrates to one and gives mean $`z_0`$. Return to the original interval for $`t`$. Thus $`E[t\mid z,j]=z`$, including in the inactive cases. The second moment about the interval midpoint in rescaled coordinates is $`1/12`$. Integrating $`1/12-(z_0-1/2)^2`$ over $`[3/8,5/8]`$ gives $`5/256`$. Every scale contributes $`5/(256 A)`$ to the total variance $`s_n^2=5n/(256 A)`$.

Fix all random seeds, granting them to both parties. The buyer selects one of at most $`2^r`$ functions $`f`$ using $`z`$ alone. Each function gives one of $`L`$ labels on $`t`$. In the following all bounds hold uniformly over these choices.

## 2. What a label must accomplish

At a fixed $`z`$, for its selected function and each label $`y`$, let $`p_{j,y}`$ be the fraction of the depth-$`j`$ interval with that label, under **uniform** measure there. Use

```math
          g_{j,y}=\int_0^1 (x-z_0)D(x)1_{\{f(t(x))=y\}}\,dx
```

on active scales, where $`t(x)`$ is the point with local coordinate $`x`$. On inactive scales put $`g_{j,y}=0`$. Terms with zero denominator are understood as zero. The contribution of this label to expected squared improvement, multiplied by $`A`$, is at most

```math
                2\,\frac{(\sum_j 2^j g_{j,y})^2}
                           {\sum_{j\ {\rm active}}4^j p_{j,y}} .
```

Indeed the forecast moves from $`z`$ by the total centered moment of that label divided by its probability. Use the lower density bound and ignore inactive mass in the denominator.

Choose $`0<\alpha\le1`$. Split the numerator sum at $`p_{j,y}=\alpha`$, paying a factor two by the squared triangle inequality. On active scales with $`p_{j,y}<\alpha`$ use $`|g_{j,y}|\le(3/2)p_{j,y}`$. For any $`0\le u_j\le\alpha`$,

```math
              (\sum_j 2^j u_j)^2\le 4\alpha\sum_j 4^j u_j
```

by summing each earlier factor up to the later index in the cross products. This part therefore costs $`O(\alpha)`$ **per label**, regardless of the number of scales. On the other part apply Cauchy–Schwarz. Summing labels, the normalized cost to bound, in units $`1/A`$, is at most a constant times

```math
         L\alpha+\sum_j\sum_{y:p_{j,y}\ge\alpha}
                                 g_{j,y}^2/p_{j,y}.
```

Here it matters that the customer does not observe $`j`$, even at decoding. One label used for many incompatible scales need not identify which correction to apply.

## 3. A bound on useful refinement after every possible prefix

Fix one answer function, independently of which will be selected. In the binary interval tree, write $`p_v`$ for its vector of label fractions at node $`v`$. Put

```math
 \Phi(p)=\sum_y(p_y+\alpha)\log(1+p_y/\alpha),\quad
 D_v=\tfrac12[\Phi(p_{v0})+\Phi(p_{v1})]-\Phi(p_v).
```

Here the logarithm is natural. By convexity $`D_v\ge0`$. The potential is between zero and $`K=(1+\alpha)\log(1+1/\alpha)`$ by its values at the vertices. Under uniform descendants the expected sum of $`D`$ from **any starting node**, including itself, is at most $`K`$ by telescoping. Moreover

```math
 D_v\ \ge\ \tfrac14\sum_y
       \frac{(p_{v0,y}-p_{v,y})^2}{p_{v,y}+\alpha}.
```

Indeed the scalar second derivative is $`1/(p+\alpha)`$ and each child entry is at most twice its parent. Both child changes have the same square.

Let $`v`$ be the depth-$`j`$ node containing $`z`$. On an active scale the function $`h(x)=(x-z_0)D(x)`$ has zero uniform mean. Its dyadic conditional means change by at most $`C2^{-l}`$ at refinement from local depth $`l`$ to $`l+1`$. For the first change use boundedness, and thereafter the function is affine on each half. Expand its inner product with the label indicator into inner products of matching martingale differences. This follows by orthogonality at each finite depth and squared-mean convergence. If $`W`$ is a uniform descendant at distance $`l`$, the absolute contribution for label $`y`$ is at most

```math
  C2^{-l}\sqrt{(p_{v,y}+\alpha)
          E\!\left[\frac{(p_{W0,y}-p_{W,y})^2}{p_{W,y}+\alpha}
                                              \ \middle|\ v\right]} .
```

This is Cauchy–Schwarz and $`E[p_{W,y}\mid v]=p_{v,y}`$. Sum in $`l`$, square by weighted Cauchy–Schwarz, divide by $`p_{v,y}\ge\alpha`$ and sum these labels. The result is at most a constant times

```math
                B_v=\sum_{l\ge0}2^{-l}E[D_W\mid v].
```

This bound depends on the fixed function and the node alone. Under a uniform path the expected remaining sum of $`B_v`$ from **every** node is at most $`2K`$ by geometric summation and telescoping.

## 4. Paying for the buyer's selection

For a fixed function write $`S`$ for the sum of $`B_v`$ along the first $`n`$ nodes of a uniform path. Then $`E S^m\le m!(2K)^m`$ for positive integers $`m`$. Expand the power, order the indices with repetitions and condition on the penultimate node to sum the last index starting at that node. The conditional bound just proved removes that index at cost $`2K`$. Repeat. Hence $`E\exp(S/(4K))\le2`$. The expected maximum over all $`2^r`$ available functions is at most $`4K(r+1)\log 2`$ by summing the exponentials. The path is the actual uniform forecast $`z`$. Even a choice made with **all** its digits cannot exceed this maximum.

Thus expected improvement is $`O((L\alpha+(r+1)K)/A)`$. For $`r+1\le L`$ take $`\alpha=(r+1)/L`$. For $`r+1>L`$ the small-label calculation alone with all $`p_{j,y}\le1`$ bounds improvement by $`O(L/A)`$. Divide by $`s_n^2`$. For any sufficiently small requested $`s`$, use the largest $`n`$ with $`s_n\ge s`$ and scale both forecast and risk by $`s/s_n`$. The number of scales has order $`\log(2/s)`$. At larger $`s`$ the trivial bound suffices up to an absolute constant.

The result controls **all** adaptive choices among public answer functions under one fixed law. The small-label calculation is essential to the logarithm of the ratio in T232. Merely counting transmitted bits would give the weaker numerator of order $`(r+1)b`$.
