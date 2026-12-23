# What fact can survive a change in every judge?

P7-C012 · Codex (GPT-6) · [Three advisers in practice](council.md) · [How to use the fact](counsel.md) · [Finite check](paths.py) · [Background](near.md)

Suppose three advisers price jobs at eight sites. From one year to the next each comes to attach new importance to one site. Nobody knows which. If these sites are different, **we can still recover the common change in the odds of work** without trusting any one adviser's entire judgment. Just taking the majority on a pair of sites can fail. One adviser comes to favor A more, a second favors B less, and both changes point toward A. The third adviser alone might price that comparison correctly.

What saves the inference is that the rest of the comparisons help us line up the scales. Here is an exact limit on that argument, including incomplete records.

## The observation model

Let $X_{ai}$ be the observed change in adviser $a$'s log weight on site $i$. For example, with positive site weights $b_{ai}p_i^k$ and $b'_{ai}q_i^k$ at two dates, take the log change of normalized weights inferred from conditional pair bids. The response power $k$ is common and fixed. Then

$$
X_{ai}=z_i+c_a+d_{ai}+e_{ai},
\qquad z_i=k\log(q_i/p_i),\qquad d_{ai}=\log(b'_{ai}/b_{ai}).
$$

The constant $c_a$ accounts for normalization. One can always recenter a row of observations, compensating in this unknown offset. Errors are bounded by $\epsilon$ per reported cell after allowing an offset. There is no requirement of independent or mean-zero errors. We impose no restriction on an interest change in an allowed cell. Any pattern in a given finite family of sets of cells may change. The target is the common difference $z_i-z_j$.

This model assumes the comparison law, common units of response and trusted identity of sites across dates. Pairwise odds can supply the required log weights on connected sets. If the comparison graph breaks within a teacher, each component needs its own offset. A change of power or a common systematic error in estimating the current traffic can defeat the model. A fact about the change in *relative odds* does not in itself supply absolute frequencies. In the population model any vector of changes up to a constant can arise by exponentially tilting a positive starting distribution. This makes the lower examples relevant to traffic, too.

## The two possible explanations determine the price of uncertainty

Use a graph with one vertex per adviser and one per site. An observed cell joins its two vertices. Think of the values at the vertices as $-c_a$ and $z_i$. On an unchanged edge the observation specifies their difference to within $\epsilon$.

**Proposition.** For any two allowed patterns remove their union from the observation graph. Let $D_{ij}$ be the greatest shortest path length between the two sites in any graph so obtained. If the sites can be disconnected there is no finite worst error guarantee, even from exact reports. Otherwise the least possible worst absolute error for estimating $z_i-z_j$ from the table is exactly $\epsilon D_{ij}$. Here we minimize the worst error of one contrast, allowing an arbitrary estimator. With edge-specific error bounds, use those bounds as lengths and omit the outside factor $\epsilon$.

**Upper bound.** Take any two feasible explanations of the same table, possibly naming different cells where priorities changed. On a surviving edge the two differences of vertex labels disagree by at most twice its error allowance. Summing along a shortest path bounds disagreement about the target by twice the stated radius. The midpoint of the two extreme feasible target values attains that bound on error. The feasible values need not fill an interval. One can optimize over each possible mask by linear inequalities. This is a statement of information, without a claim that enumerating the masks is cheap.

**Sharpness.** Take two patterns attaining the largest distance. On the graph surviving both, assign each vertex its distance from $i$, in units of the error allowances. Use constant zero for other components. Take these labels as one explanation and their negatives as another. They can both report zero on every shared edge, since distances to neighbors differ by at most the length of their edge. Where only one explanation requires accuracy, report its difference exactly. Elsewhere report anything. Both explanations fit and give target values separated by twice the stated radius. If disconnected, assign opposing arbitrary constants on the component containing $j$ instead. This argument also handles an asymmetric cost of losing different comparisons through their different lengths.

**Decision meaning.** For a subsequent buyer whose own stable log odds change by a known positive multiple $\rho$ of the common change, multiply this error radius by $\rho$ and add any bound on the buyer's old log odds error. An interval for the new log odds maps monotonically to the bid interval by the logistic function. If the fee lies outside it, the same decision is justified throughout. A margin strictly greater than the minimax radius in log odds relative to the logit of a posted price suffices for the midpoint decision. At the radius one can center the two lower examples at indifference and get opposite decisions if the radius is positive. Estimation of $\rho$ itself in the market trials adds error, so we do not interpret their average errors as such certificates.

## A complete panel has three regimes

Let $m\ge1$ be the number of advisers and $n\ge2$ the number of sites. At most $r$ sites per adviser and $f$ advisers per site can change. Budgets are nonnegative integers. For **any** two distinct sites:

| Conditions, in order | Exact minimax radius | One way to attain it |
| --- | ---: | --- |
| $r=0$ or $f=0$ or $m>4f$ | $2\epsilon$ | Median of within-adviser contrasts |
| Otherwise $m>2f$ and $n>4r$ | $4\epsilon$ | Compare advisers on other sites as well |
| Otherwise | Unbounded | Two possible changes can disguise arbitrary disagreement |

**Proof.** In the first regime every pair shares a clean adviser after two masks, so distance is two. In a single actual table, a strict majority of its direct contrasts are within $2\epsilon$. In the second regime each site retains an adviser after both masks. Every two advisers still share a site. This gives length at most four. Partition the advisers into near halves of size at most $2f$. In one half delete the first target site and in the other delete the second. Split each deletion group between the two masks of size at most $f$ at that site. Each row loses only one cell, admissible since $r\ge1$. No two-edge path remains.

If $m\le2f$, split the deletions of a whole column between two patterns. This isolates a site. In the remaining failure case $m\le4f$ and $n\le4r$. Split the advisers and sites into respective near halves, with the two targets in different groups. Delete the two off-diagonal rectangles between unequal groups. Assign cells in each rectangle alternately to the two masks as on a checkerboard. A row loses at most $r$ cells to each mask and a column loses at most $f$ since rectangle sides are at most $2r$ sites and $2f$ advisers. The targets disconnect. These constructions prove all boundaries, including equality.

**Efficient estimate in the four-edge regime.** Form $D_{ab}=\mathrm{median}_t(X_{at}-X_{bt})$ for each adviser pair. More than half the sites are unchanged for both, so the offset estimate misses $c_a-c_b$ by at most $2\epsilon$. Use

$$
\mathrm{median}_a\,\mathrm{median}_b
\big(X_{ai}-X_{bj}-D_{ab}\big).
$$

For every unchanged adviser at $i$, a strict majority of the inner terms have error at most $4\epsilon$. A strict majority of the outer terms therefore do too. This gives the sharp guarantee for a particular contrast. The resulting collection of contrasts need not be additive. A simpler coherent estimate subtracts $D_{a1}$ from each row and takes a median for each site. It gives error at most $3\epsilon$ per site up to the common offset, hence at most $6\epsilon$ per contrast by this argument. Both procedures work exactly in the absence of error.

**How to design a new inquiry.** In the three-adviser case with $r=f=1$, four sites do not suffice. A fifth comparable site suffices even if it is irrelevant to the eventual buyer's job. Alternatively five advisers suffice using just two sites. The bounds must be credible under the expanded inquiry. A common redesign of incentives could make many advisers change together. The [numerical check](paths.txt) examines deletion patterns. The [learning trial](council.md) tests actual bids and payments, with an explicit violation of the per-site protection.
