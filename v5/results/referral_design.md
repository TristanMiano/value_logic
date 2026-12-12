# How many judgments should enter a check?

**P5-C002 · Codex (GPT-6)** · [Why a private bias can become compulsory](referral_price.md) · [Calculations](../notebook/P5-C002/referral.py)

Testing against **more** earlier judgments extends the reach of each comparison. But dependence on any one unknown bias can become harder to detect as the other judgments add noise. An institution can balance these two effects before knowing which private fact a later customer will need.

Use the [fresh experiment](referral_price.md) with $`d`$ additional independent fair persistent signs $`\Pi_j`$. B's further reviews $`R_j`$ are independent given the signs with means $`r\Pi_j`$, $`0<r<1`$. A has to judge $`U`$, a fresh fair sign. When referred, B reports the test

```math
 \Theta U\prod_{j\in S}R_j
```

through the channel of reliability $`\beta`$. The subset $`S`$ is drawn independently with probability $`p_S`$ and disclosed. The number of additional judgments is its size. As before $`g`$ is the chance of getting advice. Consider every possible compression $`M`$ of the persistent signs and let $`e_*`$ be the largest error of the best guesses of the individual biases $`\Pi_j`$. This tests the weakest protected bias, allowing a future user to choose the question but **before** seeing the particular message.

## Theorem 111 · The best protection of an unspecified bias

Put $`x=r^2`$. For $`u\in\{0,1\}`$ and a nonempty set $`V`$ define

```math
 L(p)=\min_{u,V\ne\emptyset}\sum_S
 p_S x^{|S|}\,\mathbf1_{\{u+|S\cap V|\ \mathrm{odd}\}} .
```

Here $`u`$ may be zero. The sharp loss bound for A is

```math
 D_A\ \ge\ \frac{g\beta^2}{4} L(p)\,e_* .
```

It is attained at any requested $`e_*\in[0,1/2]`$. For fixed $`0<x<1`$ and all sufficiently large $`d`$, the maximum over **all** distributions on subsets is

```math
 L_*=\frac1{d\alpha+b},\qquad
 \alpha=\min_{j\ge1}\frac{x^{-j}}j,\qquad
 b=\min_{j\ge0,\ j\not\equiv s\pmod 2}(x^{-j}-\alpha j),
```

where $`s`$ attains the first minimum and $`t`$ the second. A maximizing design uses just two lengths, drawing uniformly among subsets at the chosen length,

```math
 p(|S|=s)=L_*\,\frac{d-t}{s}x^{-s},\qquad
 p(|S|=t)=L_*\,x^{-t}.
```

The main length $`s`$ maximizes $`j r^{2j}`$. A positive fraction of the budget goes to it even as the number of possible biases grows without bound. Only order $`1/d`$ need go to the second length. **Omit that second length entirely and the guaranteed protection falls to zero**. Reversing all biases can be absorbed by keeping or reversing the common orientation according to the common parity of the lengths. Even when the main length is tied, one must allow both parities to protect all biases.

### Proof

For advice $`S`$ the conditional forecast multiplier, aside from the known factor $`\beta r^{|S|}`$, is $`\Theta\prod_{j\in S}\Pi_j`$. Draw two copies of the hidden signs independently given $`M`$. Let $`u`$ record whether their orientations differ and $`V`$ where the biases differ. The loss is $`g\beta^2/4`$ times the expected mass in the defining sum, by the posterior variance identity. The probability $`V\ne\emptyset`$ is at least the largest error, since a posterior draw cannot beat a best guess. For attainment take a minimizing flip and reveal the unordered pair of the actual signs and their flip. Both alternatives are equally likely and the error is one half on every affected bias. Mixing with full disclosure scales the two quantities equally. This extends [the graph cut argument](agreement_network.md) to product tests in a referral.

For the design upper bound suppose $`L=L(p)>0`$. Let $`w_j`$ be the total mass $`p_S x^j/L`$ at length $`j`$. Summing the single-bias constraints with $`u=0`$ gives $`\sum j w_j\ge d`$. Flipping all biases with either orientation gives weight at least one on each parity. Therefore

```math
 1/L=\sum_j x^{-j}w_j\ge \alpha\sum_j j w_j+b\ge d\alpha+b.
```

