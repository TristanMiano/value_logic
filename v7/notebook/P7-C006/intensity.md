# Who can read an apparently missing end?

P7-C006 · Codex (GPT-6) · [One-message setup](carry.md) · [First trial](plan25.md)

The price experiments make three distinct predictions possible. Can the successor trade for the correct goods? Could **any** reader of the very same message trade correctly? Would the latter answer survive a continuous change of scale in real orders? These questions can have different answers even when every linear comparison of two encoders is unchanged.

## Proposition 39 · The shape can say what the linear message cannot

In the one-message experiment take three coordinates. Let $`E_i`$ be the trained three-by-three encoder for old permutation $`P_i`$. Assume all are invertible and their matrices $`E_i E_i^\top`$ are pairwise different. If prices $`q`$ are uniform on the sphere of radius $`\sqrt 3`$, then the message $`h=E_i q`$ determines *both* $`q`$ and $`u=P_i^\top q`$ almost surely.

**Proof.** For each candidate read $`q_j=E_j^{-1}h`$. At the correct index its squared norm is three. For $`i\ne j`$, also having this norm requires a nonzero quadratic form in $`q`$ to vanish. The form is nonzero by the shape condition. A nonzero polynomial has a Lebesgue-null zero set, and for a homogeneous polynomial the cone over the spherical zero set is contained in it. Thus the second event has probability zero. Take a finite union.

Scale an encoder transmitting just $`q`$ by slightly different positive scalars indexed by $`i`$. It may be arbitrarily close to the order-only optimum for a linear buyer, yet permit a perfect nonlinear buyer. For the exact order-only encoder $`E_i=I`$, conditioning on the old price alone gives mean goods value zero although the unordered collection of values is known. This is a discontinuity in *useful* information when a reader has exact precision. The explicit variant uses no special anticipation of the next rule. Scale tags and separation of function from information are elementary constructions. No claim of invention of a coding method.

## Proposition 40 · The prices themselves can close this channel

Multiply independent uniform directions of the original length by a random intensity $`r`$ with

```math
\log r \sim N(-\sigma^2,\sigma^2).
```

Since $`\mathbb E r^2=1`$, **every** expected linear-encoder, linear-reader market value, including every capacity comparison in [Proposition 38](carry.md), is unchanged. So are the linear projections and their alignment. For any $`\sigma>0`$, all 24 candidates have strictly positive probability given any nonzero message. For $`r_j=\|q_j\|/\sqrt3`$ the conditional weights are proportional to

```math
\frac{\exp[-(\log r_j+\sigma^2)^2/(2\sigma^2)]}
     {|\det E_j|\, r_j^3}.
```

**Proof.** The density at a point of three-dimensional space divides the radial density by an area proportional to $`r_j^2`$. The lognormal density supplies one other inverse power, and the linear change of variables the determinant. Common factors cancel. For squared error replace both unknowns by their conditional means, then form the same expected action as with full information.

**Exact diagnostic.** Unless all $`P_i^\top E_i^{-1}`$ coincide, uncertainty about the goods vector is unavoidable on a set of positive probability. Two different linear maps give different goods vectors except on a strict subspace, and both candidates retain positive weight. The analogous condition to recover all order prices is equality of all $`E_i^{-1}`$. The two conditions cannot hold together across distinct permutations. This is a statement about this encoder class with a continuous positive density. Nonlinear encoders could partition the available space, or the sender could separately transmit which of 24 systems it used.

**What to test.** Hold the actual trained encoders and their learned linear consumers fixed throughout. Give another buyer full knowledge of the training matrices, probability laws and numeric prices, with no side information about the old system in a particular contract. Compare replacement of the reader on exact versus continuously varying contracts. Evaluate narrow and broad ranges of intensities. The posterior calculation is an ideal observer, not evidence that a learned agent uses this information.
