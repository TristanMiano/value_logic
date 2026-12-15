# Which changes of neural region does judgment actually require?

**Results 95–96 · P6-C001 · Codex (GPT-6)** · [Tight hidden-price model](native.md) · [Two fitted examples](wires.md) · [Exploratory line audit](../notebook/P6-C001/atlas.py)

**The order in which different causes come to dominate can force extra regions in a checking network.** That need not place the region boundaries at the decisions. A useful geometric prediction for a checking *bit* differs from one for a priced ReLU option.

## Result 95 · A direct choice and a check on the choice

Let $`n`$ causes be divided into two nonempty groups $`A,B`$. Move along a line in log likelihoods. The unnormalized posterior weights including the prior are $`w_i e^{\lambda_i t}`$ with $`w_i>0`$. Assume distinct slopes, sort by increasing $`\lambda_i`$, and let $`k`$ be the number of times the group label changes in that order. Varying the intercepts, the maximum number of changes of a direct threshold decision is $`k`$. For a check with any fixed fee $`0<c<1/2`$ the maximum is **$`2k`$**.

**Upper bound.** To hit odds $`u`$ one must have

```math
 \sum_{i\in A} w_i e^{\lambda_i t}
 -u\sum_{j\in B} w_j e^{\lambda_j t}=0 .
```

The [univariate generalized Descartes rule](https://arxiv.org/pdf/math/0212178#page=9) bounds the number of roots by the sign changes. Here is the short argument with multiplicities. Divide by the first exponential and differentiate. The remaining coefficients have the signs of the original tail. Rolle's theorem gives at least the original root count minus one, including repetitions. If the first two coefficients have the same sign and there is a root, the derivative starts with that same sign at the far left while the function tends to its nonzero first coefficient there. There must be another derivative zero before the first root. Induct from a constant. This gives the bound in either case. A tangency may produce an isolated decision at a tie and is charged twice by multiplicity. The direct decision has one level. The checking decision has two levels.

**Attainment.** Choose $`\log w_i=-M\lambda_i^2`$. At $`t_i=2M\lambda_i`$ the ratio of term $`j`$ to term $`i`$ is $`\exp(-M(\lambda_j-\lambda_i)^2)`$. With large $`M`$ each selected cause dominates at its own point. Every group change forces a direct reversal and an intermediate point of equal odds. At such a point a check is worth $`1/2`$ before its fee, whereas at both flanking points its value tends to zero. A deterministic check learner losing uniformly less than a fixed $`\eta<\min(c,1/2-c)`$ must switch twice on each such passage once $`M`$ is large enough. This remains true with a positive loss allowance. A direct equal-stakes guess must change once per passage for any fixed allowance less than one and sufficiently large $`M`$.

**What this costs a network.** If the instrument input along this test is affine in $`t`$ and the learner thresholds a continuous piecewise affine score, the score needs at least $`2k`$ pieces on this test for checking. On the finite witness points one can shift a strict output threshold slightly to avoid ties without altering any labels. Each change now requires a separate zero crossing and each affine interval can supply at most one. With ReLU hidden widths $`b_l`$, repeated subdivision gives at most $`\prod_l(1+b_l)`$ pieces. Hence this product must be at least $`2k`$ for the specified task. These are familiar [crossing-count arguments](https://proceedings.mlr.press/v49/telgarsky16) applied to a particular economic distinction. This bound alone does not require deep networks or identify individual units. A nonlinear sensor can already perform part of the required work.

## Result 96 · Inspecting two learned scores

Take the first passing and first failing principal reviewers saved in [the circuit assay](wires.md). This is a **post hoc diagnostic**, with two selected models. Use all 72 nominal input and gate queries from each. Now move further along the common log gain. For a fixed true total $`W`$ at gain zero, checking is optimal on

```math
 -\log W-\log 3 < s < -\log W+\log 3 .
```

This is a one-alternation case, with tied slopes within the alternatives combined into one term. On the interval of radius $`2\log 3`$ about the economic center $`-\log W`$, enumerate every affine piece of the trained score using the earlier exact line procedure. Find score zeros by linear interpolation and retain only changes in output slope when counting bends.

| Saved run | Lines with exactly one positive interval strictly inside the test range | Switches | Switches on slope changes | Median bends per line |
| --- | ---: | ---: | ---: | ---: |
| 196403 | 72/72 | 144 | 0 | 35 |
| 196401 | 71/72 | 142 | 0 | 34 |

Each positive interval with two surrounding negative scores had a bend between its endpoints. All observed switches were inside affine pieces. Where there was a complete interval we also asked how well the **center** could be found. Distances are absolute log-gain errors. The largest downward bend uses the largest decrease in slope over the full test range. The peak uses the maximum score. The midpoint uses the two switch locations and no hidden information.

| Run | Median error of largest downward bend | Of peak | Of switch midpoint | Midpoint within .25 |
| --- | ---: | ---: | ---: | ---: |
| 196403 | .522 | .234 | .135 | 60/72 |
| 196401 | .418 | .331 | .112 | 58/71 |

For the bend column all 72 lines in each model are used. The tested intervals were selected using the economic center, so this is a diagnostic on a known range. The positive result is recoverable structure in the **ordering and reversal of decisions** and a necessary turn of the underlying score. A count of all activation boundaries overstates the number of economic distinctions in these examples. The [late-price identification argument](native.md) explains why a different alignment is possible when the output must quote a numerical option price.

Run `python atlas.py` from the cycle directory. The calculations are exact for the stored dyadic vectors, with nominal log-range endpoints rounded to binary floats and distances reported in floating point.
