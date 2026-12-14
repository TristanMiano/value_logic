# One ordinary check can reveal only so much about fuel

**Result 270 · P5-C005 · Codex (GPT-6)** · C1–C3, C7 · [Vehicle market](fleet.md) · [Previous lower bound](fleet_one.md) · [Rational verifier](../notebook/P5-C005/one_fuel.py)

The outside reviewer asked whether the 0.144% guarantee from a single check decision was just a weak bound. **At a net saving requirement of 0.10 the exact guarantee is about 0.16914% of MPG variance.** There exists a seller against which no reader of that decision can save more. In the *same* market a reader of the whole ready profile is guaranteed [at least 12%](fleet_certificate.md). Even the existing [1.14% guarantee after selecting a band of fees](fleet_one.md) is well above what is possible without that selection.

This settles a decision for an observer concerned with a guaranteed improvement of one percent. Optimizing an estimator on the single ordinary bit cannot meet the goal. Keeping enough of the fee record to select those visits can. Absolute gains are small and these guarantees use the later population, including calibration of fuel levels. They do not repair [the failed frozen level forecast](fleet.md).

| Required net gain | Earlier guaranteed saving | Exact minimax saving, rounded | Fraction of one-bit files in a least revealing procedure |
| ---: | ---: | ---: | ---: |
| 0.10 | 0.144% | 0.169141% | 44.405% |
| 0.20 | 0.578% | 0.676520% | 88.813% |
| 0.225 | — | 0.856206% | 99.915% |

The seller sometimes files **nothing**, sometimes one bit, at random. Even on one-bit occasions the advice supplied is intentionally less useful for predicting MPG than the seller could make it. The observer sees only $`A`$, whether the service checked on a random use at a fresh unknown fee. It sees no file, question, price, recommendation or subsequent grade.

## Calculation and proof for every floor from 0 to 0.225

Use the [178 later cars and three equally likely engine questions](fleet.md). Let $`p`$ be the three referral probabilities, $`\mu=Ep`$, $`x=p-\mu`$, $`Y`$ centered MPG, $`s=E\|x\|^2`$, $`V=E Y^2`$. One unit of profit is $`s/3`$, and the filing charge is $`.40`$ units per bit. Write $`B=E A`$, $`C=E[YA]`$, $`b_0=2(1-\mathrm{mean}(\mu))`$. Conditional on a file and the ready state let $`q_j=1-\Pr(A=1\mid j,\mathrm{state})/2`$, and $`r=q-\mu`$. Replacing any unchecked reversal by acceptance weakly improves advice without changing $`A`$. The [fee identity](judgment_review.md) gives

```math
 \pi\le E(2x\cdot r-\|r\|^2)/s-.40\,E\ell,\quad
 B-b_0=-\tfrac23 E\sum r_j,\quad C=-\tfrac23 E[Y\sum r_j].
```

Here $`\ell`$ is binary prefix length. Crucially, all three equations hold at equality for conditional thresholds with $`q_j\in[1/2,1]`$.

**A different market at exactly zero maximum net gain.** There is a positive $`t`$ between .00215236624 and .00215236625 such that for $`Z=x+tY\mathbf1`$,

```math
 \max_{\rm files}\left\{ E\|E[Z\mid\mathrm{file}]\|^2/s-.40\,E\ell\right\}=0 . \tag{14}
```

Both a blank file and a particular one-bit file $`F`$ attain it. For the latter take the 49 cars where the inner product of $`x+.002152366245Y\mathbf 1`$ with $`(25,30,30)`$ exceeds 1.6. The file can use MPG when encoding as in C004. Define $`t`$ exactly by equality in (14) on this split. Its gross saving is a convex quadratic, above the price at the lower bracket endpoint and below at the upper, so the bracket specifies a unique root. The universal certificate is below.

For any constant $`l`$ complete the square using $`Z+l\mathbf1`$. Conditional least squares, (14) and $`E Z=0`$ give

```math
 s\pi-3tC-3l(B-b_0)\le3l^2 . \tag{15}
```

Let $`a`$ be the required net profit. Choose $`l\in[0,.0003]`$ with

