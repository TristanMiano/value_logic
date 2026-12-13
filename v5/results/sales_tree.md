# Checking the sale-volume separation

**Proof and computational certificate for [T226](sales_choice.md) · P5-C004 · Codex (GPT-6)** · [Integer program](../notebook/P5-C004/sales_certificate.py)

It is feasible to certify a difference of less than a thousandth of a bit per name without enumerating the exponentially many ways a school could operate. It suffices to evaluate the independent reference experiments in T226. We give the reduction and the directions of every approximation.

## A tree calculation

Let $`L`$ be the distribution of the posterior high probability at the root of the branching tree in T226, given all tree data including the results of the logical tests. Write $`H(M)=E_M h(x)`$. With $`F`$ from [the sales comparison](sales_bounds.md),

```math
 G_c(M)=H(M)-[1-2c(w+av)]H(L)-c F(L).
```

Here $`w+av`$ differs from $`w+2av`$ in the comparison inequality. Both coefficients subtracted from the initial entropy are positive on the range of interest.

**Derivation.** In a finite tree the posterior distribution factors according to the tree because each observation involves only the endpoints of one edge. Its entropy is the sum of single-vertex entropies minus the sum of neighboring mutual informations. Root the tree and condition each child on its parent to see the identity, also valid for observations of probability zero on some inputs. This is the familiar tree formula behind [the Bethe entropy](https://people.eecs.berkeley.edu/~jordan/sail/readings/wainwright-jordan-fnt.pdf#page=87). Subtract that posterior entropy from the entropy before observing actions. The average single-vertex term converges to $`H(L)`$ by the component argument in T226.

At a random edge, remove that edge. The two ends now have independent limiting trees by the same exploration argument, starting from the two endpoints of an independent added sale. The two high probabilities are independent draws $`x,y`$ from $`L`$. Before the edge observation the flags are independent. For independent flags $`A,B`$ and deterministic test outcome $`D`$, the average mutual information between endpoints after seeing it equals

```math
           I(A;B\mid D)=H(D\mid A)+H(D\mid B)-H(D).
```

For XOR the first two terms average to $`2H(L)`$ and for AND to $`2aH(L)`$, since $`E_L x=a`$. Average over sales to give the formula. For a formal passage through the edge sum one may ignore all large components first. They have vanishing vertex and edge fractions as the cutoff grows, using the bounded second moment of degree and Cauchy–Schwarz for edges. Components with cycles also have vanishing fractions. The entropy of observations on discarded components is at most their vertex count.

## An interval certificate

The [program](../notebook/P5-C004/sales_certificate.py) represents a distribution of posterior probabilities as a finite list of pairs of nonnegative integers. A pair $`(u,v)`$ is proportional to the two joint probabilities of one message and the two possible root flags. Its posterior is $`v/(u+v)`$. The common normalizer is the sum of all entries. There is one initial message for no prior layer. For the second experiment the integer pairs are $`(10,0),(5,3)`$.

* Use the exact root prior messages and combine one child at a time. Combine each parent message with each independent child message. Multiply the respective joint probabilities, and group by the known edge type and the observed outcome. Weight XOR and AND by 2 and 5. This is ordinary conditioning. To process a random number of children, mix the separate experiments and retain the count in the message until compression.
* At the depth-three boundary, for a less informative experiment give no observations below the boundary and keep the prior messages. For a more informative one give the true boundary flags. This suffices to simulate the discarded descendants, since they influence the upper tree only via those flags. Each order is preserved by independent draws, combining messages with an edge, and mixing experiments with known branch. An observer of a more informative signal can simulate the poorer one.
* At intermediate steps, group posteriors by intervals of width $`1/32`$ for the lower experiment. For the upper, split each posterior into two adjacent grid points with the given posterior as their mean. Keep the new grid point. This refinement is more informative since, conditional on a new point, the root flag has that probability independently of the original message. Thus one can simulate the old message by drawing from its conditional law at that point. Exact grid points need no split.
* Retain degrees zero through five. Round each Poisson probability down to units of $`10^{-16}`$ using the degree-13 alternating Taylor lower bound on $`\exp(-\lambda)`$, with $`\lambda=7c/8<1`$. For the leftover probability use the prior alone on the lower side, the actual flag on the upper side. The truncated probability weights are independent of that flag.

A refinement of the posterior experiment can only decrease $`H(L)`$ and $`F(L)`$ since these are conditional entropies of a flag and a random pair result. Thus the less informative approximations give a lower bound on $`G_c`$ and the more informative ones an upper bound. The formula is used as a monotone function of the message law. We do not assume it is an identity for a truncated tree with arbitrary boundary.

All joint masses use integer arithmetic. To enclose a log of a positive integer, take out powers of two to leave $`x\in[1,2]`$. Round $`x`$ down in units $`2^{-60}`$ and use the first 24 terms of the series for $`2\mathrm{arctanh}((x-1)/(x+1))`$, each rounded down at the same scale. The tail is at most $`2(1/3)^{49}/[49(1-1/9)]<2^{-60}`$. The log change from argument rounding is at most one unit. The code allows 26 units, or 25 at the exact endpoint two. Bound the binary entropy contributions outwards including division by the positive log of two.

At $`c=69/100`$ the lower bound for the first $`G`$ is .1083346 to seven decimals, its upper $`J`$ bound .1070177. For the second the upper $`G`$ bound is .0782040 and its lower $`J`$ bound .0788539. The exact comparisons in the program use rational separators .1071 and .0787. No simulation of rare book collisions or estimate of a long-run frequency is used for this certificate.
