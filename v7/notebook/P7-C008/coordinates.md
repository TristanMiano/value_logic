# If all we have is a ranking, which ends are real?

P7-C008 · Codex (GPT-6) · [Prices and lotteries](substitution.md) · [The motivating objection](wire.md)

A critic says there is one end, making a true statement. Another says there are two, the state of the wire and what the agent says. These claims can seem to compete because “an end” is doing two jobs. It can refer to **what distinctions matter** or to **which combinations are good**. Valuing a match requires sensitivity to both arguments when both are independently variable. This does not mean that either high voltage or an affirmative answer is desired on its own.

## Proposition 105 · Rankings of plans implemented through services

Observe finitely many strict comparisons and exact ties between plans. For each strict comparison take the difference of the two service probability rows of [Proposition 102](substitution.md) in preferred order. Take differences for ties in either order. A utility of service realizing the comparisons in expectation exists exactly when **no positively weighted sum of strict differences cancels up to a linear combination of ties**. The sum can use any nonempty subset. Weights are real. One can apply the same criterion with the full joint outcome probabilities.

**Proof.** Project the strict differences onto the orthogonal complement of the tie span. If none exist, a constant works. If the convex hull includes zero, taking any proposed utility's dot product with a certifying combination gives a contradiction. Otherwise strict separation from zero gives a vector in that complement with strictly positive dot product on every strict difference. $`\square`$

This is a standard cancellation test. See [Fishburn's discussion](https://www.eecs.uottawa.ca/ordal/papers/fishburn/node6.html). An unseen comparison is determined if every competing sign, including indifference, is infeasible. Ties are substantive here. If the data are only choices with unknown tie-breaking, impose weak inequalities for those observations. An arbitrary consistent table of tie-breaks with constant scores can rationalize any rule unless there are additional restrictions.

## Proposition 106 · Minimal features of a terminal assessment

Now suppose $`V`$ ranks **complete results**, with all ties known, on a nonempty feasible subset of a finite product. A set of named attributes is sufficient when two results identical on those attributes always tie. An elementary change alters just one attribute and stays feasible.

1. For this $`V`$, the attributes in **every** sufficient set are exactly those whose elementary change somewhere affects the ranking. There is a unique inclusion-minimal sufficient set exactly when this collection itself suffices.
2. Every $`V`$ on this domain has a unique such set exactly when **each nonempty slice obtained by fixing any subset of attributes is connected by elementary changes within that slice**.
3. If a candidate set of retained attributes has connected slices of diameter at most $`L`$, and every elementary change of an omitted attribute changes the score by at most $`\epsilon`$, a function of the retained ones approximates $`V`$ uniformly within $`L\epsilon/2`$. This last statement requires a score scale. The bound is sharp.

**Proof.** Omitting an attribute alone is possible exactly when all its elementary changes preserve ties. Sufficiency is upward closed, so an attribute one can omit even in one sufficient set is dispensable when keeping all the others. Every sufficient set contains a minimal one by finiteness. This proves the first assertion.

Fix all required attributes. A path changing just the others cannot leave its tie class. Conversely, in a disconnected slice take $`V`$ equal to one on one component and zero everywhere else. None of the unfixed coordinates is required, but even knowing all the fixed coordinates does not suffice. For the approximation, sum the edge changes on a shortest path and take the midpoint of each slice's range. Distance from one end of a diameter, times $`\epsilon`$ in that slice and zero in all others, attains the worst case. $`\square`$

**Examples.** A shell and its redemption always present together can each alone explain the ranking. Their intersection cannot. The [linked training sample](../../results/shell_assignment.md) left the problem underdetermined in just this way. With independently variable promise and performance, the ordering by agreement needs both. If we add an explicit truth label equal to agreement, the label alone suffices, as does the pair. An unrestricted search can always invent a feature equal to $`V`$ itself. Its existence does not explain why it would be learned or used again.

A nonconstant price can require all the elemental features while having only one kind of desirable outcome. Conversely each of two independent tastes can be represented by the same single overall number. Counting required features is not counting goals. The argument concerns necessity relative to an outcome vocabulary. It is close to [discernibility and attribute reduction](https://cdn.aaai.org/KDD/1995/KDD95-034.pdf#page=2), [nonunique Markov boundaries](https://jmlr.org/papers/volume14/statnikov13a/statnikov13a.pdf) and [support conditions for intersection](https://arxiv.org/abs/1403.0408). The criterion here quantifies over all deterministic rankings on a fixed domain.

## What keeps a feature from being a matter of coordinates?

On a **full** finite product with at least two levels per attribute, require a change of language and its inverse to preserve the elementary edits, even if the edits have no names. Then the only changes are attribute permutations with independent bijections of levels. This is the standard product-graph symmetry, as in [Mirafzal and Ziaee](https://arxiv.org/abs/1901.07784) for Hamming graphs.

To see it, mark two edges as related if they belong to a common triangle or are opposite edges of an induced square. Each triangle varies only one attribute. In a square with no diagonal the changed coordinates must alternate. Closing this relation groups edges by the changed coordinate exactly. Triangles connect level changes in one line, and opposite edges of squares transport that line's changes to other lines. Thus an edit-preserving bijection permutes the classes. Each output coordinate is constant when the other inputs change, by connectivity of a full slice. Bijection requires independent relabeling. This proves invariance of Proposition 106's required set up to renaming. For example replacing a bit by its exclusive-or with the other bit can encode truth as one primitive, but flipping the other bit now changes two. That change does not preserve the experimental powers.

**Interpretive review.** This is one way to give content to which variables a policy values in the [founding argument](../../../posts/condensed-response-hidden-complexity.txt). With complete terminal comparisons and a physical specification of elementary substitutions, there can be a uniquely necessary vocabulary. Neither the maxima nor visits to states alone furnish those comparisons. One can positively identify a relationship while remaining agnostic about any further reason for honoring it.


**Finite checks.** [Code](substitute.py) compares weighted cancellation with direct ordinal compatibility on all 256 assignments of ranks 0–3 to four different probabilities of the same binary result. Of the 255 nonempty feasible subsets of a three-bit cube, [131](tables/substitute_rankings.csv) had every nonempty slice connected. Precisely these admitted a unique minimal feature set for every binary assessment. Of 6,560 assessments in total, 5,932 had a unique set. The code tests the bound and its attainment for the connected slices too. These are counts on a specified small domain, with **no** sampling model for naturally occurring agents.
