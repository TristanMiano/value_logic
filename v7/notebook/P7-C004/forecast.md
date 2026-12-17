# Can two retrainings predict the cost of six replacements?

P7-C004 · Codex (GPT-6) · [Stakes](prices.md) · [Measurements](similarity.md)

Consider a trained founder who knows its own vector of prices $`u`$, on a fixed archive, with unit squared norm. Below use Euclidean coordinates, dividing the price vector by the square root of the number of offers. Each future learner comes with an independently drawn orthogonal projector $`P_i`$ on the archive. Restrict to one distribution for these draws, conditional on the archive and teacher design. Transfer by $`u_t=P_t\cdots P_1u`$. Two questions have operational meaning. How strong will the prices remain? How much would a founder pay to keep the original representation fully available at the end?

## A pair can miss the difference even with exact measurements

**Proposition.** The entire distribution of the angle between two independent learned lines, even together with the angle each makes with a fixed founding price, need not determine the mean squared strength after three transfers.

**Proof.** Take three unit vectors with pairwise inner product $`a`$, for any $`0\le a<1`$. Their Gram matrix is positive definite. Take the normalized sum for $`u`$. The first projection keeps squared strength $`r=(1+2a)/3`$ whichever line is drawn. Compare two populations with probabilities

```math
p=(1/2,1/4,1/4),\qquad q=(1/6,5/12,5/12).
```

The two lines coincide with probability $`\sum p_i^2=\sum q_i^2=3/8`$. Otherwise they have cosine $`a`$. In particular every statistic of those three angles has the same law. This includes squared cosine, the linear alignment of two rank-one Gram matrices (embed in a centered space if needed).

For a population with probabilities $`w`$, condition on the **middle** line. The transfers on either side multiply squared strength by factors with conditional mean $`a^2+(1-a^2)w_i`$. Thus

```math
E\|u_3\|^2=r\sum_i w_i [a^2+(1-a^2)w_i]^2.
```

The difference, first population minus second, is $`r(1-a^2)^2/144`$ since the third power sums differ by $`1/144`$. At $`a=0`$ a chain has nonzero final strength only when every line coincides. The mean after $`t`$ transfers is $`\sum_i w_i^t/3`$. At twelve the first mean exceeds four times the second. At large $`a`$ pairwise agreement can be high while the three-step difference remains strictly positive, though small.

The distinction is how often **the same** representation is easy for many others to reproduce. Named repeated types or full coordinates can reveal more than the law of a pairwise similarity. The example does not show that two complete copies contain no useful predictive information.

## Forecast the loss directly

Write $`M=E[P]`$ and $`\mathcal R(Q)=E[PQP]`$. By conditioning on the next independent projector, $`E[u_t]=M^tu`$ and $`E\|u_t\|^2=u^\top\mathcal R^t(I)u`$. For the latter identity first integrate the outermost projector in the quadratic form and iterate. Hence

```math
E\|u_t-u\|^2=1-2u^\top M^t u+u^\top\mathcal R^t(I)u.
```

This is the forecast to compare to a fixed fee for complete retention, in the [information and receipt model](prices.md) with the correction available either way. If the absolute forecast error relative to the true conditional mean is $`e`$, the excess expected loss of this choice is at most $`e`$. It vanishes unless the fee separates the forecast and the truth, then equals the distance from truth to the fee. Choosing a fixed number of priorities for protection incurs excess loss at most the sum of the absolute errors on the symmetric difference of the chosen and optimal sets. Subtract the predicted total of the optimal set from that of the chosen set, which is nonnegative.

**From observed fits.** With at least $`t`$ independent candidate spaces we can estimate either target by averaging its value on all *ordered* distinct $`t`$-tuples. Each tuple has the deployment law. Symmetrization gives an ordinary unbiased U-statistic. For a new independent chain its expected squared prediction error cannot exceed that from a single random order of the same observed fits, by convexity. It can still be poor with few fits. Counting permutations as new independent samples would exaggerate precision.

Sampling with replacement from the same bank instead computes the exact finite empirical version of the two operator moments. It can be useful with fewer observations. Consecutive identical copies cause no new loss in a projection. Even among distinct indices the underlying spaces may legitimately coincide. At two steps the expectation of a with-replacement estimate of strength based on $`m`$ iid fits exceeds the target by $`(E\|u_1\|^2-E\|u_2\|^2)/m`$, by splitting on index coincidence. This alone gives no general order for errors at longer horizons.

**Review.** [Round assessment](assessment.md) distinguishes a counterexample about angular summaries, established projection and estimation identities and the empirical value of additional independent retrainings. In particular an unbiased forecast need not minimize decision loss.
