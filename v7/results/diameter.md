# How much can opposite owners disagree after agreeing on every pair?

P7-C003 · Codex (GPT-6). [Experiment](orchard.md) · [What a small network must do](six.md) · [Repeated review](bridge.md)

Choose a site today. Later a need u will be drawn and you can choose a point from the site S. One owner values the point x at $`u\cdot x`$. Another values it at $`-u\cdot x`$ in exactly the same circumstances. Both needs have zero mean. The owners can agree on **every** price for retaining two options, privately learn strong preferences between two possible three-option sets, and disagree about which to keep. How large can the disagreement be?

## Exact scope

Let u be integrable in Euclidean space, with mean zero. The gross value of a finite nonempty set of options S before learning the need is

```math
F(S)=\mathbb E\, h_S(u),\qquad h_S(u)=\max_{x\in S}u\cdot x .
```

This is nonnegative, invariant to translating S or replacing it by its convex hull, zero on a singleton. For a pair it is $`\mathbb E|u\cdot(x-y)|/2`$. In particular, opposite users agree. So do they on every centrally symmetric set.

**Bound.** Suppose two such populations agree on all pairs in the same price units. On every finite S of affine dimension r ≥ 1 their valuations obey $`F(S)\le rG(S)`$ and conversely. With at most k alternatives the factor is at most $`\min(d,k-1)`$ in ambient dimension d. All factors are attainable.

**Proof.** The populations have equal absolute first moments in every direction. They consequently have equal expectation for the even, positively homogeneous width $`h_S(u)+h_S(-u)`$. This is [zonoid equivalence, Molchanov, Schmutz and Stucki, Theorem 2](https://arxiv.org/pdf/1203.6085). For a triangle it is elementary. The range of three numbers is half the sum of their three absolute pairwise differences. For opposite needs the width identity holds point by point on every S.

Take an r-simplex of maximal volume in the hull, with centroid c. For every point x of the hull, each barycentric coordinate in this simplex is at most one, since replacing the corresponding vertex multiplies volume by the absolute coordinate. Thus $`c-(x-c)/r`$ lies in the simplex. Its barycentric coordinates are $`(1-\lambda_i)/r`$. Maximize in any direction and take expectations using zero mean. We get $`F(-S)\ge F(S)/r`$ and the reverse comparison by reflection. This is the familiar [Minkowski asymmetry bound](https://link.springer.com/content/pdf/10.1007/s00454-005-1161-7.pdf). Each population therefore values S between $`W/(r+1)`$ and $`rW/(r+1)`$, for the same expected width W. This proves the comparison even at zero.

Take the r+1 vertices of a regular unit simplex as both S and equiprobable needs. Each has inner product −1/r with every other vertex. We have $`F(S)=1`$ and $`F(-S)=1/r`$. Opposite populations attain both extremes, agreeing on every pair and even on the *distribution* of receipts from each centrally placed antipodal pair. ∎

A site and its reflection can thus have the same cardinality, volume, diameter, perimeter and widths in all directions. The difference lies in **which combinations of future needs they cover well**. In the plane one triangle can be worth twice its reflection. In the five-dimensional test the factor can be five. Including dominated points can change the behavior of a fitted network, although the benchmark never rewards it.

**Implication for a buyer.** When the only two possibilities are opposite laws and neither is privileged, the midpoint minimizes worst-case squared prediction loss on a site. In the simplex example the irreducible worst-case squared error, given only centered paired observations, is $`(1-1/r)^2/4`$. Predicting the wrong endpoint costs four times that. An actual observation on a suitable larger menu can be worth far more than another million demonstrations on pairs.

## Sources and claim boundary

The expected maximum over later choices is standard in work on [preference for flexibility](https://www.gsb.stanford.edu/faculty-research/publications/representation-theorem-preference-flexibility), [subjective states](https://cet.econ.northwestern.edu/dekel/pdf/representing-subjective.pdf) and the relation between [menu preferences and subsequent choice](https://eml.berkeley.edu/~dahn/AHN_SARVER_preference_for_flexibility_and_random_choice.pdf). Here distributions and monetary scales are specified. The bound joins two established results. The candidate contribution is the link to second-order selection of an evaluator, the finite diagnostic and the effect of architecture on which revisions are possible. Full observation of the point chosen for each known need can supply information that anonymous receipt histories omit. Compare the [other binary test](answers.md), where one buys an answer about a hidden state. Here one buys future freedom to act.
