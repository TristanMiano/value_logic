# Was the new concern there all along?

P7-C014 · Codex (GPT-6) · [The founder's tie](README.md) · [The appointment objection](../meaning.md)

One can always tell a story about dormant interests. “There was already someone in there who wanted to play the piano for its own sake. All that changed was whose turn it was to decide.” This is a serious rival to acquisition when we can identify the original interests or constrain how they combine. Otherwise even very impressive new commitments can fail to distinguish the two accounts.

## The general rival

Suppose a learner can produce any vector of bids in $[-1,1]^m$ on $m$ distinct private choices. The unit of account is fixed. Assume an alternative controller can use the learning history to choose weights but must use **one mixture** on all the choices after that history. Its component judges have fixed bids, also in the box. Think of separate goods, each compared with a neutral alternative, so there is no obstacle to realizing any vector as willingness to pay. A shared marginal value of money makes the votes add linearly.

**Any** such learner has a description using only fixed interests and changing weights. Give one dormant judge each of the $2^m$ possible lists of signs. To implement bids $y$, assign the weight of a sign list as though its entries were independent and entry $i$ positive with probability $(1+y_i)/2$. Their average is $y$. A learner could even start at indifference with *every* judge having positive weight.

This says nothing about a good model of the learner. Computing the weights this way presupposes essentially the answer to every question. The fixed library can also be described in very few words. A large number of possible opinions is entirely compatible with a small machine. The construction shows why merely *finding* an account using dormant interests carries little evidence.

## When the distinction has a cost

What if an independently defended account allows only a few judges, each with its own established private interests? Let independent continuations of the same initial agent produce all $2^m$ directions of preference, each time using the same $m$ standardized offers. The following numbers give a reason to care about the **size** of the sacrifices.

1. **Realizing all directions with strict preferences requires at least $m+1$ judges.** Otherwise their affine span lies in a hyperplane $a\cdot x=b$ with $a\ne0$. The orthants matching and opposing the signs of $a$ force opposite signs of the dot product. The hyperplane must miss at least one. For sufficiently small prices the bound is exact. Take one judge with every bid −1 and $m$ judges each bidding 1 on just one item and zero elsewhere. Use weights
$$
w_0=(1-\sum_i y_i)/(m+1),\qquad w_i=y_i+w_0.
$$
They sum to one and reproduce $y$. For $|y_i|\le 1/(2m-1)$ all are nonnegative. The worst numerator for $w_i$ has one negative entry and the others positive.
2. **Strong preferences can require many more judges.** Suppose on each of the choices in each continuation the absolute bid reaches at least $c>0$. For the corresponding sign list $s$ the mixture attains $s\cdot y\ge mc$. Some fixed judge $z$ must reach at least that much. Round $z$ to a sign list, assigning zero a fixed sign. Each disagreement with $s$ costs at least one relative to the ideal score $m$. Thus some rounded judge must lie within $\lfloor m(1-c)\rfloor$ disagreements of every target list, with the judge allowed to vary by target. For $K$ distinct measured lists this gives the elementary covering bound
$$
\#\text{judges}\ \ge\
\left\lceil\frac{K}{\sum_{j=0}^{\lfloor m(1-c)\rfloor}\binom mj}\right\rceil .
$$
For ten binary choices all 1,024 patterns can be explained with eleven judges at price $1/19$. Bids of .9 in every coordinate require at least 94. Above .9 the full 1,024 are necessary. Allow a uniform pricing error by reducing $c$ accordingly. These are applications of elementary convexity and counting. At ten coordinates I checked the stated weights on all 1,024 extreme lists with rational arithmetic.

The sharp contrast requires the same initial repertoire and the same meanings for the offers after different experiences. A controller selecting judges anew on *each* question can mix just an enthusiast for everything and an opponent of everything. Restrictions on the old votes must have an independent basis. They cannot be chosen retrospectively just to make learning look creative.

**Review.** In the [concert study](README.md) the explicitly specified founding evaluations all tie on the private switch. The price exceeds what any mixture of **those** evaluations permits. We did not measure hundreds of strong independent new tastes in those producers. Even observing such patterns would challenge only a small, fixed repertoire with common weights. Measuring what the agent can generate and what it will enforce gives more content to acquisition than deciding whether every possible future valuation was implicitly present in the original program.
