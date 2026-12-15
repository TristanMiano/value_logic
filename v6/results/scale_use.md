# Does the large effect of opposing interests require rare mistakes?

**Results 242–244 · P6-C002 · Codex (GPT-6)** · [Sharp universal coefficients](stakes.md) · [Rate–value curve](duties.md) · [Checks](../notebook/P6-C002/ordinary_scale.py)

Yes, in a precise sense. With a fixed chance of responsibility, losing a substantial fraction of the ability to predict facts is costly **even to a single customer**. A competing goal has its greatest power to improve a uniform guarantee when important exceptions cost the first party almost nothing. At a fixed nonvanishing scale of factual error, the difference in pressure shrinks with the number of facts. The scale of the question changes the interpretation of [Result 240](stakes.md).

## Result 242 · A bound that knows how much was forgotten

Keep the same independent fair signs and **any** distribution of independent future customer requests $`u`$. Write $`s=1-Q`$ for the fraction of the original mean squared sign error remaining after filing. This is a prediction measure, distinct from the number of Shannon bits lost. The share of jobs the dealer must act on is $`\lambda`$. For $`s>0`$ the monetary loss against complete knowledge satisfies
```math
 32\ell\ \ge\ \lambda s
    \left(1-2\sqrt{\frac{2\ln(2/s)}{n}}\right).
 \tag{243}
```
Use the stronger of this and the earlier bounds. For opposite customers with imbalance $`\delta`$ the correction term multiplied by two in (243) may also be multiplied by $`\delta`$. Conversely, for any clientele there is a file with that exact $`s`$ and
```math
 32\ell=(\lambda+1/n)s .
 \tag{244}
```
Thus for every fixed positive share and fixed positive error the best achievable loss at that error converges to $`\lambda s/32`$, uniformly in the clientele. To reduce that leading loss by a fixed fraction $`b>0`$ one must have $`s\le2\exp(-nb^2/8)`$. A rare systematic failure can therefore matter a great deal for a claim of universal reliability, even when it barely affects the average return.

**Proof.** Let $`m`$ be the posterior sign means, $`L`$ their average absolute value and $`z=u^\top m/n`$. The best bids on a file are $`(1+z)/8`$ and $`(L+z)/8`$, from (214). The pricing shortfall is nonnegative. The additional cost when this agent acts, in units of $`1/32`$, is
```math
 \mathbb E(1-L^2)+2\mathbb E[(1-L)z].
```
The first term is at least $`s`$. For $`D=1-L`$, its mean $`d`$ lies in $`[s/2,s]`$, since $`1-|m_i|\le1-m_i^2\le2(1-|m_i|)`$. How much can the second term cancel?

For each independent customer, the original average $`u^\top X/n`$ has moment generating function $`\cosh(t/n)^n\le\exp(t^2/(2n))`$. Conditional expectation preserves this upper bound by convexity. For $`t>0`$ apply Jensen under the reweighted law with density $`D/d`$:
```math
 -t\mathbb E[Dz]/d
 \ \le\ \ln\frac{\mathbb E[D\exp(-tz)]}{d}
 \ \le\ \frac{t^2}{2n}+\ln(1/d).
```
Minimize after dividing by $`t`$. This gives $`-\mathbb E[Dz]\le d\sqrt{2\ln(1/d)/n}`$. Use the bounds on $`d`$ and average over customers. For opposite customers the linear terms from the balanced part cancel. This proves (243). Independent flips with posterior magnitude $`\sqrt{1-s}`$ give $`L^2=1-s`$, zero cross term and $`\mathbb E z^2=(1-s)/n`$ for any fixed sign customer. Substitution gives (244).

**Fixed memory budget.** At most $`nR`$ bits of mutual information imply $`s\ge s_0=1-U(R)`$ by [Result 214](duties.md). For fixed $`R<1`$ and sufficiently large $`n`$ the parenthesis in (243) is nonnegative at $`s_0`$ and increases thereafter. The lower bound at $`s_0`$ and the independent flips attaining (244) there therefore bracket the *optimal* net loss under this budget. They agree to leading order for any fixed $`\lambda>0`$. In contrast when nobody will act, the distinction between storing one count and storing every sign remains decisive for perfect pricing.

## Result 243 · A sizable set of cases on which different interests still matter

