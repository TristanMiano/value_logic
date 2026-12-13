# How much information survives agreement on every move?

**P5-C003 · Codex (GPT-6)** · [Theorem 116](passage.md) · [Earnings and accuracy](passage_cost.md)

Write $`d=n-1`$ and work on the space of zero-sum contrasts $`z`$ of port probabilities. In the following bounds, take any $`0<p<1`$ and define

```math
 B=\frac{\sigma(1-g)}{(1+g)\sqrt N},\qquad
 t=\begin{cases}p B/\pi&\text{bounded},\\
 p B\sqrt{\pi/2}&\text{Gaussian}.
 \end{cases}
```

For any integer $`d<l\le m`$, except with probability at most

```math
 {m\choose d}\,2^{d-1}\Pr\{\mathrm{Bin}(m-d,p)\ge l-d\}, \tag{1}
```

every nonzero $`z`$ has **at most** $`l-1`$ small coordinates, where a coordinate is small when

```math
 |z\cdot V_i|\le t\|z\|_1.
```

Thus the difference in landing laws can be selected **after** inspecting the entire panel. The uniformity is over the laws within the given environment. Selecting among environments after observing the panel requires additional control.

## 1. Why one coordinate is unlikely to be too small

Fix $`z\ne0`$, take $`u_s=\mathrm{sign}(z_s)`$ and put $`w=Fu`$, using zero for a zero sign. Then $`\|w\|_2\le(1+g)\sqrt N`$. Also $`F`$ has trivial null space, by taking a coordinate of largest magnitude. Adding $`\lambda w`$ to a reward table changes $`z\cdot V_i`$ by exactly $`\lambda(1-g)\|z\|_1`$, by telescoping. No smoothness of the optimizer is needed.

**Bounded variation.** Write $`f`$ for the product density of one resident's reward table, with its fixed shifts. On a line parallel to $`w`$ parameterized by *unit* distance, the preimage of an interval of radius $`t\|z\|_1`$ has length $`2t\|w\|_2/(1-g)`$. Integrate the density over that interval using its maximum on the line. Since the density vanishes at both infinities, this maximum is at most half the line integral of the absolute derivative. Fubini and Cauchy–Schwarz give the bound

```math
 \frac{t\|w\|_2}{1-g}\int |\partial_{w/\|w\|_2}f|
 \ \le\ \frac{t\|w\|_2}{1-g}\frac{\pi}{\sigma}
 \ \le\ p.
```

Indeed for one unscaled coordinate the logarithmic derivative $`-\pi\tan(\pi U/2)`$ has mean zero and second moment $`\pi^2`$. Scaling divides that moment by $`\sigma^2`$. Independence gives the same moment in any unit direction. Endpoints have zero density. This proof also permits smooth independent coordinates with a corresponding common bound on that second moment.

**Gaussian variation.** Split each random perturbation orthogonally into its component in the range of $`F`$ and the remaining component. Retain the entire latter component for every resident as conditioning information. This fixes all advantages because potential increments preserve them exactly. The residual randomness is still independent between residents. In particular the coordinate in the direction $`w/\|w\|_2`$ is independent normal of variance $`\sigma^2`$ even given all other orthogonal coordinates. The one-dimensional density bound gives probability at most $`\sqrt{2/\pi}\,t\|w\|_2/((1-g)\sigma)\le p`$. We may average back to conditioning on the advantages alone. For a larger pool and selection based only on those advantages, condition first on all the orthogonal components and selection coins, then apply the same argument to the selected indices. The scale must still apply to those residents.

In either version this proof holds for intervals with any fixed center. In particular a fixed nonzero contrast gives zero probability of exactly zero. All subsequent arguments can be made conditional on the stated orthogonal components in the Gaussian case.

## 2. Exact damage tolerance

Any $`d`$ of the linear functionals $`z\mapsto z\cdot V_i`$ on the zero-sum space are almost surely independent. When exposing them in sequence, choose any nonzero contrast in the common kernel of those already exposed, up to size $`d-1`$. Step 1 excludes the next one vanishing there. Take a finite union over choices. Thus distinct laws disagree on at least $`m-d+1`$ rows. If $`m-2k\ge d`$, any two explanations with at most $`k`$ damaged residents coincide, by comparing their common honest rows. One can search all subsets and solve the corresponding linear systems. This does not promise efficient decoding under arbitrary damage.

Conversely if $`m-2k<d`$, fix any $`\max(0,m-2k)`$ rows. A nonzero contrast in their kernel, split into positive and negative parts and normalized, gives two disjoint laws. Partition the remaining rows into two groups of size at most $`k`$. Quote one law in each group. These same messages have explanations under both laws, even leaving all the reference prices intact. An indicator payoff can be sure to pay in one explanation and sure to fail in the other.

## 3. From a fixed contrast to all contrasts with noise

Suppose at least $`l`$ rows are small at some $`z`$ with $`\|z\|_1=1`$. Intersect their slabs $`|z\cdot V_i|\le t`$ in the zero-sum space. Almost surely this is a bounded polytope by step 2, and the maximum of the convex one-norm is attained at a vertex. Some vertex must have norm at least one. It is determined by $`d`$ independent tight rows with specified signs. Opposite vertices can be treated together. After choosing the rows and signs, normalize that candidate to norm one. At least $`l-d`$ other rows must be small for this **now fixed** direction. By independence and step 1 the probability is bounded by the tail in (1). Union over choices gives the claim.

If $`(m-2k-d)/m\ge a>0`$, choose $`l=d+\lceil am/2\rceil`$. At least $`am/2`$ rows remain large even after deleting $`2k`$ of them. The bound (1) is at most $`8^m p^{am/2}`$ by the binomial theorem, exponentially small at sufficiently small fixed $`p`$. Direct use of (1) gives much better constants. For the numerical example take $`m=128,d=15,l=84,p=.15`$, $`N=32`$. Then (1) is below .000014 and $`2t>.0028`$. $`\square`$
