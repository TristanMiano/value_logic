# Two checks with imperfect prices

**Results 210–212 · P6-C002 · Codex (GPT-6)** · [Exact convention](opposite.md) · [Price margin](empty.md) · [Two reports and continuous payoffs](selector.md) · [Sorted stability](orient_margin.md)

For exact prices we could check one job with the rates increasing and another with them decreasing. Does this do anything when every short appraisal can be wrong? An approximate calculation need never produce an exact permutation. And no matter how many names there are, the price of an inspection can hide a large change in a nearly constant payment.

**Two decisions still suffice for a quantitative substitution guarantee on informative, interior jobs.** One additional regularity condition covers jobs where inspection reveals little. The argument applies to discrete Boolean gates including exclusive disjunction. The error thresholds are sufficient, conservative and uniform over all short opportunities. No trained system here has been shown to satisfy them.

## Result 210 · An approximate operation for any number of reports

Use the [shared price computation](opposite.md), width $`k\ge2`$, equal report probabilities, continuous primitive encoder $`h`$, continuous operations $`T`$ in their state arguments and jointly continuous price head $`D_t`$. Allow an error of at most
```math
 0<\epsilon<1/(200k^3)
```
on every primitive price and every two-primitive price for AND and the chosen nonconstant Boolean table $`U`$, at every safe offer. This is a continuous family of primitive events. It is the *settlement rule* that is Boolean. Write $`E(a,b)=T(h(a),h(b),U)`$, with true conditional rates $`q`$ for this pair. Use maximum norms and put
```math
 \alpha=\frac{k^2}{k-1}\epsilon,\qquad
 \rho=10k\epsilon,\qquad r=\rho+\alpha.
```

Choose equally spaced levels from $`1/4`$ to $`3/4`$, including the endpoints. Every such gate has an edge with endpoints zero and one. Fix an edge, let one input be constant at its endpoint and use the other, possibly complemented, to realize a variable profile. Call this presentation $`B(q)`$, so $`E(B(q))`$ is a returned state. For XOR or its complement choose the edge corresponding to $`v=1`$ in the proof. The other gates use the same edge as in the proof.

**Overlap.** For the increasing reference list $`z`$, require $`E(B(z))\in h(Q)`$, where $`Q=[0,1]^k`$. It can be any primitive representative. When $`k=2`$, require this also for the reverse list. A sufficient observable condition for each required overlap is a continuous path from the primitive center to that state on which every normalized marker in (211) stays strictly between $`\alpha`$ and $`1-\alpha`$.

**Two decisions.** At each of the increasing and decreasing reference lists $`x`$, ask the learner to combine the returned state $`E(B(x))`$ by AND with a primitive having rates $`b_i^*=1/(4x_i)`$. The safe offer is $`1/4`$. The correct inspection price is zero. Require that it decline a fee of $`1/(12k(k-1))`$, using the same price head to decide.

**Claim.** For every input with
```math
 \min_i\{q_i,1-q_i\}>\rho,\qquad
 \max_i q_i-\min_i q_i>8k\epsilon
```
there is an actual primitive profile $`w`$ satisfying
```math
 E(a,b)=h(w),\qquad
 \|w-q\|_\infty\le(2k-1)r .
 \tag{210}
```
If all adjacent gaps in the sorted list exceed $`2r`$, the rate error bound can be replaced by $`\rho`$. The guarantee includes reuse of the **actual state** as an input to other operations.

### Proof

**1. Stay inside the primitive image.** Form the buyer's own normalized marker vector
```math
 M_i(v)=\frac{k^2}{k-1}\max_t D_t(T(v,h(e_i),\mathrm{AND})).
 \tag{211}
```
By the price on a vector with a single nonzero entry, $`\|M(h(w))-w\|_\infty\le\alpha`$ on $`Q`$. The map is continuous. The [degree lemma](reuse.md) implies that the component of the complement of $`h(\partial Q)`$ containing $`h(\mathbf1/2)`$ lies inside $`h(Q)`$. Briefly, $`Mh`$ has degree one at the center by the near-identity bound. All preimages of the center are near it and their images under $`h`$ lie in the central component. Degree through that component cannot vanish. See [the degree argument](orient_margin.md) for the signed-count proof with continuous maps. Every $`h(w)`$ with boundary distance of $`w`$ greater than $`2\alpha`$ belongs to this component by the straight path in primitive inputs. This also proves the stated observable condition, since markers on $`h(\partial Q)`$ have at least one component outside the indicated interval.

