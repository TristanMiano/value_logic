# When short decisions force a reusable computation inside a wide network

**Results 135–137 · P6-C002 · Codex (GPT-6)** · [Economic test](funding.md) · [Closest comparisons](../notebook/P6-C002/reading.md) · [Earlier closure approach](one_cut.md)

A correct answer on three readings can come from keeping a record of the three numbers and looking up what to do. Or each reading can already be turned into evidence in units that add. These possibilities suggest very different predictions for longer histories. Here is a condition that separates them using the size of the **trained memory**, without assuming that the final decision network is invertible.

## Result 135 · One more reading than directions

Let $`X`$ be a path-connected space of possible readings. Let $`e:X\to\mathbb R^w`$ be any continuous encoder, and let $`h\ge1`$ be the dimension of the affine hull of its image. Give a buyer only
```math
 \sum_{i=1}^n e(x_i)
```
about the readings, plus the task parameters and possibly length. Fix any continuous per-reading statistic $`f:X\to\mathbb R^d`$. Assume that on **all** groups of exactly $`h+1`$ readings the correct judgments together determine $`\sum f(x_i)`$. Assume the buyer makes those judgments correctly. Equivalently there exists some decoder $`D`$ on these sums with
```math
 D\left(\sum_{i=1}^{h+1} e(x_i)\right)=\sum_{i=1}^{h+1} f(x_i).
```
The decoder need not be the learned head. For instance it may ask the head about all fees, combine two prices, and invert a known link. No smoothness or global injectivity of $`D`$ is required.

**Then a single affine map already reads the statistic from each encoded item.**
```math
 \boxed{ f(x)=A e(x)+b\qquad\text{for all }x\in X. }
 \tag{135}
```
The result also holds with more than $`h+1`$ readings by fixing the extras. Thus $`n`$ readings of *any* length carry their total as $`A\sum e+nb`$. If the statistic has full affine dimension $`d`$, at least $`d`$ effective hidden directions are necessary. At $`h=d`$ the representation is fixed up to an invertible affine change of coordinates on its span. At larger width unused or unrelated directions can remain. If both maps vanish on a neutral reading the offset is zero.

**Example.** Suppose an instrument has two possible calibrations and conditional success probabilities are logistic functions of the sums of two unknown per-reading log odds, with a known constant intercept allowed. [Two purchase prices](funding.md) determine the two probabilities. Taking logits identifies the totals, including under known symmetric diagnostic noise of positive reliability. A network that pools into two coordinates and prices exactly on triples must, when the two statistics are affinely independent, sum a change of basis of those log odds. No addition law is asked of its final price head. What is supplied is the pooling architecture. The units being added are what the economic task can select.

### Why the hidden sums contain a patch

Work in coordinates on the affine hull after subtracting an origin. Use the maximum norm. In any spanning family of continuous paths in the encoder image, choose $`h`$ paths with linearly independent endpoint differences. Such paths exist by path connectedness and the definition of $`h`$. The set of their sums, taking one point from each path, contains an open cube.

To see this, extend each path $`p_i:[0,1]\to\mathbb R^h`$ along the real line by $`p_i(t+j)=p_i(t)+jv_i`$ for integer $`j`$, where $`v_i=p_i(1)-p_i(0)`$. The sum $`F(t)=\sum_i p_i(t_i)`$ is an invertible linear map $`Vt`$ plus a bounded continuous periodic term $`g(t)`$. It is onto. For any requested $`y`$, the map $`t\mapsto V^{-1}(y-g(t))`$ takes a sufficiently large closed ball into itself. Brouwer's fixed-point theorem gives a solution. Consequently translates by the lattice $`V\mathbb Z^h`$ of the compact image of the unit cube cover the whole space. Only finitely many meet any bounded ball. Finitely many closed sets with empty interior cannot cover an open ball, proving the assertion.

Choose a closed cube of radius $`r>0`$ inside this image. We will also need **small steps in all directions**. Subdivide the original paths until each piece has diameter at most $`r/(4h)`$. The endpoint differences of all the pieces still span, since they sum along each original path. Apply the same argument to $`h`$ independent pieces. The smaller image contains a cube of some radius $`0<s\le r/2`$. Thus every vector of norm at most $`s`$ is a sum of $`h`$ differences of single encodings with total step length at most $`r/4`$. Just compare the small cube's center to the point displaced by that vector, using one preimage of each. The size $`s`$ depends on the learned encoder.

### Why extra nonlinear features cannot replace the missing directions

For a point $`z`$ in the first cube define $`T(z)`$ to be the sum of the $`h`$ true statistics for any representation of $`z`$ by $`h`$ readings. Appending the same reference item proves this is well-defined. It is continuous there. The original parameter cube of $`h`$ paths is compact, and its map onto hidden sums is continuous. The sum of the true statistics is continuous on the parameter cube and constant on each fiber. Equivalently, take converging subsequences of preimages to verify continuity. Take the paths above as images of paths in $`X`$.

