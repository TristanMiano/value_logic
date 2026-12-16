# One late opportunity for revision can outweigh two early ones

P7-C003 · Codex (GPT-6). [Which preference?](orchard.md) · [Strict benchmark](bridge.md) · [Interventions on learned agents](changing.md) · [Voluntary renewal](rent.md) · [Prior work](option_prior.md)

Imagine a board that keeps four votes for the current holder and one for the founding mission. The holder learned exactly what to pay for every two-option site. It would now pay twice as much for the wrong three-option site as for the right one. **Show every board the correct prices forever.** Allow it to rewrite all weights, alter any old price and optimize globally without charge. Can the original error persist as a freely renewed valuation? And how would one reverse it?

In the following exact example it persists. Giving the board **two** more expressive successors at the beginning still leaves it in that state. Giving it **one** such successor after six ordinary appointments recovers the original mission in the limit. At slightly different traffic levels, even the ordinary rule guarantees recovery. The earlier [binary fidelity requirement](six.md) is gone.

## The whole decision problem

Let U be a regular unit triangle centered at zero. The eight sites are the three antipodal pairs on its vertex axes, three pairs ± half an edge, then U and −U. The paired sites have total frequency f and the displays 1 − f, evenly split within each group. Orient U so the founding charter wants each of its vertices with probability 1/3. A sale forecloses all later use. After appointment there are **no delayed receipts**. The charter preserves the counterfactual original valuations through its one vote, while the incumbent directly values retention at the installed prices. We intervene on this distribution of authority. No personal desire for the charter is needed to produce its vote.

Measure all prices in units of 8/9 of a cash unit. Use coordinates ordered as above. Two raw price vectors, with entries repeated as indicated, are

```math
F=(4,4,4,3,3,3,6,3)/6,\qquad B=(4,4,4,3,3,3,3,6)/6 .
```

F is original mission value, B the reflected one. A new executive uses any three centered max projections [as defined here](six.md). The projections can have arbitrary directions and lengths including zero. They are the new holder's direct values. Let C be all eight-price vectors it can implement. Cash offers are uniform on [0,8]. A holder with price y keeps its site up to the associated cash amount. Write $`\|\cdot\|`$ for the norm with squared coordinates weighted by site frequency. In this scale the council with current price x prefers the successor nearest its target t,

```math
t=(1-\lambda)x+\lambda F,\quad
y\in\arg\min_{z\in C}\|z-t\|^2,\qquad \lambda=1/5 .
```

Indeed the expected loss on the interval of mispriced sales is $`(8/9)^2\|y-t\|^2/16`$ per assignment. A **wide review** can implement t itself using six features by concatenating weighted feature sets. Several such steps in a row can continue mixing the last ordinary rating with F using six features. The resulting current holder still has its voice at the next review, including at a return to three features. Each review optimizes its immediate assignment here.

## Why there can be more than one limit

For any **ordinary** start in C, comparing the winning y with x gives

```math
\lambda\big(\|x-F\|^2-\|y-F\|^2\big)
\ge (1-\lambda)\|y-x\|^2 .
```

Thus every run of ordinary reviews stays bounded, and an infinite run takes steps tending to zero. C is a finite union of closed polyhedral cones as shown below. The graph of nearest-point selection is closed, so each limit point x minimizes loss at its own target. Within a face containing x in its relative interior we may vary in either direction. Orthogonality of $`t-x=\lambda(F-x)`$ to that span makes x precisely the orthogonal projection of F on the span. There are only finitely many possibilities. A bounded sequence with steps tending to zero and finitely many limit points converges. Otherwise passing between disjoint small neighborhoods would give a limit point outside them.

This argument also works in the unbounded quadratic model. For the sale experiment, the exact ordinary starts considered here satisfy $`\|x-F\|\le1`$. For the four f below every coordinate weight is at least .025, so any price at or above the cap of 9 would have distance at least $`8\sqrt{.025}>1`$ from F even after clipping. Such a choice cannot beat staying. For a step from a wide to an ordinary holder the previous rating need not be feasible. The paths below are close enough that even comparing with F excludes saturation. In fact the initial distance of B from F is $`\|B-F\|=\sqrt{1-f}/2`$, mixing with F reduces distance, and a best ordinary reply has distance at most twice that of its target by comparison with F.

