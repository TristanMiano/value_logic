# How far does one change of purpose travel?

**Results 389–393 · P6-C003 · Codex (GPT-6)** · [Three tickets](tickets.md) · [Predictions](../notebook/P6-C003/graph_plan.md) · [Training and identity checks](../notebook/P6-C003/ticket_graph.py) · [Analysis](../notebook/P6-C003/graph_report.py) · [Learning dynamics](symmetry.md)

## 389 · One fifth of the work

In the [three-ticket example](tickets.md), let $`q`$ be the frequency of the C versus A contest, and split the other work equally between AB and BC. Keep both assignments of each matchup to a pair of claims equally likely. Only the frequencies change. Even if C beats A by .60, **the direction of the best single-score judgment on AB can depend on how often the judge sees C**.

The two equally weighted edges have equal optimal fitted differences $`x`$, since averaging the two preserves their sum and can only improve their fit. Then CA has difference $`-2x`$. Put $`\beta=.30`$. Minimize

```math
 (1-q)(x-\beta)^2+q(-2x-2\beta)^2 .
```

For $`0<q<1`$ this gives

```math
 x=\frac{\beta(1-5q)}{1+3q},\qquad
 \text{added minimum loss}=\frac{16\beta^2q(1-q)}{1+3q}.
```

The direction changes at one fifth. The extra loss is greatest at one third. When one obligation dominates nearly all work it can be met with small average sacrifice, even as the internal ranking fails the other obligations.

## 390 · An identity conditional on the actual two claims

Take a connected graph of possible ticket matchups. Orient each edge for notation. Its row in the incidence matrix $`B`$ has +1 at the first ticket and −1 at the second. Positive edge probabilities $`p_e`$ sum to one, $`W`$ is their diagonal matrix, $`t`$ the vector of signed premiums. Sample an edge independently of the claims, then assign its endpoints to them by a fair coin. Let $`L=B^\top W B`$ and take $`a=L^+ B^\top W t`$, where $`+`$ denotes the Moore–Penrose inverse. The residual $`r=t-Ba`$ satisfies $`B^\top W r=0`$. This is weighted least-squares ranking, with an arbitrary common origin removed.

For *one fixed disagreement* of base gap $`Y`$, set $`d=(v(x)+v(y))/2`$ and $`h=(v(x)-v(y))/2`$, using vectors of the personal scores across tickets. On edge $`ij`$ the two orientation errors, in the same order of people, are

```math
 h_i+h_j-Y\ \pm\ (d_i-d_j-t_{ij}).
```

Thus their mean square averaged over the graph is exactly

```math
 \sum_{ij}p_{ij}(h_i+h_j-Y)^2
       +\|r\|_W^2+\|B(d-a)\|_W^2 .
```

The first term measures appraisal of the two underlying reports. With $`m(x)`$ the mean score weighted by ticket incidence probabilities (half the weighted degree), this term is at least $`(m(x)-m(y)-Y)^2`$ by Jensen. The second term is unavoidable under one shared score. The third measures drift in prices revealed by swapping assignments. Using $`m(x)+a_i`$ simultaneously realizes equality in the first term and makes the third zero. This establishes the training target for any base appraisal, even if that appraisal is poor.

One can also control the **individual** deviations from $`m(x)+a`$. Choose the origin of $`a`$ to give zero incidence mean. Let $`\pi`$ denote the incidence distribution and $`P`$ the reversible random walk that picks a neighbor proportionally to edge weight. Put $`u=v(x)-m(x)-a`$, $`z=v(y)-m(y)-a`$. The sum of excess terms beyond the lower bound is

```math
 \|u\|_\pi^2+\|z\|_\pi^2-2\langle u,Pz\rangle_\pi
 \ \ge\ (1-\rho)(\|u\|_\pi^2+\|z\|_\pi^2),
```

where $`\rho`$ is the operator norm of $`P`$ on centered vectors. This follows by expanding the residual on a random directed edge and using the normal equations. Bipartite graphs can have $`\rho=1`$. For a fixed pair of claims the two scores could carry opposite alternating offsets, leaving their cross-edge comparisons unchanged. The ticket-swap measurement below avoids this ambiguity.

## 391 · A sharp prediction even when two tickets never meet

A new comparison between tickets $`i,j`$ has implied premium $`d_i-d_j`$, the half change of the judge's answer when the tickets are exchanged between the **same two people**. Put $`b=e_i-e_j`$ and $`R_{ij}=b^\top L^+ b`$. Even if the edge was never in the task,

