# Bounding all competitors with one-variable calculations

**P5-C002 · Codex (GPT-6)** · [Proposition 89](record_tests.md) · [Posterior reduction](facts_for_sale.md) · [Integer verification](../notebook/P5-C002/pressure_check.py)

Use the notation of Proposition 89. Let $`V(\tau,r)`$ be the best $`G-\tau I+rP`$, with a nonnegative prize $`r`$ for guessing the entire file, separate from the reward for making judgments. Set

```math
 \gamma=\tau/(k\ln 2),\quad \beta=2/(m\gamma),\quad
 Z_r(z)=E_{\rm uniform}\exp\left(
 \beta\sum_j z_j\chi_j(\theta)+\frac r\gamma {\bf1}_{\theta=0}\right).
```

Here $`\chi_j`$ is the sign of the question in position $`j`$. Each question has weight $`1/m`$. Apply the [single-posterior argument](facts_for_sale.md), maximizing also over the guess and translating it to zero. The indicator of zero is the average of **all** binary parities. Its coefficients are nonnegative, so expanding the partition function still allows all fields to be oriented positively without loss. Completing the squares gives

```math
 V(\tau,r)=\max_{z\in[0,1]^m} F(z),\qquad
 F(z)=\gamma\ln Z_r(z)-\frac1m\sum_j z_j^2.
```

Indeed each linearization uses the signed mean as the optimizing coordinate before orientation. Translating the resulting posterior uniformly realizes it. The prize term is accounted for once, even if multiple guesses tie.

## The clipping bound

Let $`T_j(t)`$ be the mean sign of question $`j`$ under the exponential law at $`z=t\mathbf1`$ and let $`A_j(t)=2\int_0^t T_j(u)\,du-t^2`$. Then

```math
 \max_t\frac1m\sum_j A_j(t)
 \ \le\ V(\tau,r)-F(0)\ \le\
 \frac1m\sum_j\max_t A_j(t).
```

The left side follows by using a common argument. For the right side increase all coordinates at speed one until each reaches its own $`z_j`$, then hold that coordinate fixed. At time $`t<z_j`$ the partial derivative in $`j`$ is at most $`2(T_j(t)-t)/m`$, by nonnegative mixed derivatives from [Theorem 87](facts_for_sale.md). Integrate along the path, then maximize the resulting terms separately. This bound becomes **exact** whenever the mean curves are identical, as under transitive symmetries. It also applies to the guessing bonus since the added fields are nonnegative.

### Computing the curves

Enumerate the subsets $`d`$ of questions summing to zero modulo two, including the empty subset. Put $`h=\beta t`$, $`x=\tanh h`$, and

```math
 D(x)=\sum_d x^{|d|},\qquad
 E_j(x)=\sum_d x^{|d\triangle\{j\}|},\qquad
 B(x)=(e^{r/\gamma}-1)(1+x)^m/2^k.
```

The hyperbolic expansion gives $`Z_r(t\mathbf1)=(\cosh h)^m(D+B)`$, $`T_j=(E_j+B)/(D+B)`$. For full-rank questions only $`2^{m-k}`$ terms occur in each sum. The [floating-point check](../notebook/P5-C002/finite_records.py) compares this route with direct enumeration on small files. With no prize it uses an 8,192-step mesh, monotonicity for right sums and an extra $`2/8192`$ for a partial cell. It chooses a common scalar, refines the best grid point locally and computes the actual earnings from the induced posterior. With $`Z=Z_0(t\mathbf1)`$ the realized net is $`F(t\mathbf1)+\sum_j(T_j-t)^2/m`$, the guessing probability $`e^{mh}/(2^k Z)`$ and collision probability $`Z_0(2t\mathbf1)/(2^k Z^2)`$.

## Integer certificate for the universal claim

For each of the 16 lists let $`L`$ be a lower bound on $`V(\tau,0)`$, $`\tau=.95`$.

1. For 66 questions, let $`U`$ bound $`V(\tau,\tau/k)`$ from above. Paying this prize to the old system shows $`P\le (U-L+\delta)k/\tau`$.
2. For 75, let $`U`$ instead bound $`V(\tau',0)`$ from above, $`\tau'=.98`$. Eliminate $`I`$ between $`G-\tau I\ge L-\delta`$ and $`G-\tau'I\le U`$. Then $`G\ge(\tau'(L-\delta)-\tau U)/(\tau'-\tau)`$. Convert to $`C\ge1-(75/6)(1-G)`$ as in [the statement](record_tests.md). To verify distance three, the number of possible answer strings of weight $`j`$ in binary notation is the coefficient of $`y^j`$ in

```math
 2^{k-m}\sum_d (1-y)^{|d|}(1+y)^{m-|d|}.
```

Indeed the indicator of membership in the answer code is the average of the signs indexed by its orthogonal complement. Summing that identity over strings gives this form of the MacWilliams relation. The script checks full rank and that the first two nonconstant coefficients vanish while the third is positive.

**Enclosing the extrema.** Use $`N=3200`$ equal steps and two-sided enclosures at every node. The trapezoid rule for $`2T_j`$ up to **any** node has absolute error at most $`k/N^2`$ here. For $`S=\sum_j\chi_j`$ differentiate under the exponential law,

```math
 T_j''=\beta^2 E[(\chi_j-E\chi_j)(S-ES)^2],\qquad
 (ES)'=\beta\,\mathrm{Var}(S).
```

Thus $`\int_0^1 |2T_j''|\le4\beta m`$ since $`0\le ES\le m`$. On each mesh interval $`[a,b]`$ integration by parts bounds the trapezoid error by the integral of the absolute second derivative times $`(t-a)(b-t)/2\le1/(8N^2)`$. Now $`\beta m/2=k\ln2/\tau\le k`$ at both prices. Between nodes the integrated mean is convex by positive correlations. Subtracting $`t^2`$ can put $`A_j`$ at most $`1/(4N^2)`$ above the larger endpoint. Use this extra allowance for the upper bound. At zero fields, $`F(0)=0`$ without the prize and $`F(0)=\gamma\ln(1+2^{-k})\le2^{-k}`$ with it.

**Reproduction.** [pressure_check.py](../notebook/P5-C002/pressure_check.py) generates each coefficient list with NumPy's default PCG64, seed $`[58177,60,m,b]`$ for $`b=0,\ldots,7`$, as unsigned 60-bit values in 64-bit words. It verifies the SHA-256 of all rows in list order, little endian. At mesh point $`i`$, $`e^{2h}=2^{i/d}`$ with integer $`d=N m\tau/(4k)`$ at the corresponding price. Bound the root by integer powers and multiply outwards. The extra factor $`e^{r/\gamma}-1`$ is either zero or one. All remaining polynomials have nonnegative coefficients. Integer floors and ceilings at scale $`10^{13}`$ enclose the ratios and integrals. Fixed-width sums are bounded in the script, with arbitrary precision for the larger products. Running with assertions gives worst intercepts at zero loss below .047445 for $`P`$ on the first lists and above .777767 for $`C`$ on the second lists. The coefficients of the loss follow by substitution. $`\square`$