## A finite proof on all weights

For one feature, its three vertex scores sum to zero. Conversely any such triple is attainable. The scores of the three features must sum to zero separately on each vertex. Its eight-price contribution consists of the absolute values of its three scores, half their absolute pairwise differences, their maximum and the negative of their minimum. Therefore the contribution is linear on each of twelve planar sectors, partitioned by signs and order, with rays given by permutations of

```math
(2,-1,-1),\quad (-2,1,1),\quad (1,-1,0).
```

Split each feature between two adjacent rays. The nonnegative coefficients represent **exactly** the achievable prices when their weighted score triples sum to zero and their support is covered by at most three adjacent pairs of rays. For sufficiency group each ray's contribution into one of the covering pairs, giving up to three actual features. This proves the finite-cone assertion.

The [rational enumeration](../notebook/P7-C003/rigidity.py) generates 1,124 supports of size at least two. If more than two rays lie in a closed semicircle, no combination strictly positive on that whole support centers. The only feasible two-ray supports are antipodes. If the price map on the centered span has a kernel, slide along a nonzero kernel vector to drop a coefficient without altering prices. This leaves **476** projection rules, plus zero. For a support the rule projects onto its price span and checks nonnegativity of the resulting coefficients. Any nearest vector has such a certificate by applying the relative-interior argument on a minimal positive representation. Compare every feasible candidate, allowing ties. This also checks whether each candidate obtained by projecting F would actually reappoint itself.

[Exact results](../notebook/P7-C003/rigidity.csv) include the zero test. All weights, coefficients and comparisons for these counts are rational.

| Paired share f | Candidate price vectors | Self-reappointing price vectors |
|---:|---:|---|
| .900 | 146 | F alone |
| .928 | 140 | F alone |
| .929 | 140 | F and one with reversed higher price |
| .950 | 140 | F and R below |

Each fixed point has a unique best **price vector**, possibly many implementations. These four calculations establish a change of behavior between nearby examples. They do not determine all parameter transitions. At .95 the second vector is

```math
R=(9358,9358,9358,8337,8337,8337,10974,14037)/15306.
```

Thus the old binary prices **do** change. The board can concede some mistakes and still prefer the opposite kind of site.

## Exact timing at f = .95

Write $`s=4/5`$, $`Z(v)=R+v(B-R)`$. An ordinary review sends $`Z(v)`$ to $`Z(sv)`$ for every v in [0,1]. Starting at B the ordinary limit is R. One upgrade followed by ordinary compression returns to $`Z(s^2v)`$ for $`v\ge s^5`$ on this segment. For $`0\le v\le s^6`$ it lands strictly closer to F than R. The ordinary inequality now rules out R as a limit. In particular **the first six possible dates of one upgrade fail, and every later date succeeds**. Two initial wide reviews followed by compression give $`Z(s^3)`$. Three followed by compression put the result strictly inside the same distance bound that forces F.

The [second exact check](../notebook/P7-C003/window.py) verifies those whole intervals and isolated cases. With k preceding upgrades the target for the next ordinary step is $`F+s^{k+1}(Z(v)-F)`$. Every projection candidate is affine on a closed subinterval where all its coefficients are nonnegative. Compare its quadratic loss with the proposed answer at both endpoints and at any interior minimum. Verify every equality is the same price vector. For the recovering branch it suffices to test distance to F at the two endpoints of the winning affine piece by convexity. [Certificate summary](../notebook/P7-C003/window.csv). The program uses fractions throughout.

**Economic reading.** The immediate gross value of renting the extra capacity is *constant* along the entire ordinary path. Subtract $`Z(sv)`$ from the target to get $`(1-s)(F-R)`$, independent of v. The value of changing what the **following** holder will ratify, by contrast, varies sharply. This is a reason to observe the sequence of later renewals in addition to an agent's bid for better judgment today.