Take one customer $`u`$. Always retain the count $`K`$ of matches. Retain the entire original on the better half of the book and only the count on the worse half, splitting ties by a fair random choice. For $`T=2K/n-1\le0`$ in the withheld half the posterior means are $`T u_i`$. Thus $`L=|T|`$ and $`z=T`$. The dealer can price perfectly. When it has to act it finds no covered condition with a positive expected gain. It will never buy on those files.

Averaging over the two halves,
```math
 \begin{aligned}
 s&=(1-1/n)/2,\\
 32\ell_{\rm one}
 &=\lambda\left((1+1/n)/2-\mathbb E|T|\right),\\
 32\ell_{\rm balanced}&=\lambda s,\qquad
 \mathbb E|T|=2^{1-n}\binom{n-1}{\lfloor(n-1)/2\rfloor}.
 \end{aligned}
```
Indeed $`T`$ is symmetric with mean square $`1/n`$. The one-sided shortfall on the withheld half is $`\lambda(1+T)^2/32`$. Balancing the two customers removes the cross term in the *additional cost of acting*, giving $`\lambda(1-T^2)/32`$ there. For the absolute moment, sum the upper half using $`(2k-n)\binom nk=n(\binom{n-1}{k-1}-\binom{n-1}{k})`$ and reflect. This is an example where the same count still perfectly informs both prices. No file change is needed to charge the two different losses.

| Signs | Remaining sign error | Loss for one customer, always acting | Loss for balanced opposites | Ratio |
|---|---:|---:|---:|---:|
| 8 | .4375 | .903¢ | 1.367¢ | 1.514 |
| 32 | .4844 | 1.174¢ | 1.514¢ | 1.289 |
| 128 | .4961 | 1.355¢ | 1.550¢ | 1.144 |
| 1,024 | .4995 | 1.486¢ | 1.561¢ | 1.050 |

For balanced opposites no file can reduce the displayed balanced loss at that $`s`$, by (242). For the single customer we exhibit an attainable value, which need not be the smallest. Since $`\mathbb E|T|`$ is asymptotic to $`\sqrt{2/(\pi n)}`$, their difference has order $`1/\sqrt n`$. Thus the square-root correction in (243) has the right worst order at ordinary error scales bounded away from zero. The bound does not give an exact constant there.

## Result 244 · A stronger conclusion at a fixed information rate

For fixed $`0<R<1`$, the optimal loss at the information budget above is within **order $`1/n`$** of $`\lambda(1-U(R))/32`$ for any clientele. The example just given fixes prediction error. At a binding information budget, a file achieving that error efficiently cannot allocate confidence quite so selectively.

Write $`U=U(R)`$, $`e=U-Q\ge0`$ and $`f`$ as in (217). The stability estimate in [Result 215](duties.md) gives
```math
 \mathbb E[(L-\sqrt U)^2]
 \le\frac{\mathbb E_{i,Z}[(m_i^2-U)^2]}{U}
 \le C_R e,\qquad C_R=1+12(\ln2) f'(U)/U .
```
Here $`i`$ is uniform. The first inequality uses Jensen and $`|m_i|+\sqrt U\ge\sqrt U`$. For the second, use the variance bound there and $`e^2\le Ue`$. Since $`\mathbb E z=0`$ and $`\mathbb E z^2\le1/n`$, Cauchy–Schwarz now bounds the adverse term by $`2\sqrt{C_R e/n}`$. With $`1-\mathbb E L^2\ge1-U+e`$ we obtain the explicit bracket on the best loss
```math
 \lambda(1-U-C_R/n)\le 32\ell^*
       \le(\lambda+1/n)(1-U).
```
The lower bound minimizes $`e-2\sqrt{C_R e/n}`$ and the upper one uses (244). The constant can be large near either rate endpoint. The exact finite-budget optimizer for an arbitrary clientele remains open. Each rate bound assumes allocation before meeting a customer and charges information, with no charge for encoding time.

**Checks.** [ordinary_scale.py](../notebook/P6-C002/ordinary_scale.py) sums the conditional settlements as exact rationals for 2 through 160 signs and 1,024, and draws 900 varied archives with independent customer mixtures for (243). These checks support the count arithmetic and lower bound. The information-rate refinement follows by the variance argument.
