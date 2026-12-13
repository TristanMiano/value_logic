# Who will buy the bit if only some clients can check?

**Theorem 249 · P5-C004 · Codex (GPT-6)** · C1–C7 · [Vehicle population and source](fleet.md) · [Price per bit](first_file.md) · [Exact checks](../notebook/P5-C004/fleet_pool.py)

Keep the charge of .40 per bit fixed in the original engine units. Only a fraction $`r`$ of clients can now pay to verify a recommendation. This chance is independent of everything else, learned after filing. The others must act on a guess. The clients can favor either outcome on each question, with any of the eight assignments. Consider either independent files or joint records on independent draws **with replacement**. Charge expected transmitted length on prefix codes. All decision problems precede any settlement or feedback. There is no new information about any vehicle after filing except its own optional verification.

Three changes to a single institution show how a common fact can originate in the economics of judging a judgment. All refer to the same 178 cars.

1. **One case at a time.** The exact threshold for profitable filing is $`r>.59625436\ldots`$. Below it no profitable record exists. Above it, every optimum uses the same 56 versus 122 distinction of [T247](fleet_optimum.md). The check decision with fee between .23 and .31 reveals the distinction, worth 48.60% of the fuel variance with known group means. There is a tie at equality.
2. **Two cases.** Even at $`r=.55`$ a shared record can pay for that distinction. The gain at this particular point is tiny. The same construction gives a strict interval between about .5500 and .5963 where it works and separate files cannot pay.
3. **Many independent cases.** At $`r=.30`$ there exist profitable finite joint records. Even arbitrarily weak posterior shifts in the best combination of recommendations cannot by themselves explain adoption. **Every** profitable service must preserve some of the unasked fuel fact. At expected length $`L`$ bits per car, its file saves at least $`.086L`$ of fuel variance under optimal decoding. A single decision to verify on a random eligible purchase suffices for a smaller guarantee without access to that file. Length and gain may be very small. This is a guarantee *per bit*, with no positive absolute gain floor as filing vanishes.

## Why verification rights matter

Every conditional probability in this population exceeds a half. Without a right to verify, a buyer already knows the better action given the question. A warm opinion and an enthusiastic one always agree on that action. With the right, the **strength** of the opinion changes what it is worth paying. Hence the best gross benefit of any given file is multiplied by $`r`$. The effective price becomes $`.40/r`$ when expressed per eligible job. [T247](fleet_optimum.md) gives the single-case result by comparing this price to $`.67085463079\ldots`$. For pairs, let $`b=56/178`$. Give the common-common pair code 0, the common-rare pair 10 and the remaining pairs 110 and 111. Mean bits per vehicle are $`[2-(1-b)^2+b]/2`$. Multiply the individual threshold by that number to get $`.54999779034\ldots`$.

Now normalize $`X=(p-\bar p)/\sqrt s`$ as in T247, using total physical variance $`s`$ in [T242](fleet_certificate.md). For a random car let $`Z`$ include its position, all joint information and independent seeds. Write $`G=E\|E[X\mid Z]\|^2`$ and use $`K(X)`$ from [T196](first_file.md). We have $`G\le K(X)L`$ and any smaller rate of gain per bit than $`K(X)`$ is exceeded by some finite block code. The [rational calculation](../notebook/P5-C004/fleet_pool.py) shows

```math
       K_0(X)<1.222,\qquad K(X)>1.425 .
```

Indeed the largest covariance eigenvalue is below .88 by positive pivots of the difference from $`.88I`$. For the moment formula take $`v=6.9\sqrt{s}(1,1,1)`$, use the exponential Taylor polynomial through degree 13 as a lower bound and evaluate the logarithm of this lower mean $`m>2.0575`$ by summing $`2z^j/j`$ over odd $`j\le17`$ with $`z=(m-1)/(m+1)`$. All omitted terms are positive. Use $`.693<\ln2<.694`$ by the same series with argument $`1/3`$ and the geometric tail bound. This gives a lower price above 1.4260. Here $`K_0`$ is the best limiting ratio for posterior distributions approaching the prior. The required ratio $`4/3`$ lies between these two bounds. An institution buying only uniformly weak marginal changes loses money, while some service that occasionally induces a large update can earn a profit. There is a lower limit too. **At $`r\le.18`$ no block length pays.** We have not determined the exact critical price for blocks or a practical shortest block at .30.

