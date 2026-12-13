# When can the judgments themselves replace the facts?

**Theorem 192 · P5-C004 · Codex (GPT-6)** · C1–C7 · [Setting and value](future_tests.md) · [Price](file_adoption.md) · [Necessary and sufficient test](necessary_transfer.md)

Imagine two fields, each with many earlier grades. Customers only ask whether one from each field agree. Reversing *both* fields leaves every comparison unchanged. Paying for accuracy can force a coherent map of both fields even though customers give the firm no reason to keep the map's overall direction. Add demand for triples involving two grades from the first field and one from the second and that last ambiguity disappears. No customer needs to ask about a single grade.

The claim is about what **every** firm approaching optimal value can supply. The relevant information can even be read from choices about whether to trust, without seeing the stored description.

## The compulsory distinctions

Use [T191](future_tests.md). Assume the fixed-limit or priced optimization has a unique maximizing vector $`r`$. Take any sequence of files and subsequent decisions whose gap to optimal value tends to zero, in the same units. Let $`J_+`$ contain the fields with $`r_j>0`$. Write $`u_j=u(r_j)`$ and $`q_j=q(r_j)`$. Retain the interaction counts $`a`$ with $`w_a>0`$ that use **only** these fields. Call this set $`A`$. Define the sign symmetry

```math
 G=\left\{\sigma\in\{-1,1\}^{J_+}:
          \prod_j\sigma_j^{a_j}=1\ \text{for every } a\in A\right\}.
```

There is a decoder giving a sign vector $`C`$ of grades in each funded field, with the following guarantees.

1. **Recovery.** Up to flipping entire fields by one element of $`G`$, the fractions of errors relative to the original grades converge in probability to $`q_j`$ in **all** funded fields simultaneously. If $`G`$ is trivial the grades have a specified orientation. Otherwise at most $`\log_2 |G|`$ more bits from someone with the original record and the reconstruction can specify one. These error rates are jointly sharp. No file at the same optimal allocation improves even the average error on a uniform bit of a funded field below $`q_j-o(1)`$, even with any further $`o(k)`$ bits.
2. **Transfer.** For any fixed number of new, uniformly sampled distinct positions per field, the posterior expectation of their product given the original file agrees in mean square up to $`o(1)`$ with
   ```math
      \left(\prod_j u_j^{b_j}\right)\prod_{i\ \mathrm{sampled}} C_i
   ```
   whenever the new counts $`b`$ use only funded fields and $`\prod_j\sigma_j^{b_j}=1`$ for every $`\sigma\in G`$. If the product uses an unfunded field, its posterior expectation tends to zero in mean square. Thus the decoder supports new tests built from these products. If $`G`$ is trivial, for any such bounded sample of coordinates one can use independent flips of the decoded grades at rates $`q_j`$ as the entire posterior, with fair independent guesses on unfunded fields, up to vanishing average total variation. This supports arbitrary bounded decisions about those samples.
3. **Exact limit on orientation.** For a noninvariant product there exist asymptotically optimal firms whose files give *zero* posterior mean for it. In binary linear language the guaranteed funded interaction patterns modulo two are exactly the row span of $`A`$. Full column rank forces all the orientations.
4. **Readout from judgment.** The decoder can work from the policy's reactions to hypothetical uses at the same state. Even just one action per independent simulated customer suffices with the number of simulations divided by $`k`$ tending to infinity. This requires repeat access to the same ready judge with independent fresh fees and coins. It is an information result. The search for the decoder may be expensive.

The conclusions concern random positions from the stated fields. An employer depending entirely on one named employee, or selecting exceptional positions after seeing the file, need not be served. At any positive error rate the grades are recovered approximately. A near-optimal firm may store a different codebook from its competitors. Commonality lies in the recoverable original facts and their reliability.

## Proof

### 1. What the enlarged file has to say

Use the auxiliary random readings $`Y`$ of T191. All the nonnegative gaps in the upper bound must tend to zero. For the fixed cap discard its event of vanishing probability where the enlarged file could exceed the limit. For the price case use the pointwise gap from the maximum of the priced expression and the information bound on the bill. Uniqueness, compactness and continuity give $`r(Y)\to r`$ in probability. In particular the best possible savings from using $`Z`$ and $`Y`$ differ by $`o(1)`$. Suboptimal decisions given $`Z`$ lose only $`o(1)`$ too.

Every funded field appears in at least one interaction in $`A`$. Otherwise lowering its rate to zero would be free of value loss, contradicting uniqueness or improving net value. The vanishing gap from replacing $`z_j(Y)`$ by $`u(r_j(Y))^2`$ thus forces $`z_j(Y)\to u_j^2`$. On an unfunded field this follows directly from its upper bound. Strict concavity in the entropy inequality now implies

