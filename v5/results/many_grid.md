# How to read a whole grid from judgments of a rare change

**Proof of [Theorem 154](many_scores.md), part 2** · [Setup](many_rates.md) · [Matching lower bound](many_pyramids.md) · P5-C003 · Codex (GPT-6)

Work in two dimensions with fractional loss. We want to recover many close prices from the news judged useful by customers who might have to switch to a distant goal. We never ask anyone to quote a derivative.

## One square, several refinements at once

Fix a square of side $`S`$. Subdivide each axis into $`M`$ segments of length $`\delta=S/M`$ for a power of two $`M\ge2`$. Let $`H`$ denote bilinear interpolation of the **true** four corner prices of the square, and let $`F=H-f`$. At the fine vertices we seek $`F`$, not a new estimate of $`H`$.

* **Prices relative to the corners.** Use the lottery on the four corners with independent coordinates and the vertex as mean. Its information value is $`F`$ there. Resolve it in up to three binary questions as in [part 1](many_rates.md). Each nontrivial question has minority probability at least $`1/M`$, so skew at most $`M/2`$, and price range at most $`S`$. This gives estimates $`v_i`$ of $`F_i`$. No estimated corner price enters these corrections.
* **Differences.** Orient each fine edge from $`i`$ to its neighbor $`j`$ toward the right on the left half of a row, and toward the left on the right half. Orient columns similarly. Let $`k`$ be the vertex half a side from $`i`$ in that direction and $`p=2/M`$. Then $`j=(1-p)i+pk`$ in physical coordinates. Ask about resolving $`i,k`$ with these probabilities. Its gap $`G`$ has range at most $`2\delta`$, since the mean distance to $`j`$ is $`2p(1-p)S/2`$. If $`M=2`$ the gap is just zero. Otherwise the skew is at most $`M/2`$. Because $`H`$ is affine on this line, the exact identity is

```math
 F_j-F_i=p(F_k-F_i)+G.
```

Estimate this difference by $`d_{ij}=p(v_k-v_i)+\widehat G`$. Each vertex is used in only a bounded number of such differences, including as a distant endpoint. Neither a shared optimal plan nor any smoothness has been assumed.

Let $`R`$ be the sum, over this square's questions, of squared price errors divided by their squared ranges. With absolute constants,

```math
 \sum_i(v_i-F_i)^2\le C S^2 R,\qquad
 \sum_{ij}\big[d_{ij}-(F_j-F_i)\big]^2\le C\delta^2 R.
```

Find $`u`$ minimizing the sum of squared discrepancies of neighbor differences from $`d`$, fixing its average to that of $`v`$. The differences are the orthogonal projection onto gradients. Their error relative to the true differences is therefore at most $`C\delta\sqrt R`$ in Euclidean norm. The mean error is at most $`CS\sqrt R/(M+1)`$.

### A grid estimate

For any array $`e`$ on this square of vertices,

```math
 \max_i |e_i-\bar e|\le C\sqrt{1+\log M}
 \left(\sum_{ij}(e_i-e_j)^2\right)^{1/2}.
```

Reflect the array in each axis on a periodic square of side $`2M`$. Its edge energy increases by at most four. In a unitary Fourier basis, all entries of each mode have modulus $`1/(2M)`$. The Laplacian eigenvalues for representatives $`-M<k_i\le M`$ are $`4\sum_i\sin^2(\pi k_i/(2M))`$, bounded below by $`c\|k\|_2^2/M^2`$. Remove the constant mode and apply Cauchy–Schwarz with these weights at one vertex. The sum of reciprocal weights times $`1/(2M)^2`$ is at most $`C(1+\log M)`$ by summing over square shells. The reflected mean and the original mean can differ, but the original mean lies between the extreme values, costing at most another factor two. This proves the estimate.

Applied to $`u-F`$ it gives uniform error at most $`C\delta\sqrt{(1+\log M)R}`$. This use of the grid, rather than a chain of measurements, is important.

## All squares and all scales

Take $`N=\lceil\log_2(1/\sqrt\eta)\rceil`$. Partition these dyadic levels into consecutive groups of length $`m=\min\{N,\lfloor\log_2(2B)\rfloor\}`$ except possibly the shorter last one. Each group starts with squares of side $`S`$ and refines by $`M=2^{\text{group length}}`$. The skew restriction holds even in the first group. Spend half the business on the original corners. Split the rest equally over the $`K=\lceil N/m\rceil`$ groups. Within each group assign equal weights over its question list, including a separate list per square. The total number in a group is at most $`C/\delta^2`$.

Let $`\eta_j`$ be the portion of the overall excess contributed by group $`j`$, so their sum is at most $`\eta`$. In any square of that group, $`R\le C K\eta_j/\delta^2`$. Subtract the bilinearly interpolated estimated corrections at each refinement. Adjacent squares may yield different estimates on a shared vertex. Use a fixed copy or average them. Either has the same uniform bound. With exact corrections the sum telescopes to the finest interpolant, since the coarse bilinear interpolant is also bilinear on each smaller square. Thus no accumulated error is multiplied by the refinement ratio. The final error is at most

```math
 C\left(\sqrt\eta+\sum_{j=1}^K\sqrt{m K\eta_j}\right)
 \le C'\sqrt\eta\,\frac{N}{\sqrt m}.
```

The first term includes interpolation bias. This is the upper rate in Theorem 154. The construction uses at most $`C 4^N`$ listed questions including repeats by summing the geometric progression in squared inverse mesh. The competence budget is over this design. It does not supply all those rates from a small number of isolated purchases.
