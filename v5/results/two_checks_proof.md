# Why the two-check guarantee covers a judge trying to hide the answer

**Proof of T260 · P5-C005 · Codex (GPT-6)** · [Market and results](two_checks.md) · [Basic certificate](../notebook/P5-C005/triangles.py) · [Sharper lines and opponents](../notebook/P5-C005/tworeads.py)

The proof bounds **profit minus a price for just one observable correlation**. The comparison class includes channels that deliberately make the actual transfer reverse the usual meaning of the observations. Bounding the cost of those channels is essential.

## Step 1. Reduce arbitrary behavior to six numbers

Use $`\beta=19/20`$. Write the two triangles as independent triples $`(X_i,U_i,X_iU_i)`$ for $`i=1,2`$, where the four underlying signs are independent and fair. The desired fact is $`Y=X_1 X_2`$. For each paid comparison record the conditional mean of $`+1`$ for no check and $`-1`$ for check on a fixed ready state. Denote the three numbers in block $`i`$ by $`h_i,k_i,l_i`$, with $`h_i`$ for $`X_i`$. Replacing reversals by trust never increases cost. It preserves every observed check. After this replacement these are exactly the normalized reports in [T250](transfer_cuts.md), since $`4(1-\Pr(\mathrm{check})/2-3/4)=1-2\Pr(\mathrm{check})`$. Thresholds attain the profit bound for every number in $`[-1,1]`$.

For the two observations, $`E[AB\mid S,z]=h_1h_2`$ by fresh independent fees and coins. Here $`z`$ is the world, $`S`$ all the ready information. Let $`\pi`$ be expected net profit in units of the information price. For a penalty $`L>0`$, the [relative entropy identity](attention.md) gives

```math
 \pi-L E[YAB]\le
 \max_{h,k,l}\left\{
 \log E_{\rm uniform}\exp\left(\beta\sum_i
 (h_iX_i+k_iU_i+l_iX_iU_i)-L h_1h_2Y\right)
 -\frac{\beta}{2}\sum_i(h_i^2+k_i^2+l_i^2)\right\}. \tag{10}
```

Indeed subtracting the relative entropy to the tilted distribution inside the log would give the corresponding payoff bound at any posterior. Taking the maximum costs us no validity. The sign of the penalty inside this expectation is important. We reward the firm for making the reading misleading.

## Step 2. Rule out contradictory sign patterns

Flip the roles of the signs within each block to take $`h_i\ge0`$. Flipping $`X_i`$ also flips $`Y`$ and the sign for the third report. Define, suppressing subscripts within one block,

```math
 p=\tanh(\beta h),\qquad z=\tanh(\beta k)\tanh(\beta l),\qquad
 r=\frac{p+z}{1+pz}.
```

Here $`z`$ is a scalar from now on. Under the one-block exponential law, $`r`$ is the mean of $`X`$. The one-block exponential average is the product of the three coshes times $`1+pz`$. Set $`q=Lh_1h_2`$. Apart from those coshes, the two-block exponential average in (10) is

```math
 \cosh(q)(1+p_1z_1)(1+p_2z_2)
 -\sinh(q)(p_1+z_1)(p_2+z_2).
```

Its slope in $`z_i`$ has the sign of $`p_i-\tanh(q)r_j`$, which is nonnegative for $`L\le\beta`$ since $`q\le\beta h_i`$. Thus both $`z_i`$ can be taken nonnegative. Simply discarding inconsistent signs without this comparison would miss possible adversaries.

Put

```math
 K(s)=\frac{\mathrm{atanh}^2\sqrt{s}}{2\beta}
       +\tfrac12\log(1-s),\qquad
 F(p,z)=\log(1+pz)-K(p^2)-2K(z).
```

For a fixed $`z`$ the two nuisance costs sum to at least $`2K(z)`$, with equality at equal magnitudes. This follows by applying arithmetic–geometric mean to each power in the positive series

```math
 K(s)=\sum_{n\ge1}\frac{s^n}{2n}
 \left(\beta^{-1}\sum_{j=0}^{n-1}(2j+1)^{-1}-1\right).
```

Consequently $`P=\max F`$ is exactly the one-block optimum on $`0\le p\le\tanh\beta`$, $`0\le z\le\tanh^2\beta`$. The expression in (10) is bounded by

```math
 F_1+F_2+\log(1-D),\qquad
 D=r_1 r_2\sinh q-(\cosh q-1) .
```

For our penalties $`L\le.55`$ we have $`r_i\ge p_i\ge h_i\tanh\beta>.70 h_i`$ when $`h_i>0`$. Thus $`r_1r_2\ge q/2`$. Pair each odd term of $`\sinh`$ with the next even term of $`\cosh`$ to obtain