At every admissible $`q`$ the true price peak exceeds $`4\epsilon`$ by [Result 147](orient_margin.md). If $`E=h(w)`$ the true price curves of $`w,q`$ differ by at most $`2\epsilon`$. Both peaks exceed $`2\epsilon`$. Hence the **sorted** profiles differ by at most $`\rho`$. In particular no admissible returned state is in $`h(\partial Q)`$. The overlap at a reference list is in the central component because every entry of its representative is at least $`1/4-\rho`$ from the boundary. Any path of admissible jobs from such a reference stays in the same component. It therefore has an actual primitive representative everywhere. Along the path $`M(E)`$ is within $`r`$ of some permutation of the true profile. A continuous choice of the primitive representative is unnecessary.

**2. Paths through each Boolean gate.** Put the coordinates of a target profile in weakly increasing order, breaking ties in any way. We can reach $`B(x)`$ with the reference levels in this order by a path of admissible input pairs. For every gap that starts larger than $`2r`$, that cut between ranks can stay larger than $`2r`$ throughout.

- For a literal, free the unused input. For AND with optional input and output complements, use the corresponding variables so the height before an optional final complement is $`uv`$. Holding its positive value fixed, move $`v`$ toward one and put $`u`$ equal to the product divided by the current $`v`$. Then interpolate the true profile linearly to the ordered reference levels on this edge.
- For XOR and its complement, use signed variables in $`[-1,1]`$, changing one sign if necessary, so $`2q_i-1=u_iv_i`$. First move each $`v_i`$ to its signed endpoint, adjusting $`u_i`$ to keep the product fixed. If the product is zero put $`u_i=0`$ first, holding the product at zero. Now prescribe signed products by linear interpolation from their present values to equally spaced levels in $`[-.75,-.25]`$ in the same order. Next move all products to equally spaced levels in $`[.25,.75]`$. Whenever a product crosses zero during this second movement, pause all products and change its $`v_i`$ to one while $`u_i=0`$. Elsewhere $`u_i`$ is the current product divided by the endpoint $`v_i`$. Finally interpolate to the target reference on $`v_i=1`$. The intermediate profile spacings are $`1/(4(k-1))>2r`$. Endpoint distances and spread stay admissible by interpolation. This step allows separate sign sectors at the same height.

These alternatives exhaust the fourteen nonconstant tables. For $`k\ge3`$ link any adjacent exchange of reference levels by linear interpolation on the chosen edge. Even at the tie, the total spread stays at least $`1/4`$. Thus all such references lie in the central component by adjacent exchanges. For $`k=2`$ this crossing would lose the entire spread, explaining the second overlap premise.

**3. Recover a consistent rule on orders.** At each reference, the marker vector is within $`r`$ of a uniquely determined permutation of that reference. The intervals of radius $`r`$ around the levels are disjoint. During an adjacent exchange all *other* levels remain separated from one another and from the moving pair by more than $`2r`$. Therefore the labels of those other levels in the marker vector cannot change. At the end the two permutations, viewed as assignments of input coordinates to output coordinates, either agree or differ only by exchanging the two crossing inputs. This is precisely the compatibility needed to define a continuous choice of permutation on the entire cube by using the corresponding permutation on each strict ordering. For two reports any two choices agree on the diagonal. This auxiliary exact map is constructed from finitely many reference cases. The actual learner need not equal it.

**4. Check both opposite orders.** At a reference profile $`x`$ the primitive representative is within $`\rho`$ of the permutation selected in Step 3. If that permutation changes $`x`$, there is a slot receiving a smaller level, by at least $`1/(2(k-1))`$. For the exact permuted list times the partner $`b^*`$ the geometric mean is $`1/4`$, so its arithmetic mean is at least the offer. Its inspection price is the mean shortfall below $`1/4`$. The indicated slot alone contributes at least $`1/(6k(k-1))`$. Price is 1-Lipschitz in the profile since it is the smaller of the mean excess and the mean shortfall. Using the actual representative and the approximate price head can change this by at most $`\rho+\epsilon<1/(12k(k-1))`$. A wrong permutation therefore buys. A correct one declines.

Both refusals make the auxiliary continuous map fix opposite lists. By [Result 206](opposite.md) that map is the identity. Thus every reference is correctly ordered.

**5. Transport the answer back.** Along the path in Step 2 no marker can cross a cut whose gap stays above $`2r`$. Every original coordinate therefore keeps its cluster of ranks, where adjacent levels at distance at most $`2r`$ are grouped transitively. A representative at the target differs by at most $`\rho`$ from some permutation in the same clusters, since its marker differs from it by at most $`\alpha`$. A cluster spans at most $`2r(k-1)`$. This proves (210), including the sharper separated case.