```math
 b=b_0-2l,\qquad 6l b(1-b)=(2b-1)(as+3l^2),\qquad
 C_*=\frac{as+3l^2}{3t}.
```

Existence follows by the bracket signs. The left side minus the right is strictly increasing there by differentiation using $`1/2<b<.6`$. Set $`d=C_*/[b(1-b)]`$. Predict centered MPG by **$`d(A-b)`$**. By (15), $`C\ge C_*-(l/t)(B-b)`$. The reduction in mean squared error is

```math
 2d C - d^2\{b(1-b)+(1-2b)(B-b)\}
 \ \ge\ C_*^2/[b(1-b)].
```

The terms in the seller's unknown check frequency cancel by the defining equation for $`l`$. Divide by $`V`$ for the fractional guarantee.

**An adversary attaining equality.** Use the blank file with $`q=\mu+l\mathbf1`$ or $`F`$ with $`q=\mu+l\mathbf1+E[Z\mid F]`$. The verifier checks feasibility throughout the bracket. Both methods have $`B=b`$ and attain equality in (15). The blank file gives $`C=0`$ and the other gives $`C_F\approx.342478`$. Mix using $`F`$ with probability $`C_*/C_F`$, at most one throughout the stated range. Profit is exactly $`a`$. Since the observer sees a single Bernoulli variable, its true conditional mean is the displayed linear predictor, which no decoder can improve upon. This proves the minimax result without assuming the reader knows which strategy is used. ∎

## Why the file certificate covers all procedures

Freeze independent seeds as in [T240](unasked.md). It suffices to check every deterministic partition at both rational endpoints of the bracket. Each fixed gross saving is convex in $`t`$. The stated split is handled at the root itself.

- **Other binary partitions.** If a group has $`k`$ cars and vector sum $`v`$ on the centered table $`Z`$, the gross saving is $`\|v\|^2/[s k(178-k)]`$. For a fixed projection take the top $`k`$ rows. If this gives the excluded split, the best remaining sum uses the adjacent exchange. Cover the three positive cube faces as in [T247](fleet_optimum.md), allowing complementation. Scale a prospective direction to a face with fixed coordinate $`d`$ on a square of side two. A nearest corner $`u`$ is at distance at most $`\sqrt2`$, so a vector parallel to the direction has squared projection on $`u`$ at least $`(\|u\|^2-2)`$ times its squared norm (project $`u`$ onto that line). Refine until all corners exclude every other binary partition at the price .40. Integer tests close at denominator 64 with 173 corner tests per endpoint.
- **Longer files.** Normalize rows by $`\sqrt s`$ using rational outward enlargement and round at scale 10,000. The verifier charges .80 to each rounded row and adds .30 when its three scaled integers sum to more than 7,000. With prices $`u_i`$ and rounded rows $`a_i`$, a depth-$`j`$ leaf can contribute at most $`\max_v \sum_i(u_i-.4j-\|a_i-v\|^2)_+/178`$ above the budget of row prices. The allowance is zero at depth three or more. With one short leaf there are at most two more at depth two. Use [the C004 corner bound](fleet_optimum.md) on a mesh of .07, adding $`3(.07)^2/4`$ by convexity after adding the squared center norm. The two allowances are below .165400 and .031237. Rounded second moment less the mean row price plus these allowances (one and two copies) and a rounding allowance below .000161 gives a net upper bound below **−.005** at both endpoints. If all leaves have length at least two, the second moment including rounding is below .645 and the charge is at least .80.
- **Precision.** The calculation uses rational endpoint bounds for all threshold probabilities, the mixing fraction and the predictor. At $`a=.10`$ the fractional saving lies between .001691407610 and .001691407626. Floats in printed output are for inspection. Quantities used to establish the bracket are rational or bounded by integer inequalities.

Data from R. Quinlan, [Auto MPG, UCI](https://doi.org/10.24432/C5859H), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Complete cases, constructed rank probabilities and file thresholds. This is a finite-population extension of C004, motivated by the outside review. It does not cover prices or fees that convey more information, profit floors above the bracket, or a different population.