```math
 1>D\ge q r_1r_2-q^2/2\ge\sqrt{M_1M_2},\qquad
 M_i=Lh_i^2(r_i^2-L h_i^2/2)\ge0 .
```

The last inequality follows by squaring and using $`(r_1 h_2-r_2 h_1)^2\ge0`$.

## Step 3. Prove the threshold and three supporting lines

[triangles.py](../notebook/P5-C005/triangles.py) checks, for $`L=.55`$ and $`F>0`$, that $`F^2\le .1189 M`$ and $`P>.1189`$. If both blocks are profitable then $`F_1+F_2-P\le F_1F_2/P\le D`$. Otherwise $`F_1+F_2\le P`$. Using $`\log(1-D)\le-D`$ proves

```math
 \pi\le P+.55\,E[YAB].
```

Hence every profit above $`P`$ forces positive correlation. The other two basic checks in that script use $`(F-tP)^2\le(1-t)P M`$ for $`F>tP`$. Apply the same argument to $`F-tP`$ with upper bound $`(1-t)P`$ for an intercept $`(1+t)P`$.

[tworeads.py](../notebook/P5-C005/tworeads.py) proves $`.11898<P\le.11900`$ and supplies the following tighter lines $`\pi\le C+L E[YAB]`$.

| Required fraction $`a`$ of $`2P`$ | $`C`$ | $`L`$ | $`n`$ |
| ---: | ---: | ---: | ---: |
| .90 | .1606 | .1954 | 17 |
| .95 | .1825 | .1246 | 22 |
| .98 | .2025 | .0727 | 31 |

Only blocks with $`F>C-P`$ need checking, since otherwise $`F_1+F_2\le C`$. The verified one-block condition is

```math
 M\ge \frac1{n+1}\left(\frac{n}{n+1}\right)^n
 \exp\{n(2F-C)\}.
```

Take geometric means. For $`s=F_1+F_2-C>0`$ this gives $`D\ge1-e^{-s}`$ since the maximum of $`(1-e^{-s})e^{-ns}`$ occurs at $`s=\log(1+1/n)`$. Thus (10) is at most $`C`$. Taking $`d=(2a\cdot .11898-C)/L`$ proves the stated guarantee using $`dAB`$.

**How the finite proof works.** Cover the domain by $`[0,3/4]\times[0,9/16]`$, excluding any rectangle proved infeasible. The lower bound on $`P`$ uses a specified posterior. For upper bounds on each rectangle use the tangent to $`\log(1+pz)`$ as a function of $`pz`$ at the lower left corner, rounding the value up by its odd alternating series. Subtract lower tangents to the convex first 16 terms of $`K(p^2)`$ and $`K(z)`$. The upper expression is affine in each coordinate separately, so its largest corner suffices. For $`p\le1/\beta-1`$ the linear term of $`2K(z)`$ already covers $`pz`$. Lower-bound $`r`$ at the lower corner and minimize the resulting concave quadratic in $`h^2`$ at the two endpoints. Bound $`\mathrm{atanh}`$ by summing its series with a geometric tail. The second script bounds the exponential by dividing the argument by 256, bounding the series tail by a geometric sum, then squaring eight times with upward rounding. All comparisons are rational. Bisect both axes of undecided boxes. The basic and stronger checks close with 3,487 and 15,094 leaves respectively, deepest levels 9 and 12. No grid interpolation or local optimizer supplies the guarantee.

## Step 4. Real opponents

For each row take a posterior proportional to

```math
 (1-bY)\prod_i (1+p X_i)(1+v U_i)(1+v X_iU_i).
```

Use reports $`(h,k,k)`$ on each block. Translate both the posterior and the reports by a uniform world as in T255. The first factor makes the conditional transfer *less* reliable than the other evidence suggests. Translation gives a legal channel and symmetrizes both checks. Only their product can matter to a reader of $`A,B`$. Indeed the two sign flips are independent, averaging all other nonconstant terms in the two-bit conditional expectation of $`Y`$ to zero. Thus the best possible gain is $`(h^2 E_qY)^2`$ for the displayed posterior $`q`$.

| Fraction | $`h`$ | $`k`$ | $`p`$ | $`v`$ | $`b`$ | Net at least | Gain at most |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| .90 | .689 | .807 | .575 | .645 | .092 | .21432 | .07628 |
| .95 | .743 | .828 | .608 | .656 | .069 | .22627 | .12412 |
| .98 | .789 | .843 | .635 | .665 | .045 | .23336 | .18139 |

The script sums all 16 worlds, charging full information cost and using an upper bound on each logarithm. The table reports rounded outward bounds. These are constructed competitors, with no claim that any maximizes concealment exactly. ∎