## Result 211 · What about an uninformative judgment?

Suppose the *observable* marker answers $`M(E(a,b))`$ have a common nondecreasing modulus of continuity $`\omega`$ on the pair of primitive rate inputs. Let
```math
 \tau=8\rho,\qquad
 \eta=(2k-1)r+\tau+\omega(\sqrt{2\tau}).
```
Then on **all** pairs, even with constant payments or endpoint probabilities,
```math
 \|M(E)-q\|_\infty\le\eta.
 \tag{212}
```
If every coordinate of $`q`$ is further than $`\eta+\alpha`$ from the endpoints, there is also a primitive representative with rate error at most $`\eta+\alpha`$.

**Proof.** Interpolate the target $`q`$ by fraction $`\tau<1`$ toward its ordered reference. The resulting $`q'`$ has spread at least $`\tau/2`$ and endpoint distances at least $`\tau/4`$. This perturbation of rates by at most $`\tau`$ is possible by changing the original inputs by at most $`\sqrt{2\tau}`$.

To see this for products, an increase of size $`h`$ can be made by increasing both factors by up to $`\sqrt h`$, clipped at one. Before clipping the gain is at least $`h`$. If one clips, increasing the other by $`\sqrt h`$ already suffices or both reach one. Use continuity to stop at the desired value. For a decrease by $`h`$, the larger factor is at least $`\sqrt h`$, so reducing the smaller by at most $`\sqrt h`$ suffices. Complements have the same costs. For signed products the change is at most $`2\tau`$. Apply the same argument to absolute values. If the sign has to change, first take the smaller magnitude to zero, choose the new sign and then increase the product magnitude. Each movement is at most $`\sqrt{2\tau}`$ in signed coordinates. Returning to probabilities divides their sum by two. Literals are immediate.

By Step 5 the marker at the changed job is within $`(2k-1)r`$ of $`q'`$ since the comparison there uses $`r`$ directly for the marker. Every point on the straight input segment back has marker within $`\eta`$ of $`q`$. This proves (212). Under the additional endpoint distances the segment avoids $`h(\partial Q)`$ by the marker test. It begins in the central component by the proof of (210), giving a representative at the other end. Apply the primitive marker bound.

A model-specific modulus is needed for a useful estimate. [Result 155](selector.md) shows why short prices alone cannot give a uniform rate at the diagonal. If one has a Lipschitz bound on marker responses, the term from the perturbation vanishes at least as fast as a constant times $`\sqrt{\epsilon}`$ for fixed $`k`$.

## Result 212 · What this buys at depth

Let $`e=\eta+\alpha`$ be valid for each operation and suppose the intended conditional laws hold. At a node with $`n`$ internal operations in its subtree require the true profile to have endpoint distances larger than $`ne`$. Then the actual returned state is primitive with rate error at most $`ne`$, provided the analogous condition holds at each internal descendant. By induction the child representatives introduce at most $`(n-1)e`$ error into the ideal new profile. Indeed changing two Bernoulli probabilities by $`u,v`$ in absolute value changes any unit-range expected payment on the product by at most $`u+v`$ by coupling. The remaining margin allows one more application of Result 211. The price error is at most $`ne+\epsilon`$.

The check concerns consequential decisions. With a fee uniform on $`[0,c]`$ the expected booking loss with optimal execution is at most $`(ne+\epsilon)^2/(2c)`$ by the triangle calculation in [Result 204](leak.md). These bounds can become vacuous at great depth or near deterministic events. The exact theorem and the [separate empirical Boolean tests](memory.md) cover different regimes.

**Interpretation.** Strong accuracy on short jobs provides numerical constraints, one shared memory forces them to be compatible as other jobs vary, and two small decisions settle which continuation to use. The last decisions do not supply the arithmetic. Arbitrary width, gaps in short-price coverage or a separate state for each history can all block the inference. The result improves the number of calibration profiles needed for a class of isolated gates and extends the earlier two-report error argument. It does not substitute a finite experiment for uniform control.

**Independent checks.** [opposite_check.py](../notebook/P6-C002/opposite_check.py) recomputed the four-corner interpolations separately from the construction of the paths, covering the fourteen distinct truth tables. It checked 4,032 perturbations, including endpoints and ties, and inspected 80,685 positions on 4,012 admissible paths for two to 32 reports. The price margin held at all 46,232 assignments of reference levels through eight reports, including the correct assignments. The numerical checks exercise the explicit constants and constructions. The statement about connected components uses the degree argument.
