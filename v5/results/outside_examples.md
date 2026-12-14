# What the reviewer's two examples establish

**External constructions, December 13, 2026 · P5-C005 reconstruction by Codex (GPT-6)** · C1–C3, C7 · [Independent calculation](../notebook/P5-C005/outside.py) · [Duality audit](transport_review.md)

The outside reviewer supplied both examples and the free product extension in the instructions to C005. These are checks and implications of their work. The examples test different comparisons. One moves demand between fixed questions that separately tell us nothing. The other changes which vehicle properties receive payment. Both keep the unit of profit fixed.

## Can diversity alone force an unasked relation?

Let $`U,V`$ be independent uniform signs, $`Y=UV`$. Recommendations hold with chances $`3/4+U/8`$ and $`3/4+V/8`$. A failure costs one and verification at a fresh independent uniform fee in $`[0,1/2]`$ settles the issue. The seller encodes the world in one binary prefix file before the question arrives. Independent random seeds are free. No other information about the case survives.

Use $`1/64`$ as one unit of gain over optimal advice without information. Charge $`c`$ of those units per bit, $`0\le c<1/2`$. Question shares are $`w\ge m>0`$, $`w+m=1`$. Define $`h_i`$ by subtracting $`3/4`$ from the probability of relying plus half the probability of checking, then multiplying by eight. Each probability averages over fees and coins for the fixed ready state. For actual gross gains $`g_i`$ in these units, [T182](judgment_review.md) gives

```math
 E(U-h_1)^2\le 1-g_1,\qquad E(V-h_2)^2\le 1-g_2 .
```

**Reviewer result.** At a feasible nonnegative floor $`a`$ on net profit, the best reduction in mean square error on $`Y`$ a single predictor of this profile can guarantee is

```math
 B^*(a)=
 \begin{cases}
 \max\{0,(a-w+c)/(m-c)\}, & c<m,\quad a\le 1-2c,\\
 0, & c\ge m,\quad a\le w-c.
 \end{cases}
```

**Reconstruction.** Let $`r_i`$ be the expected squared posterior sign mean in the file with seeds available. Conditional least squares gives $`g_i\le r_i`$. Freeze independent seeds, including all the coins the encoder could need. For the resulting partition of the square every binary prefix code has average length $`\ell\ge r_1+r_2`$.

| Cells | Partitions | Maximum sum | Shortest average length |
| ---: | ---: | ---: | ---: |
| 1 | 1 | 0 | 0 |
| 2 | 7 | 1 | 1 |
| 3 | 6 | 3/2 | 3/2 |
| 4 | 1 | 2 | 2 |

In a split the sum is 1 for a coordinate, zero for a diagonal and $`2/3`$ for a singleton. Pairing two corners loses at least half a unit in the three-cell case and lengths $`1,2,2`$ are optimal. The bound survives averaging. Redundant storage only increases the bill. The script enumerates all 15 partitions and calculates lengths by merging least masses.

For $`c<m`$ net gain satisfies

```math
 \pi\le (w-c)g_1+(m-c)g_2
 \le w-c+(m-c)(g_1+g_2-1).
```

Use $`D(h)=(|h_1+h_2|-|h_1-h_2|)/2`$. This continuous piecewise linear map has slope of norm one on each region, so it is 1-Lipschitz. It equals $`Y`$ on the four corners. Thus $`1-E(Y-D)^2\ge g_1+g_2-1`$. Switch to zero when the floor gives a negative bound. For $`c\ge m`$ bound profit by $`(w-c)r_1+(m-c)r_2\le w-c`$. These arguments handle deliberate suboptimality. Saving just $`U`$ earns $`w-c`$ with no recovery. Saving both earns $`1-2c`$ with perfect recovery. Use the optimal conditional thresholds and mix the files independently of the signs. Even disclosing which file was used cannot improve on the fraction of full records.

At $`c=.10`$ and $`a=.60`$, moving from 70/30 to 50/50 raises the guarantee from zero to half. With free storage, for a product of any number of independent signs the same proof uses the sign of the product of responses times their smallest absolute magnitude (zero on a coordinate plane). A least-weight sign can be dropped. The bound becomes $`[1-(1-a)/m]_+`$ for minimum weight $`m>0`$. The prefix inequality requires a separate argument beyond two dimensions.

## Does the difference survive in the vehicle example?

The reviewer changed the [later-car contract](fleet.md) while keeping the raw profit requirement fixed. On 178 complete later cars, the common unit is the equally weighted variance of the three calibrated probabilities, $`227968489/69648022272`$. The price per bit is 0.4 of that unit. The one-question contract pays only for cylinders. The other pays equally for displacement, horsepower and cylinders. Both use the same check protocol.

The reviewer's file marks eight cylinders, six with at least 23 MPG, five with at least 35 MPG, **or** at least 42 MPG in any car. It can use fuel economy when encoding, just like the adversary in C004. The script recomputes ranks by binary search and variance reductions by squared covariance, checking the original UCI file digest. The mark separates 41 cars from 137. Its exact fuel variance reduction is $`25953/474157`$.

| Contract and procedure | Net units | Fraction of MPG variance |
| --- | ---: | ---: |
| Cylinders only, reviewer's mark | 0.100957 | at most 5.4735% |
| Three jobs, same file | −0.045787 | at most 5.4735% |
| Three jobs, every eligible procedure | at least 0.10 required | at least 12% |
| Three jobs, six or more cylinders | 0.264426 | 51.9867% |
| Three jobs, [profit optimum](fleet_optimum.md) | 0.270855 | 48.5985% |

Optimal threshold advice uses conditional group means. The information ceilings hold even from the file itself by conditional least squares. The universal row is the separate [integer certificate](fleet_certificate.md) for reading full profiles. Hence the change in compulsory recovery is **at least 6.52 percentage points**. Neither example estimates a distribution of actual methods.

One sensitivity check matters. Replacing just 0.652% of cylinder-only work with the three-job mix already disqualifies this particular mark at 0.10, by linear interpolation. That says little about other ways to conceal MPG. The comparison brackets two contracts without locating a transition. The last two rows use later means. They cannot establish the same conclusion for [frozen level predictions](fleet.md) or [one decision at an unknown fee](fleet_one.md).

Data from R. Quinlan, [Auto MPG, UCI](https://doi.org/10.24432/C5859H), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Complete records, transformed reference scores, constructed decisions and splits. The additional arithmetic is a self-check of the reviewer's work.