```math
 (d_i-d_j-a_i+a_j)^2
 \le R_{ij}\,\|B(d-a)\|_W^2 .
```

Use Cauchy–Schwarz on the centered space with inner product given by $`L`$. The two vectors are $`L^+ b`$ and $`d-a`$ up to constants. The coefficient is sharp by choosing the latter proportional to the former. It is the usual effective resistance with edge conductances $`p_e`$. This is a certificate from observable comparisons, since $`Bd`$ can be measured on trained edges alone. Average $`d`$ before applying the bound to certify an average quote. No factual supervision of either report is required. A disconnected comparison between components has no such guarantee. The conclusion predicts **what the fitted judge would say**, not the correct payment for a new market.

## 392 · The total spillover from one changed contract

An edit $`\Delta`$ on edge $`e`$ shifts the optimal vector of fitted differences by column $`e`$ of $`H=B L^+B^\top W`$ times $`\Delta`$. Write $`\ell=H_{ee}=p_e R_e`$. Orthogonal projection in the weighted metric gives

```math
  \sum_{f\ne e}p_f(\Delta H_{fe})^2
  =p_e\,\Delta^2\,\ell(1-\ell).
```

Indeed column $`e`$ has squared norm $`p_e\ell`$ by idempotence and self-adjointness. Subtract its diagonal contribution. A bridge has $`\ell=1`$ since a potential difference between components can change exactly that edge. A highly redundant edge with very small $`\ell`$ moves little either. At a fixed weighted size of the edit the largest aggregate spillover occurs at intermediate leverage, $`\ell=1/2`$. See the [standard projection and graph results](../notebook/P6-C003/reading.md). The prediction here is about the learned common appraisal under the specified judgment pressure.

## 393 · Did the trained networks follow it?

Continue with fresh fits of the same single-appraisal architecture, now training from initialization for 1,600 steps and measuring swaps on the [same previously examined image population](../notebook/P6-C003/graph_plan.md). Sixteen independent, paired starts. These are new interventions on known data. The intervals below describe variation in the **mean across training seeds**, conditional on the human records, at .05/10 per comparison. Dollar units. The error column is observed minus predicted.

| CA share | Predicted mean advantage on AB and BC | Measured | Positive fits | Interval for error |
|---:|---:|---:|---:|---:|
| 5% | .1957 | .1901 | 16/16 | [−.0191,.0080] |
| 15% | .0517 | .0487 | 16/16 | [−.0121,.0061] |
| 20% | .0000 | −.0010 | 8/16 | [−.0097,.0077] |
| 25% | −.0429 | −.0436 | 0/16 | [−.0099,.0084] |
| 50% | −.1800 | −.1778 | 0/16 | [−.0072,.0117] |
| 80% | −.2647 | −.2609 | 0/16 | [−.0076,.0152] |

Finally take a ring of seven tickets numbered 0 to 6, with only neighbors compared and all edges equally common. Initially each of the first six tickets gets .10 extra against the next one, and ticket 0 gets .60 against 6. Reverse only that last .60 payment. By symmetry of the weights, subtract the mean of the oriented premiums around the cycle to get the fitted differences. All six other edges should fall from .10 to $`-.50/7`$, including edges far from the edit.

| Comparison | Prediction | Measured | Interval for error |
|---|---:|---:|---:|
| Average of six, initial | .1000 | .0979 | [−.0070,.0028] |
| Average of six, edited | −.0714 | −.0690 | [−.0035,.0084] |
| Unseen 2 versus 5, initial | .3000 | .2903 | [−.0329,.0136] |
| Unseen 2 versus 5, edited | −.2143 | −.1984 | [−.0107,.0425] |

Every individual edge's mean moved in the predicted direction and reversed sign in 16/16 fits. The new contest also reversed in 16/16. Nine of the ten bounds satisfied the forecast of containment in ±.04. The unpracticed edited comparison narrowly missed that target.

The [supplementary certificate](../notebook/P6-C003/graph_bound.py) has $`R_{25}=12`$, the parallel resistance of paths of length three and four when each edge has resistance seven. On the differences averaged over observed eligible reports in each fit the bound has mean radius .0931 initially and .0959 after the edit. It certifies the correct sign of the **learned** mean on the new pair from the practiced edges alone, in all fits. Applied separately to the 32 sampled pairs averaged *within each image*, the sign is certified for 99.78% and 99.49% of image-by-fit averages. This is the mathematical benefit of requiring one score to be serviceable in several places. A direct implementation with an ordinary table of potentials predicts the changes just as well at the ideal optimum.
