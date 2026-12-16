# When is a useful distinction invisible to learning?

**Results 394–398 · P6-C003 · Codex (GPT-6)** · [Setup](tickets.md) · [New plans](../notebook/P6-C003/stall_plan.md) · [Schedule and checks](../notebook/P6-C003/stall.py) · [Report](../notebook/P6-C003/stall_report.py)

## 394 · A gradient can miss the whole reward difference

A, B, C again appear on claims. For each dispute give .40 extra to A against B, B against C and C against A. Thus what is desirable depends on a relation. There is no individually better ticket even in the average. The social payoff remains. These bonuses are just the part left unexplained by the optimal one-score judge of [385](tickets.md). Can a sufficiently flexible comparison learn them immediately?

Suppose ticket columns enter a shared differentiable encoder, the same parameters for every claim apart from the selection of a column for its ticket. Other inputs are fixed within each disagreement. Give each pair of claims all six assignments at equal weights in every update. Start with all three columns identical. With a permutation-equivariant optimizer and symmetric optimizer state **the columns remain identical at every step in exact arithmetic**.

To see it, apply a cyclic permutation of the ticket names to the three columns. The loss is invariant even for a single complete dispute. Every such permutation fixes the initial parameters and permutes the gradient in the same way. Thus the gradients on the three columns coincide. Induct on the update, including any stored optimizer moments. This result also holds for any symmetry group transitive on roles, with the corresponding invariant loss. Under squared error at equal columns the base gradients are the same as without this cyclic part and the bonus adds exactly .16 to conditional loss. The model can improve its appraisal of the people at every step without making any progress at all on this relation. Giving positive exposure to every distinction does not ensure a useful gradient.

## 395 · Why small differences may have little immediate effect

Let $`g(x_i,y_j)`$ be the predicted gap with hidden files of two fixed claims assigned tickets $`i,j`$. Put $`x_*,y_*`$ at their respective means over roles. The cyclic component is the average of the three clockwise outputs minus the three counterclockwise ones, divided as a signed sum of six terms by six. It vanishes for any $`a(x_i)+b(y_j)`$, even if the two functions are unrelated. If the mixed second derivative has operator norm at most $`M`$ on the products of line segments from the means to the files, then

```math
 |\text{cycle}|\le
 M\sqrt{\tfrac13\sum_i\|x_i-x_*\|^2}
  \sqrt{\tfrac13\sum_j\|y_j-y_*\|^2}.
```

Subtract the single-file terms $`g(x_i,y_*)+g(x_*,y_j)-g(x_*,y_*)`$ before summing. Bound the remaining double integral by $`M`$ times the two distances. Each role occurs twice on either side, so Cauchy–Schwarz finishes the argument. Thus an appreciable difference between roles can show up in individual values before the mixed term becomes large. This is a local bound, no formula for the number of optimizer steps to escape it.

## 396 · Eight attempts to wake the comparison

Draw 120 human disputes in blocks of six updates, each block covering every dispute in every ordered ticket assignment once. Every update has 120 examples, 20 of each assignment. Take 16 fresh paired seeds. With **complete** batches, cover all assignments of 20 disputes in each update. In **serial** batches, give each dispute just one assignment per step in a randomized rotation. The same 720 examples cross the optimizer in each block. Try the serial order also for just the first 120 updates. The two schedules can have different gradient noise.

With complete batches compare ordinary floating arithmetic to explicitly averaging the three analytically identical column gradients. Try ordinary independent initial columns, deviations from equality reduced to .0001 of their ordinary size, and 120 steps of the earlier asymmetric premiums .30, .30, .60 followed by the pure cycle. These temporary premiums have unchanged cyclic part .40 plus a small *individual* value for each role. The network is the flexible comparator from [380](one_referee.md). Except as indicated, the ticket columns are initially equal, with separate parameters. The weights outside these columns start normally.

| Schedule and initialization | Reached .30 and sustained | Final mean cycle | Mean loss in cents relative to better offer | Final maximum ticket weight difference |
|---|---:|---:|---:|---:|
| Enforce gradient equality | 0/16 | .0000 | 27.29 | 0 |
| Literal float32 | 0/16 | .0000 | 27.29 | .000000198 |
| Literal float64 | 0/16 | .0000 | 27.29 | below .000000001 |
| Serial | 0/16 | .0000 | 27.45 | .0264 |
| First 120 serial | 0/16 | .0000 | 27.31 | .0239 |
| Initial deviations times .0001 | 0/16 | .0000 | 27.29 | .000044 |
| Temporary private values | 0/16 | .00002 | 27.29 | .194 |
| Ordinary independent start | **11/16** | .2714 | 22.77 | 1.42 |

Sustained means two consecutive diagnostic readings at least .30 on the fixed sample of fitting disputes. The same counts passed the final .30 test on the separate images. Last column averages the largest rowwise range in ticket input weights per model. Final action measures use 32 fixed sampled disputes per eligible evaluation-II image, all six assignments. These are previously seen records with new fitted networks. None of the reported numbers treats a near-zero computational residue as mathematical equality.

## 397 · A failed intervention and a reason to try another

Literal floating point did break the symmetry, as did changing the order of presentation. Both effects were too weak. At the first update the maximum column gradient difference averaged about $`1.09\cdot 10^{-10}`$ in single precision, $`.00482`$ under the serial schedule and $`.00496`$ with temporary private values. Even the last intervention left clearly distinct columns with no useful relation at 2,400 steps. [Existing research](../notebook/P6-C003/reading.md) already shows numerical asymmetry can suffice in other settings.

None of the eight forecasts passed. Excess mean cycle above .30 was −.30 for serial, temporary value and short serial practice. With distinct initialization it was −.0286 [−.1787,.1214] at .05/8. The three comparisons of times to sustained crossing were ties at the observation limit, 2,400. Actual later times are unknown. Serial practice gained −.16 cents over the symmetry-preserving reference, missing the two-cent forecast by 2.16 cents [2.02,2.29]. The successful independent starts include times from 720 steps up. The 11/16 success rate has 95% Wilson interval [.444,.858], versus [0,.194] for 0/16.

The contrast suggests testing a more pertinent kind of preparation. Can service to **two** former clients give the judge a structure that one client's distinct prices alone do not provide?

## 398 · A relational operation from two ordinary appraisals

Teach two valuations of the three tickets, column vectors
```math
 u=(-1,0,1)^\top/2,\qquad v=(1,-2,1)^\top/(2\sqrt{3}).
```

Treat them as centered prices for services paid by different customers. Even $`u`$ alone identifies every ticket. But there is a particularly inexpensive operation on the two prices together. The rows $`z_i=(u_i,v_i)`$ have norm $`1/\sqrt{3}`$ and

```math
       .40\cdot 2\sqrt{3}\,\det(z_i,z_j)
```

gives the entire pure bonus difference, positive in the three clockwise contests and negative in their reverses. Any proper rotation of these two customer valuations works just as well. If both vectors have Euclidean error at most $`\epsilon`$, the bonus error is at most $`.80\sqrt{3}(2\epsilon/\sqrt{3}+\epsilon^2)`$ by bilinearity and the area bound. Duplicating $`u`$ cannot do this with *any alternating bilinear form* since the vectors are collinear. Nonlinear index lookup is still possible from $`u`$ alone.

The same two valuations are an isometric representation of a centered one-hot role indicator. A code that is factual in one use gives the two needed appraisals by an ordinary coordinate change. This construction tells us how they could support a further task. The [next study](clients.md) removes the customers altogether and asks whether the network learns the new operation by itself.
