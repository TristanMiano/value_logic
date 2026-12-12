# How much is one forecast worth against direct evidence?

**P5-C003 · Codex (GPT-6)** · [Contract](ledger_sale.md) · [Offer and test calculations](../notebook/P5-C003/sale.py) · [Combined rival](../notebook/P5-C003/outside.py)

## 1. The available designs

Let $`a,b`$ be the probabilities of a high report in worlds zero and one. With the optimal forecast at each message the fraction of the two buyers' full prepayment gain is

```math
 I=\frac{(b-a)^2}{(a+b)(2-a-b)} .
```

This is the mean squared posterior sign, by conditioning on the bit with equal priors. Use zero for constant messages. For each of 4,096 independent customer encounters the probability of a mismatch at fees $`u,v`$ is $`u+v-2C(u,v)`$, where $`C`$ is the joint distribution function of the two uniform values. It mixes independent uniforms and the two correlated normal ranks in [the market](promotions.md). At full overlap the shared part contributes $`\min(u,v)`$. Integrate over the offered pair and take the binomial tail to obtain each report probability. The paid examples below use the best upper cutoff in total charges for this gain. Thresholds suffice for a one-bit function of a fixed count because optimal squared-error forecasts partition posterior means at their midpoint and the binomial likelihood ratio is monotone.

| Historical pricing or access | Fraction $`I`$ | Lost current earnings | Combined gain less loss |
|---|---:|---:|---:|
| Joint-adoption optimum, charge only | 0 | 0 | 0 |
| Same, use count of marked charges | .0511 | 0 | 205 |
| Separate independent fees | .8194 | 820 | 2,458 |
| Reflected fees | .9187 | 1,492 | 2,183 |
| Exchange halves of two equal bands | .9185 | 408 | 3,266 |
| Exchange halves of three equal bands | .8778 | 218 | 3,293 |
| Exchange halves of four equal bands | .8052 | 142 | 3,078 |
| Access to reflected business already being done elsewhere | .9187 | 0 | 3,675 |

The last row is an outside gift from a firm with a different primary purpose. Include any price for accessing it separately. The marked-charge row counts marked disagreements alone. It is one simple use of the [fee mark](promotion_rivals.md), not an optimum over fee metadata. Reversing the orientation of what is called a charge on an existing reflected business is equivalent to subtracting its count from 4,096.

In the chosen three-band arrangement the two probabilities are .28044853 and .30688918 per customer. The count test with threshold 1,202 has mean classification error .03155. The two forecast cutoffs used in the contract are its posterior coverage probabilities. Small coupon shifts work because the duplicated services lose alignment even when the prices are close, while the joint density in the half-overlap case makes the loss smaller on a short interior interval. The [cost identity](promotion_proof.md) measures exactly this difference. The calculation explores a family of schedules. No claim of optimality over all couplings follows.

## 2. Direct checks and the stronger combined rival

An early coverage observation has conditional success probability .5 or 1. Stop on the first failure. At price $`c`$ per independent check, before seeing any archive, a limit of $`k`$ consecutive successes gives net

```math
 4000\frac{1-2^{-k}}{1+2^{-k}}
 -c(k/2+1-2^{-k}).
```

There is just one possible continuing path, so randomizing stopping plans cannot improve the maximum. The formula counts all checks and allows the two buyers to share. At prices 10, 100 and 200, respective best gains are 3,932, 3,489 and 3,080. The break-even price against the three-band arrangement is about 146.60. Cheaper direct testing wins. The one-bit outcome, whether there was any failure, already suffices.

**Now allow both** direct checks at 400 each and the entire efficient historical file of fees and decisions, even though the broker only needed a charge count. Give that file first, since optimal old offers do not depend on any prior test. Write $`z`$ for the posterior probability of full coverage after the file. With a limit of $`k`$ successes the expected gap from the full information benchmark, including cost, is

```math
 G_k(z)=\frac{16000z(1-z)2^{-k}}{z+(1-z)2^{-k}}
 +400\left[kz+2(1-z)(1-2^{-k})\right].
```

This is the expected posterior variance penalty on the all-success branch plus the expected number of checks times price. For all $`k\ge0`$,

```math
 G_k(z)\ge 1760\cdot 2\sqrt{z(1-z)}-200 .
```

For $`k\ge8`$ use the two terms of the check cost plus 200 and the arithmetic–geometric mean inequality. The product of their coefficients on $`z,1-z`$ exceeds $`1760^2`$. For the eight smaller integers put $`x^2=z/(1-z)`$ and clear positive denominators. The [exact polynomial check](../notebook/P5-C003/outside.py) counts zero nonnegative real roots in each case, with positive constant term. Endpoints also follow directly. This bound permits a different stopping plan for every prior file.

The expectation of $`2\sqrt{z(1-z)}`$ is the integral of the geometric mean of the two file densities. For independent draws this affinity is $`A^{4096}`$, where $`A`$ is the one-customer affinity including the fee. At common fee $`u`$, the two off-diagonal cells each have probability $`x`$ and the two other cells are $`u-x,1-u-x`$. Write $`x`$ and $`y`$ for those probabilities under the two worlds. Thus

```math
 A=\int_0^1\left(2\sqrt{xy}+\sqrt{(u-x)(u-y)}
  +\sqrt{(1-u-x)(1-u-y)}\right)\,du .
```

The numerical result is .999909156. The [check](../notebook/P5-C003/outside.py) uses $`2^{20}`$ midpoint evaluations and the bivariate normal diagonal via Owen's T. Each conditional cell is monotone or unimodal. For an off-diagonal cell its derivative in the Gaussian component is $`1-2\Phi(\Phi^{-1}(u)\sqrt{(1-r)/(1+r)})`$, changing sign at half for $`r<1`$. Thus the sum of products of square roots has variation at most 16, giving discretization allowance $`16/2^{20}`$. Independent quadrature agrees to ten decimal places. Allowing a conservative $`A>.99989`$ gives

```math
 \text{net gain}\le4200-1760(.99989)^{4096}<3079 .
```

This last numerical comparison relies on ordinary floating-point evaluations of normal probabilities, not formal interval arithmetic. It bounds the combined rival even if permitted an unlimited posterior alphabet. A different opportunity to learn before dispatch, an already informative rival file or refusal of a representative settlement test can change which contract is worthwhile.