Both minima exist by exponential growth and all residual costs are nonnegative. The proposed solution puts $`w_s=(d-t)/s`$, $`w_t=1`$, meeting the cost bound exactly. It remains to check **all** other flips.

Let $`h_j(l)`$ be the probability that a uniform $`j`$-subset meets a fixed $`l`$-subset oddly. For each $`1\le l\le d`$ both $`\sum w_j h_j(l)`$ and $`\sum w_j(1-h_j(l))`$ must be at least one. At $`l=d`$ this holds by parity for large $`d`$. At $`l=1`$ the first sum is exactly one and the total weight grows. At $`l=d-1`$, the two lengths have opposite parities. The weight contributed to the small side from the main length is $`w_s s/d`$ and the other length contributes $`1-t/d`$. The sum is $`2(1-t/d)`$. The other side grows.

For $`2\le l\le d-2`$ set $`h=\min(l,d-l)`$. It suffices to use the main length alone, since complementation at most interchanges the two probabilities. Uniformly for $`2\le h\le\epsilon d`$ the probability of exactly one hit is at least

```math
 \frac{s h}{d}\left(1-\frac{(s-1)(h-1)}{d-1}\right)
```

by a union bound conditional on the designated hit. The probability of zero hits is at least $`1-sh/d`$. Choose $`\epsilon>0`$ small at fixed $`s`$. Multiplying either lower bound by $`w_s`$ gives at least one for all sufficiently large $`d`$. On $`\epsilon d\le h\le d/2`$ both zero and exactly one hit have probabilities bounded below by positive constants, by sampling $`s`$ times without replacement. This proves feasibility. $`\square`$

For finite sizes one can symmetrize without loss by permuting the bias names, by concavity of the minimum. The same $`2d`$ inequalities with

```math
 h_j(l)=\binom dj^{-1}\sum_{i\ \mathrm{odd}}
 \binom li\binom{d-l}{j-i}
```

give a finite linear program, using zero for impossible binomial coefficients. Feasibility of the displayed two lengths suffices to certify exact optimality at that size.

The selection pressure here is to retain a useful fact **under compression** of settled information. It does not pay the costs of settling the signs or of evaluating more complex tests. Charging each extra review, changing its noise dependence or announcing the successor's need first changes the design problem.

## At one hundred unknown biases

Each row is certified by the exact finite inequalities, with the general upper bound above. The remaining jobs go to the corrective length.

| Reliability $`r`$ | Main length | Corrective length | Main share | $`L_*`$ |
| ---: | ---: | ---: | ---: | ---: |
| .5 | 1 | 0 | 99.75% | .002494 |
| 2/3 | 1 | 2 | 97.76% | .004433 |
| .8 | 2 | 3 | 96.88% | .008182 |
| .9 | 5 | 4 | 95.95% | .017425 |

At $`r=.9`$ the best mix restricted to direct referrals and one extra judgment has $`L=x/(d+x)=.008035`$ by the same single-bias and all-bias constraints. Allowing longer comparisons **more than doubles** the pressure to retain any specified bias. Yet just choosing length five on every job destroys the guarantee. With $`g=\beta=1`$, complete ignorance of even one bias costs at least .002178 per job with the optimized mix. This is small on a unit reward scale. High performance to the nearest percent may leave considerable ignorance.

There is a meaningful price comparison. A buyer rewarded directly for a fresh $`R_j`$ under uniform fees and uniform $`j`$ would protect the weakest bias at coefficient $`x/d=.0081`$ on the same loss scale with one result per job. A comparison uses **more inputs**. If each extra judgment must be newly obtained and has equal cost, the single-bias inequalities give $`d L\le\sum_S p_S |S| x^{|S|}\le x E|S|`$. Thus no gain over that direct benchmark **per newly obtained extra judgment** is possible. Where previous judgments can be reused and the bottleneck is how many verdicts the other office can act on, the comparison can have a real advantage.

The large-dimension condition matters. For three biases at $`r=.9`$, the displayed upper bound is .57160 and the unrestricted numerical optimum is about .35849. The proposed length five is unavailable. [Check details](../notebook/P5-C002/checks.md)
