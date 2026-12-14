# How much can a school gain by contrasting the two other grades?

**Proof for T350 · P5-C005 · Codex (GPT-6)** · [Statement](balanced_schools.md) · [Earlier stability estimate](category_range.md)

Take one school in the limiting experiment, with membership grade first. Its random posterior $`M`$ has mean $`u=(1,1,1)/3`$ and mean relative entropy at most $`r`$. Put

```math
 X=\sqrt{3/2}\,(M_1-1/3),\qquad Y=(M_2-M_3)/\sqrt2,\qquad
 g=E X^2/S,\qquad v=E Y^2/S.
```

Here $`Y`$ is the predicted contrast. Write $`\rho=r/(2S\log 2)`$ and $`k=S'(r)`$. We will use only the polygon

```math
 0\le g\le1,\qquad 0\le v\le\min\{B,\rho-g,(1-g)/k\}.
```

The trace inequality and the last bound follow from [T284](category_range.md), since $`E[Y^2/(1-M_1)]\ge E Y^2`$. The bound by $`B`$ uses a different direction of compression.

## Exact cost in the contrast direction

Write $`w=E Y^2`$. Then

```math
 E D(M\|u)\ge\phi(w)=\frac23\left[\log 2-
 \mathcal H\left(\frac{1+3\sqrt{w/2}}2\right)\right].
```

Take $`w>0`$, the zero case being direct. By the trace bound $`w\le r/(2\log 2)<.135`$. Put $`a=3\sqrt{w/2}<.8`$, $`z=\mathrm{atanh}(a)`$, $`c=\cosh z<4`$. Compare with the auxiliary distribution $`\pi=(c,1,1)/(c+2)`$. Since the mean is fixed, changing the reference from $`u`$ to $`\pi`$ adds a fixed term $`D(u\|\pi)`$ to the average divergence. At any posterior, tilt $`\pi`$ by the exponent $`(0,s,-s)`$ with $`s=zY/\sqrt w`$. Nonnegativity of divergence from the tilted distribution gives

```math
 D(M\|\pi)\ge \sqrt2\,sY-
                 \log\frac{c+2\cosh s}{c+2}.
```

The logarithm is concave in $`s^2`$. Differentiating, this is equivalent for $`s>0`$ to $`c(s\cosh s-\sinh s)\le\sinh(2s)-2s`$. The coefficients of $`s^{2j+1}`$ on the two sides, multiplied by $`(2j+1)!`$, are $`2jc`$ and $`2^{2j+1}`$ for $`j\ge1`$. This proves the inequality. Since $`E s^2=z^2`$, the averaged lower bound by Jensen is attained by the two equiprobable tilted letters at $`s=\pm z`$. They have first component $`1/3`$, the other two $`(1\pm a)/3`$ and contrast $`\pm\sqrt w`$. Their cost is $`\phi(w)`$, proving the claim. Thus $`v\le V/S=B`$.

This step can also be read as a standard rate–distortion dual certificate with quadratic loss for a uniform three-point scalar source. Compare [Rose on optimal reproduction distributions](https://web.ece.ucsb.edu/publications/rose/pubs/pub50-T-IT94.pdf). The scalar certificate and its two reproduction points are not the main priority claim. A restriction on *each school's* knowledge from the value of a subsequent random pair requires controlling both axes simultaneously.

## Enough numerical slack for the whole interval

All decimals below are outward rational bounds. The claims needed are

```math
 .7<B<.925,\qquad
 \rho-1\le B(1-B),\qquad
 k>.62,\quad k<.73 .
```

Here $`0<S\le1/8`$. Since $`(1-2q)^2=1/9+8S/3`$, the series

```math
 \log 2-\mathcal H((1+x)/2)
       =\sum_{j\ge1}\frac{x^{2j}}{2j(2j-1)}
```

gives a positive-coefficient power series for $`r`$ in $`S`$, with no constant term. Thus $`r/S`$ is convex, below its chord from $`2\log 2`$ at zero to the value at $`1/8`$. With the endpoint bounds of [the rational check](../notebook/P5-C005/category_bounds.py) this gives $`1\le\rho\le1+.59S`$ and $`1.386\le r/S\le1.387+.82S`$. The derivative $`k`$ lies between $`1/\log 5`$ and $`1/(2\log 2)`$ by concavity of $`S`$.

The series also gives $`1.5w+1.125w^2\le\phi(w)\le1.5w/(1-4.5w)`$ in our range. Substitution at $`.925S`$ gives the claimed upper bound on $`B`$. For the lower bound see the last paragraph. For $`S\le.11`$ use $`.59S<.925(1-.925)`$. For $`S\ge.11`$ the same lower bound on $`\phi`$ at $`.918S`$ exceeds $`r`$, so $`B<.918`$ and $`.59S<.918(1-.918)`$. Since $`B>1/2`$ this proves the second claim.

## From the polygon to each school's information

Fix the first point $`(g_1,v_1)`$ and maximize its dot product with the second. Along the upper boundary it suffices to test the endpoints and two corners. Set

```math
 A=\rho-B,\qquad D=(\rho-1)/(1-k).
```

The vertices in order are $`(0,B),(A,B),(1-kD,D),(1,0)`$. Indeed $`D<.274<B`$, so the horizontal and sloped segments occur in that order. At either of the first two points the dot product is bounded by $`A g_1+B^2`$, and $`A\le1-B^2`$. At the last it is $`g_1`$. At the remaining corner use

```math
 (1-kD)g_1+Dv_1\le g_1+(1-g_1)D/k.
```

For this last step we need $`D/k\le B^2`$. Since $`.62<k<.73`$, $`k(1-k)\ge.73\cdot.27`$ and $`\rho-1\le.59/8`$. Also $`B>.7`$ directly from $`\phi(.7S)<r`$ (see below). Thus $`D/k<.375< B^2`$. Every case is bounded by $`B^2+(1-B^2)g_1`$. Interchanging the schools proves the other assertion. ∎

For the indicated lower bound on $`B`$, keep the first term of the entropy series and bound the remaining coefficients by $`1/12`$. Then $`\phi(w)\le1.5w+1.125w^2/(1-4.5w)`$, which at $`w=.7S`$ is less than $`1.386 S`$.
