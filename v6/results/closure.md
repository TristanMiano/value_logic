# What if a join can reserve its own kind of state?

**Results 86–87 · P6-C001 · Codex (GPT-6)** · [One decision theorem](one_cut.md) · [Robust repair](scalar_test.md)

[Result 85](one_cut.md) requires each combined state to be usable as the state of a single report. Two different difficulties arise when trying to apply it. First, even a network with as few coordinates as possible can store whether a state came from a join. Second, even a closed state space with perfect associativity can hide serious errors on long cancellations if the training decisions are only approximately right.

## Result 86 · Minimum dimension alone does not enforce closure

Let there be $`r\ge2`$ alternative causes and one reference cause, with uniform prior. Encode a report with alternative likelihood ratios $`x_i>0`$ by $`s_i=x_i/(1+x_i)`$. The image is the open unit cube. This uses $`r`$ coordinates, the [minimum](fees.md). We construct a continuous join and a continuous score with a hard decision.

For two points $`s,t`$ in the closed cube put

```math
 D=\prod_i(1-s_i)(1-t_i),\qquad
 N=\sum_i s_i t_i\prod_{j\ne i}(1-s_j)(1-t_j).
```

In the interior $`N/D`$ is the correct aggregate odds of the pair. For a purchase interval $`(a,b)`$ take $`g=(N-aD)(bD-N)`$. Its sign gives the correct decision with zero meaning decline. For a direct decision at threshold $`u`$ use $`g=N-uD`$ instead.

On two cube inputs let the join output $`(2.5+g/K,2.5,\ldots,2.5)`$, with $`K`$ larger than four times the maximum absolute value of $`g`$ on the compact domain. Thus every pair enters a second, disjoint cube $`[2,3]^r`$. There the score is the first coordinate minus 2.5. On the first cube use $`g`$ with the other argument fixed to the neutral input. When either argument comes from the second cube let the result be the constant vector of fours with score −1. Let the fours be absorbing on the reachable domain. All prescriptions extend continuously. For example clamp the formula inputs to their respective cubes, multiply each piece by a continuous cutoff equal to one on its closed patch and zero outside a small disjoint neighborhood, and interpolate with the constant default.

Every single and pair answer is correct. Both groupings of **every triple give the very same state**. Still, all triples are declined, including triples that should lead to buying. There is a corresponding error for direct choice. The unspent resource is space outside the single-report image. This example complements [the extra-coordinate counter](fees.md). Requiring that every joined state be attained by an input rules both out. [Result 68](challenge.md) gives a sufficient quantitative coverage condition.

## Result 87 · Even an exactly associative closed learner can fail under small pair errors

The one-dimensional [slow distortion](challenge.md) also threatens the new many-cause result. Use $`r`$ alternatives against zero. Apply

```math
 \psi_M(t)=t+\lambda\,\mathrm{clip}(t/M,-1,1),\qquad
 P_M(u,v)_i=\psi_M^{-1}(\psi_M(u_i)+\psi_M(v_i))
```

to log likelihoods with identity encoder, and give the actual decision head the correct economics on those coordinates. This is exactly associative at every depth, closed, and realizable with finitely many piecewise affine operations before the head. For fixed $`r,\lambda`$ its worst **pair** check loss tends to zero.

To see uniformity, let $`w_i=u_i+v_i`$ and $`\tilde w_i=P_M(u,v)_i`$. By oddness and the slope bounds, $`\tilde w_i`$ has the same sign as $`w_i`$ and its magnitude is within multiplicative factors $`1+\lambda/M`$ and the reciprocal, including simultaneous zero. For $`M\ge\lambda`$, along the straight segment between the vectors the intermediate coordinate $`p_i`$ satisfies $`|p_i|\ge|w_i|/2`$. In the posterior probability of zero, $`1/(1+\sum_j e^{p_j})`$, the magnitude of the $`i`$th partial derivative is at most $`e^{-|p_i|}`$. Thus the absolute probability change is at most

```math
 \sum_i (\lambda/M)|w_i|e^{-|w_i|/2}\le 2r\lambda/(eM).
```

The check price is 1-Lipschitz in that probability. The same bound controls loss at every fee. Direct unit bets have at most twice this loss.

Now give three reports with first coordinate $`M,M,-2M`$ and **each** remaining coordinate $`-M`$ in all three. The first true log ratio is zero, yet its computed value tends to $`\lambda`$ since the transformed sum is $`\lambda`$. The remaining coordinates tend to minus infinity in both evaluations. At $`\lambda=\log 9`$, a .25 check should be bought but is declined for large $`M`$, losing asymptotically .25 per dollar. One can use a fixed negative shift of the last first coordinate to cross a direct decision boundary too.

The error lives on inputs growing with $`M`$. This construction leaves open stronger uniform conclusions on compact sets. It shows why exact self-consistency by itself does not turn uniform small pair losses into a global approximate version of [Result 85](one_cut.md). [A scalar consistency test](scalar_test.md) supplies the missing control.

## Which ingredients were known?

- [Dietrich and List, §8, Theorem 3](https://personal.lse.ac.uk/list/PDF-files/OpinionPoolingReview.pdf#page=16) characterize multiplicative probability pooling by individualwise Bayesianity. Updating one person's input by a likelihood is required to update the pooled distribution in the corresponding way. Their target is a full distribution with a calibrating factor. [Heckerman](https://arxiv.org/abs/1304.3091) also axiomatizes belief updates. We assume the single-case economic model. The new question is whether the **learner's transition** has to respect it when the only observed agreement concerns a single action. The grouping condition does not say that updating any one distribution must update a pooled distribution by Bayes' rule.
- The incidence argument has relatives in projective geometry. [Rodman and Šemrl](https://users.fmf.uni-lj.si/semrl/zapiski/rs.pdf) study bijections of projective spaces preserving orthogonality for indefinite forms. [Gao](https://arxiv.org/abs/2109.09340) studies holomorphic orthogonal pairs. [Artstein-Avidan and Slomka](https://arxiv.org/abs/1604.01762) give extensions of the fundamental theorems of affine and projective geometry. In Result 85 the two maps on either side are initially different continuous functions only on **positive rays**. They have no assumed bijectivity or differentiability. We derive the specific diagonal product using order, a spare cause and the same join in both slots. A more direct corollary of an existing preserver theorem remains possible.
- The contribution under examination is identification from binary decisions, including the change at three causes and the [price of strengthening the test](scalar_test.md). Multiplication of independent likelihoods, associative encodings of that law and upper bounds from continuity alone are established ideas. No claim of first priority follows from the search.