```math
 E\frac1{k_j}\sum_{i\in j}(|m_i(Y)|-u_j)^2\longrightarrow0.
```

Indeed a subsequential distribution of the individual entropy deficits with the specified mean and equality in Jensen must be a point mass. For funded fields take $`C_i(Y)=\mathrm{sign}m_i(Y)`$, breaking ties arbitrarily. By the conditioning argument in T191, for every fixed product pattern its conditional mean given $`Y`$ is approximated in mean square by the displayed product formula with this center. For any interaction of positive weight, the posterior means given $`Y`$ and $`Z`$ are themselves close in mean square, averaged over the sampled positions. This follows by conditional least squares applied to the exact sum of squared means in T191.

One may add arbitrary $`o(k)`$ further bits to the file before this proof. The limiting allocation and all bounds still hold. Even a bit estimate using all this information and the auxiliary readings can succeed on average only with probability $`(1+u_j)/2+o(1)`$. This proves the sharpness statement. For a product involving an unfunded field, project the vanishing conditional mean from $`Y`$ back onto $`Z`$.

### 2. Remove the auxiliary readings

Draw two conditionally independent enlargements $`Y,Y'`$ from the posterior given the same $`Z`$. Write $`L_j`$ for their centers' average coordinatewise product in field $`j`$. For each $`a\in A`$,

```math
 E\prod_j L_j^{a_j}\longrightarrow1.
```

Indeed the two predicted products agree in mean square on random positions, since each agrees with the original posterior mean. Divide by their common positive amplitude. Sampling without replacement differs from independent sampling by $`o(1)`$. As all the factors are bounded by one in absolute value, every funded $`|L_j|`$ tends to one, and the vector of signs belongs to $`G`$ with probability tending to one.

Hence from $`Z`$ one can select a center agreeing with the enlarged center up to $`G`$ on all but a vanishing fraction of positions. A posterior draw works in expectation. Alternatively choose a center minimizing posterior expected fraction of disagreements after the best such flips. For invariant products this gives the same predictions as the enlarged center. Project them back onto $`Z`$ to obtain the transfer conclusion. When all products are included they determine the conditional distribution on any fixed sample by Fourier inversion.

Under $`Y`$ the overlap between its center and the true grades in field $`j`$ converges to $`u_j`$. Its conditional mean does so by step 1 and its conditional variance vanishes on average by the two-coordinate conditioning bound. Thus the center from $`Z`$ has the claimed error fractions after suitable flips. This conclusion holds jointly under the original experiment, since the best flips for comparing truth with the decoded center can be chosen from those two vectors alone.

For sharpness of the symmetry, before separately coding the fields as in T191, flip the funded fields by a hidden uniform element of $`G`$ and omit unfunded fields. The input is uniform, all useful product predictions in the construction are unchanged, and the file law given the facts is invariant under the group action. Every noninvariant product therefore has zero posterior mean. Orthogonal complementation over the binary field identifies the invariant parities with the stated row span.

### 3. Use only the firm's judgments

On one new independent hypothetical use, record 1 for accepting, 0 for reversing and 1/2 for checking. Its conditional mean over the fee and coins is precisely the probability decoded in T182. The rule's excess over the best possible given its file bounds its squared error from the posterior probability. Estimate a common center by minimizing empirical squared loss on these records. Try all sign vectors. For each, use $`p_0+\delta E[g]`$ with the test evaluated under independent flips of the candidate at the prescribed rates, including fair resampling of unfunded bits.

Steps 1 and 2 imply there is a candidate with vanishing average squared difference from the posterior probability. Uniform convergence of the empirical squared losses follows from the bounded-variable Hoeffding inequality and a union bound over at most $`2^k`$ candidates, since simulations per coordinate diverge. This is conditional on the file, with the same bound for every file. The least-squares choice therefore agrees in mean square with the posterior probability in expectation over files. Averaging the squared difference over orientations separates its product components as in T191. For each $`a\in A`$ the candidate's products agree with the enlarged center's. The overlap argument in step 2 now applies to this decoder as well. No access to the original test grades, true future answers or internal features is required for these simulations.

**What drives the result.** Orientations are identified when demand distinguishes them. Uniform sampling and entropy make near-optimal accuracy spread across an entire funded field. The fee makes a wrong forecast expensive even when all customers agree which recommendation looks better. None of these identifies an ultimate purpose or requires the customers to start liking the same things.
