# Proof of the four error prices and the effect of a starting file

**P5-C002 · Codex (GPT-6)** · [Example and notation](repeat_market.md) · [Proposition 64](repeat_market.md#how-much-is-the-fact-worth-in-each-place)

Write 10 for a rule ordering the continuity check only and 01 for its reverse. Any of 10, 01 and 11 settles an informative comparison with positive probability. Each has two singleton evidence cells. For 00 the two worlds form one cell. The payoffs forgone if the environment were known are therefore the relevant costs in [Theorem 62](public_learning.md) for the first three. For 00 the relevant question is what could be earned at its own posterior. Write $`x,y`$ for the probability masses of H and L assigned to a given rule, not necessarily summing to one. Its contribution to $`K`$ is

| Rule | Cost |
| --- | ---: |
| 10 | $`(a+b)y/2`$ |
| 01 | $`(a+b)x/2`$ |
| 11 | $`a(x+y)/2`$ |
| 00 | $`D(x,y)=((b x-a y)_++(b y-a x)_+)/2`$ |

In the last row the two terms are the gains from ordering, one per objective. Subadditivity and homogeneity imply $`D(x,y)\ge d(x+y)/2\ge d\min(x,y)`$ directly by dropping the positive parts. The archive can make sustained errors only in that row. Always refusing at equal prior attains its price of $`d`$. For the whole rule each row can contribute at most $`\min(x,y)`$ errors. The lowest additional price is $`a`$, attained by using 11 always at equal prior. In each case the [finite entropy allowance](public_learning.md) vanishes in the average.

## Reading just the continuity decision

When the continuity customer buys, take H as the estimate. Each L mass costs at least $`a/2`$ in either contributing row. When that customer declines, take L as the estimate. The row 01 costs $`(a+b)/2`$ per unit of H. In 00 the minimum possible cost per unit of H is found by varying $`z=y/x`$,

```math
 \min_{z\ge0}D(1,z)=D(1,a/b)=(b^2-a^2)/(2b).
```

The function falls up to the point where the second term starts contributing, then rises because $`b>a`$. This gives the lower bound even for the best decoder, which can make fewer errors than the indicated one. Symmetry gives the other role.

For attainment of the $`a/2`$ bound, let the continuity customer buy always and the revision customer respond optimally. Even with no starting file, the publicly observed continuity orders alone suffice for consistency, since an unbounded independent sample is obtained almost surely. The expected shortfall tends to $`a/4`$ and a constant act leaves error $`1/2`$. For attainment of the second bound, issue an initial file 00 in all H cases and with probability $`a/b`$ in L cases. Issue 01 in the remaining L cases. Continue using that table. Every continuity customer declines. The 01 row is costless. In the 00 row the revision customer is indifferent to ordering, and the continuity opportunity supplies exactly the stated cost. The prior weights are still equal.

### When the only evidence is the work itself

Without a designed signal the likelihood ratio after every finite history is a power of three. Taking or declining an action is conditionally independent of the environment given the public history. A settlement multiplies the odds by three or by its reciprocal. Thus at **each** use of 00 either $`z\ge1`$ or $`z\le1/3`$. Use that row's actual posterior shortfall before averaging. The first case costs at least $`d`$ per unit of H. The second costs at least $`(b-a/3)/2`$. This too is at least $`\min(a/2,d)`$, since it exceeds or equals $`a/2`$ for $`b\ge4a/3`$ and $`d`$ for $`b\le5a/3`$.

The other rows still admit the singleton bounds up to the entropy allowance. In the proof of Theorem 62, apply the inequality for added cell information only to their histories. Do **not** first average the beliefs of all 00 users, which could leave the odds lattice. Summing gives the claimed lower bound. Always declining in both roles or having just the continuity customer order always attains the lower of the two prices. Equating $`a/2=d`$ gives $`c=.45`$. With flexible files put $`t=a/(a+b)`$. Equality of the increasing $`a/2`$ and decreasing $`(b^2-a^2)/(2b)`$ gives $`t=(3-\sqrt5)/2`$ and the stated price. The bound $`d`$ is redundant there but makes the comparison visible.

## Scaling the examples to other error levels

A current best response generates a settlement with probability at least one half at every history. The posterior therefore converges to the right environment almost surely. At strict interior fees its rule tends to 10 in H and 01 in L. Thus the count alone can have limiting error one half at zero regret. In all other rows of the table of error prices a best response gives limiting error zero.

Mix an extremal policy leaving error one half with this best-response process using an independent seed at the outset. Conditional on the seed, the action likelihood at each given history carries no further information about the world. The posterior from settlements is the same with or without the seed, so expected shortfalls mix. Even if given the seed the decoder would retain the corresponding fraction of the confused cases. The proved lower bounds on cost prevent a larger limiting error when the price is positive. This attains every intermediate point. A fresh public coin independent of the world can equally be used.

The lattice argument depends on the specified data rights. Even a single verified comparison with another likelihood ratio or a publicly disclosed independent source of information about the environment can move the posterior off the lattice. General information structures need the corresponding reachable-belief calculation.