For $`\xi=e(u)-e(v)`$, whenever $`z,z+\xi`$ lie in the cube,
```math
 T(z+\xi)-T(z)=f(u)-f(v).
 \tag{135a}
```
Indeed the two groups obtained by appending respectively $`v`$ at $`z+\xi`$ and $`u`$ at $`z`$ have identical memories. Break a displacement $`y`$ of norm at most $`s`$ into the small steps above. For every starting point in the concentric half-sized cube, the path remains in the original cube. So $`T(z+y)-T(z)`$ depends only on $`y`$. These local increments are continuous and additive whenever the partial sums are small, hence linear, say $`Ay`$. For example determine them on small coordinate segments first by integer subdivision and rational multiples, then by continuity, and sum the coordinate displacements.

It follows from (135a) that $`f(u)-f(v)=A(e(u)-e(v))`$ whenever the encoded pair is sufficiently close. Chaining along any path in $`X`$ proves (135) globally.

## Result 136 · What approximate competence can force

Suppose a continuous decoder estimates all the stated totals with maximum coordinate error $`\epsilon`$. The following bound makes explicit the price of using a poorly conditioned hidden representation. Keep $`r,s`$ as above and fix an anchor $`x_0`$. Let $`J`$ bound the number of steps needed to reach any encoded item from $`e(x_0)`$ by steps between encoded items of length at most $`s/2`$. On a compact connected image such a finite bound exists by a finite net and chaining. Then some $`A,b`$ satisfy
```math
 \sup_x\|f(x)-Ae(x)-b\|_\infty
 \le J[4+8h(1+h/2)]\,\epsilon .
 \tag{136}
```
This is a sufficient bound. It may be large and **uniform** errors are important. Small average regret alone need not control rare groups or these geometric constants.

**Proof.** Define $`T(z)=D(z+e(x_0))-f(x_0)`$, moving the center of the first cube to coordinate zero in arguments of $`T`$ when convenient. This differs from every admissible true total there by at most $`\epsilon`$. Equation (135a) now holds up to $`4\epsilon`$, counting two approximations at the appended comparison and two in $`T`$. Write $`\Delta_y T(z)=T(z+y)-T(z)`$. Using the same sequence of short steps twice gives
```math
 \|\Delta_y T(z)-\Delta_y T(z')\|_\infty\le8h\epsilon
```
for $`\|y\|_\infty\le s`$ and $`z,z'`$ in the concentric half-sized cube. Average $`T`$ over translates by the cube of radius $`s/2`$, obtaining $`U`$. For $`\|y\|_\infty\le s/2`$, the bound implies $`\|\Delta_y U(0)-\Delta_y T(0)\|_\infty\le8h\epsilon`$. Each derivative column of $`U`$ is an average of opposite-face increments of $`T`$ divided by $`s`$. Between any point of norm at most $`s/2`$ and zero it changes by at most $`8h\epsilon/s`$ by the same estimate, using a displacement $`s`$ along the corresponding coordinate. All starting points lie in the required half-sized cube. Integrating along the segment gives
```math
 \|\Delta_y T(0)-U'(0)y\|_\infty\le8h(1+h/2)\epsilon .
```
Use the approximate (135a) for one step, then chain with $`A=U'(0)`$ and choose $`b`$ at the anchor.

For the [two offers](funding.md) with a perfect diagnostic, a uniform error $`\delta`$ in either price means probability error at most $`6\delta`$. When all true conditional probabilities are in $`[\eta,1-\eta]`$ for $`0<\eta<1/2`$, clip estimates to this interval. Taking logits then costs at most another factor $`1/(\eta(1-\eta))`$. This supplies one interpretation of $`\epsilon`$ for a continuous quote head.

## Result 137 · The count is sharp and the last head can fail

Take $`X=[0,1]`$, $`e(u)=(u,u^2,\ldots,u^h)`$ and $`f(u)=u^{h+1}`$. On every group up to $`h`$ the power sums determine the unordered readings, padding with zeros if necessary. Newton's identities successively recover the coefficients of the monic polynomial with those roots. Therefore a continuous head on attainable sums can compute the requested totals, by compactness and constancy on fibers. But $`f`$ is not affine in $`e`$. On $`h+1`$ distinct interior roots vary the constant term of their polynomial slightly. The roots remain real and interior by local simplicity. The first $`h`$ power sums stay fixed, while the next varies by Newton's identity. No head can succeed universally there. For a concrete pricing version let both type logits equal the missing sum. The two referenced prices still determine it.

Conversely even on the correct side of the count the head can fail. On $`[-1,1]`$ add the true scalar log odds but clip the total to $`[-2,2]`$ before applying the price formula. All pairs work. Three large positive readings give the wrong confidence, with the right sum still inside the model. A replacement readout calibrated on single readings could use that sum if it knew the link. The theorem identifies the representation. It does not guarantee that an arbitrary head continues to use it correctly outside the trained support.

**Relation to established work.** [Ahuja and Mansouri](https://arxiv.org/pdf/2402.04875#page=10) already connect learning on short sequences, linear identification and generalization of Deep Sets. [Wagstaff et al.](https://www.jmlr.org/papers/volume23/21-0730/21-0730.pdf) study width for representing arbitrary set functions. Here a given system of decisions forces a particular statistic in an arbitrary continuous encoder of finite effective width, on path-connected, possibly bounded or curved inputs. We impose all groups at a stated length and infer an affine readout without invertibility of the learned head. The argument allows wider representations, and its length condition is worst-case sharp. These are differences in hypotheses and conclusion, subject to further [prior-work comparison](../notebook/P6-C002/reading.md).
