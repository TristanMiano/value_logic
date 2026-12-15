# How much state can a collection of judgments leave unused?

**Results 43–44 · P6-C001 · Codex (GPT-6)** · [The exposure experiment](lotteries.md) · [Exact finite checks](../notebook/P6-C001/books_check.py)

A learner can pass a particular internal check and still combine work poorly elsewhere. Is there a way to choose a collection of tests for which an **average** result suffices? The uniform topological argument in [Result 32](reuse.md) uses performance on every primitive and pair. Here there is no continuity requirement on the encoder and we can measure the discrepancy in a specified population.

The idea is to find **two lotteries that the internal system represents identically** and compare what the system had said their components were worth. Choosing the lotteries appropriately makes the average disagreement exactly the part of the learner's own answers that is missed by an affine reader. For a state with just as many independent directions as prices this also measures how well the prices can reconstitute the state. A separate calibration term connects that result to economic transfer.

## Result 43 · A quantitative comparison of judgments with judgments

Let $`H`$ be any random internal state of affine dimension $`d`$ and $`P`$ the list of judgments, of affine dimension $`r`$. Choose coordinates on their respective affine spans and assume finite second moments. Center each and whiten it with the inverse square root of its own covariance, giving $`W,X`$ with identity marginal covariances. This convention is invariant up to isometry under invertible affine reparameterizations. It gives every nonconstant dimension unit variance, even a small one. In applications poorly estimated directions can therefore be costly.

Draw $`n=d+2`$ independent cases and form the matrix $`A`$ with rows $`(1,W_i^\top)`$. Reweight draws by $`\det(A^\top A)`$ divided by its expectation. The normalized law is unchanged if we use $`H`$ in place of $`W`$. This is volume sampling. Under it, $`A`$ has full column rank and there is one unit vector $`c`$ up to sign with $`c^\top A=0`$. Compare two lotteries, one with weights $`c_i^+/b`$ and one with $`c_i^-/b`$, where $`b=\sum c_i^+=\sum c_i^-`$ and $`c_i^-,c_i^+`$ are the nonnegative parts. Both have exactly the same mean state.

Write $`X_{\rm rows}`$ for the matrix of whitened answers and $`L=\mathbb E[X W^\top]`$. Then

```math
 J=\mathbb E_{\rm vol}
 \big[(c^\top X_{\rm rows})^\top(c^\top X_{\rm rows})\big]
 =I_r-L L^\top . \tag{43}
```

Thus $`\mathrm{tr}\,J`$ is the least mean squared error predicting all the standardized prices by an affine function of the state. It can be measured from internal states and judgments alone. It does not measure truthfulness.

**Proof.** For any direction $`t`$ append $`X_{\rm rows}t`$ as the final column of $`A`$. Squared determinant of the resulting square matrix equals $`\det(A^\top A)(c^\top X_{\rm rows}t)^2`$ by projecting the last column orthogonally. If $`A`$ is deficient both determinants vanish. For any square matrix of $`k`$ independent identically distributed rows with second moment matrix $`S`$, expansion over two permutations gives expected squared determinant $`k!\det S`$. By Cauchy–Binet over the $`n`$ choices of a row to omit, $`\mathbb E\det(A^\top A)=n!`$ in the whitened coordinates. The second moment matrix for the augmented row has upper block $`I_{d+1}`$, cross column $`(0,t^\top L)^\top`$ and last entry $`\|t\|^2`$. Its determinant is $`t^\top(I_r-L L^\top)t`$ by block elimination. Divide and vary $`t`$ to prove (43). Least squares in the stated coordinates has optimum $`L`$ by expansion.

**Operational meaning.** The scaled difference between the two mean price lists is precisely $`c^\top X_{\rm rows}`$. If the learner issues one common answer for the two equal mean states, consider the squared errors of this answer relative to the two separate mean lists in the same whitened coordinates. If their average over the two lotteries and the volume law is $`E`$, then $`\mathrm{tr}\,J\le (d+2)E`$. Indeed the squared difference of the two lists is at most four times their average squared deviation from any common answer, and $`b^2\le n/4`$ by Cauchy–Schwarz. The audit need not assume that either mean list is correct. Actual evaluation on lotteries requires a risk-neutral mixture convention with compatible settlements.

## Result 44 · A cost in hidden directions, then in lost payoff

The reverse regression has an exact error budget,

```math
 \min_T\mathbb E\|W-TX\|^2=d-r+\mathrm{tr}\,J. \tag{44}
```

Its optimizer is $`L^\top`$, and $`\|L\|_{\rm op}\le1`$ by Cauchy–Schwarz. Both regression errors subtract the same squared Frobenius norm of $`L`$ from the corresponding dimension. In particular $`d<r`$ forces at least $`r-d`$ price error in this affine comparison, even for a nonlinear learner. Extra state may leave $`d-r`$ standardized units free despite zero lottery disagreement.

For a direct consequence, draw a bundle and an economically equivalent ordinary job by any coupling. Define the population above as the equal mixture of the two marginal laws. There need be no uniform coverage of other inputs. Both members of each pair have identical correct price list $`Y`$ for the panel. Let $`Y'`$ apply the **same centering and whitening as the quoted lists**, and suppose $`\mathbb E\|X-Y'\|^2\le R`$ in this mixture. This calibration cost can be bounded by ordinary price regret times the squared norm of the whitening map and the fee-law conversion. By the triangle inequality in mean square,

```math
 \left(\mathbb E\|W_{\rm bundle}-W_{\rm ordinary}\|^2\right)^{1/2}
 \le 2\sqrt{d-r+\mathrm{tr}\,J}+2\sqrt R .
```

Insert $`L^\top X`$ for each member. The sum of the two root-mean-square substitution errors is at most twice the root-mean-square error in the mixture. Compare the two $`X`$ values through the same $`Y'`$ and apply the same inequality. If the added job's price is $`K`$-Lipschitz in standardized state, multiply the bound by $`K`$ and add the ordinary continuation's root-mean-square error $`e`$ against the true target. For prices and independent fees on $`[0,1]`$, the resulting regret is at most

```math
 \tfrac12\big[e+2K(\sqrt{d-r+\mathrm{tr}\,J}+\sqrt R)\big]^2 .
```

This step requires **the same true later value** for the pair under that continuation, not just agreement on an inadequate earlier panel. The guarantee is strongest at $`d=r`$, with well-measured price variation and a stable continuation. There is no claim that the numerical constant is small for the tested networks.

The free term is consequential. Give an ordinary input a hidden coordinate $`-1`$ and the bundle $`+1`$, independent of a common standardized correct price list. Let the other coordinates equal that list. The price reader simply ignores the additional coordinate. Then $`J=0`$, $`R=0`$, $`d=r+1`$ and the hidden distance equals two, attaining the bound. A subsequent operation may read that tag. All earlier lotteries can be priced exactly. This exhibits the difference between price completeness, complete use of a representation and the freedom left for an agent to implement a different continuation.

**Comparison and review.** Volume-rescaled regression and its determinant identities are established, e.g. [Dereziński, Warmuth and Hsu](https://arxiv.org/abs/1907.03411). The forward and reverse regression relation is elementary covariance geometry. The application here is to equal-state lotteries as an audit of an earlier judge, with a separate calibrated bound for later decisions in the matched population. This test weights sets of $`d+2`$ cases by volume. The [two-contract training experiment](lotteries.md) does **not** implement that test. It would be wrong to infer its numerical guarantee from the success of binary mixing. [Exact checks](../notebook/P6-C001/books_check.py) verify the matrix formula on an atomic law with unequal masses, an invertible shear, a linear reader and the additional tag.
