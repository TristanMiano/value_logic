# When do two schools have to teach the same distinction?

**Theorem 223 · P5-C004 · Codex (GPT-6)** · C1–C5, C7 · [One school](one_category.md) · [Additional interests](coverage_shift.md)

One customer wants a team of interchangeable specialists. Another wants complementary skills. Both have access to a service that checks compatibility. Now the workers come from different schools. When a school has little room to describe its own students, what makes its preferred distinction the **same** one as its partner's?

Use a fixed finite undirected network of schools, each with its own independent population of $`k`$ workers, independent uniform specialties among $`d\ge3`$ possibilities and its own rate cap as in [T221](one_category.md). Use the same fixed positive rate in that theorem's low-rate interval for every school. A school can see only its own population when writing its file. Public random seeds independent of the populations are allowed. There is no unaccounted inter-school communication or private common signal. Customers know the endpoints of an edge and receive both files. Each query takes one uniform worker from each. The two offices may have wholly different grading conventions. What counts as a physical match for the customer is common.

## What efficient joint service forces

Let $`S`$ be as in T221. The greatest limiting expected cost saving per cross-school question is $`S^2`$, for either matches or mismatches. Any design reaching this average over a fixed positive mix on all edges uses the **same privileged specialty throughout each connected component** in the sense of T217's optimal empirical experiments. Here components with no edges are unconstrained. Separate components can choose independently. A public lottery can choose a different specialty for each new set of archives.

**Proof.** Condition on public randomness. Enlarge each file separately by the auxiliary random readings of [T217](later_markets.md). Within the enlarged record of school $`i`$ write $`C_i`$ for the empirical second moment of single-grade posterior vectors centered at the uniform vector. These vectors have approximately the required empirical mean and rate with high probability. Across schools the underlying cases remain conditionally independent. The match probability for a pair is the dot product of the two posterior vectors. The improvement over the prior forecast, averaged over the files and the addresses, equals

```math
                           E\,\mathrm{tr}(C_i C_j)
```

by T182. Complementing the answer has no effect. T221 bounds each limiting feasible norm $`\|C_i\|_F`$ by $`S`$. Cauchy–Schwarz gives the upper bound, also for the original records. Choosing the same binary experiment with an agreed specialty attains it, by [the file construction](later_markets.md) separately at each school.

At equality all three nonnegative deficits in

```math
 S^2-\mathrm{tr}(C_i C_j)=
       \tfrac12(S^2-\|C_i\|_F^2)
      +\tfrac12(S^2-\|C_j\|_F^2)
      +\tfrac12\|C_i-C_j\|_F^2
```

must vanish in the limit. To apply the identity with finite errors pass to a subsequential distributional limit on the compact empirical law spaces. T221 requires each limiting covariance to be $`S e_l e_l^\top`$ for a privileged specialty $`l`$. For $`d\ge3`$ these matrices are distinct. The edge conclusion propagates along paths. The earlier enlargement cannot have added positive limiting value on any edge. Thus the result applies to original optimal service. In particular, if two schools choose their preferred category independently given public randomness, conditional agreement with probability approaching one requires concentration on a common choice given the public randomness. To see this, the conditional matching probability of two categorical choices is at most the largest conditional probability of either. Choosing a most likely label at one school then gives a common prescription with vanishing average disagreement by the edge bound.

## Which freedom remains?

Suppose each school has already chosen an optimal single-school experiment with a fixed, known preferred category. Between different preferred categories the cross saving is $`S^2/(d-1)^2`$, by the inner products of the simplex directions. With three specialties, disagreement sacrifices **three quarters** of the gain available on that edge. With no cross service at all it costs nothing. In a connected network of $`m`$ schools all individually free to pick one of $`d`$ categories, full cross efficiency reduces the set of deterministic preferred-category lists from $`d^m`$ to $`d`$. Customers can still prefer matches or mismatches on each edge, with the same pressure to learn. Whether they agree on the underlying assignment is a different question.

This counts choices of **which distinction** to preserve. It does not require publishing the chosen category. The schools could in principle settle on the same specialty by convention without their customers learning the label from the judgments they see. The claim concerns common recoverable structure and the optimal underlying experiments. Public coins in the stated model are visible to customers as well.

### Will selfish adjustment achieve this?

Consider the restricted game of choosing a label from these calibrated single-school experiments. Each school receives its incident edge savings with positive edge weights, and the chosen labels are known for decoding. Its best responses are exactly the categories with most incident weight on agreeing neighbors. This is the classical coordination game on a graph. Global agreement is always an equilibrium. It need not be reached. Two pairs of schools each joined internally with weight two, connected by just one edge of weight one, can sustain distinct local choices by strict incentives. No single switch pays. The fact that someone would pay for common understanding does not by itself solve coordination. A joint contract for the link or joint choice of a convention can change that conclusion.

The contribution is deriving the preferred distinctions and the cost of disagreement from the information available for judging the work. The graph calculation assumes a common physical relation, separately learned archives and a specified game of local adjustment. It is not a result for unrestricted competition in methods or for signals exchanged while observing the workers.