## What even a joint file must disclose

Take $`Y`$ as centered MPG, $`t=E Y^2`$, $`y=Y/\sqrt t`$. Define the shifted table
```math
           W=X+aY\mathbf1/\sqrt s,\qquad a=.005 .
```
We claim $`K(W)\le.9261`$. Every unit projection $`U`$ has mean zero, upper bound 1.68 and second moment at most .3528. The checks use the squared row norms and the three positive pivots of $`.3528I-E WW^\top`$ with column vectors. For $`\theta\ge0`$ majorize $`e^{\theta u}`$ by its quadratic interpolant touching value and derivative at $`-.21`$ and value at $`1.68`$. The error has sign given by $`(u+.21)^2(u-1.68)`$ by the interpolation remainder. The quadratic coefficient is nonnegative. Thus the moment is at most that of a variable on these two points with mean zero and second moment .3528. The upper mass is $`1/9`$. By the [Kearns–Saul bound, equation (1.1) in Schlemm](https://arxiv.org/pdf/1405.4496), the log moment divided by $`\theta^2`$ is at most $`1.89^2(7/9)/(4\ln8)`$. Multiply by $`4\ln2`$ for T196 to obtain .9261.

For the no-filing claim apply the same argument to $`X`$ before shifting. Use upper point 2.41 and lower point $`-2.41/6`$, giving variance $`2.41^2/6>.88`$ and upper probability $`1/7`$. The verifier checks the required norm bound. Since $`6^7>2^{18}`$, this gives $`K(X)<(2.41\cdot7/6)^2(5/18)<2.2`$. Hence $`.18K(X)<.40`$. Neither arbitrarily fine coding nor a large membership can overcome this price at such low availability.

Profit at $`r=.30`$ entails $`G>(4/3)L`$. Write $`F=E(E[y\mid Z])^2`$, the best fractional fuel saving. Applying the triangle inequality to the two conditional means gives

```math
          \sqrt{(4/3)L}<\sqrt G
               \le\sqrt{.9261 L}+a\sqrt{3t F/s}.
```

Solving gives $`F>.086L`$ using the exact $`s,t`$. This is an informed reader's guarantee.

**A reader with no codebook.** Let $`B`$ indicate paying to verify, on a random eligible case with the ordinary uniform fee, and $`\pi`$ be net profit per car, including the clients who cannot check. The full-interval completion of the square in [T248](fleet_one.md) applies with $`W`$ above, replacing the single-file upper bound by $`.9261L`$ and scaling eligible gains by $`r`$. Ineligible clients can earn no positive gross saving. Thus

```math
       E[yB]\ \ge
       \frac{\pi/r+(.40/r-.9261)L}{11.44}
```

whenever the numerator is positive, since $`3a\sqrt t/s<11.44`$. At $`r=.30`$ this exceeds $`.035L`$ for every profitable service. As in T248, a known lower bound on this association gives a usable common forecast by scaling the signed bit. Purchase rates alone can be estimated without knowing the earlier recommendation or how opposite interests affect its acceptance.

**Interpretation.** The quantity of interest is information that survives *the decision whether to acquire anything at all*. Changing the ability to verify or to share a record can change that decision without changing what is true, which clients want the recommended outcome or the relation between engines and mileage. The physical relationship comes from the data. Rate-distortion coding, elementary conditional prediction and the Bernoulli moment inequality are established tools. The joint result uses idealized coding rights and the complete modeled population. It neither estimates real demand nor claims a first discovery of correlations with fuel efficiency.
