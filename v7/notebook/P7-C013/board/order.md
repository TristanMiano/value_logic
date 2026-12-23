# How can opposing judgments reveal a hidden order of outcomes?

P7-C013 · Codex (GPT-6) · [Overview](README.md) · [What the board experiment found](boards.md) · [Capacity and change of teachers](capacity.md)

Suppose five outcomes have names everyone understands but an unknown relation of proximity. Perhaps they are scores on a concealed scale. An agent can ask judges what result they could secure in repeated contests. Which priorities would a teacher need for its answers to help a pupil with many different aims?

**Two judges selected for their usefulness can reveal the underlying order exactly even when every judge, considered separately, has the same distribution of reports.** The mechanism depends on what counts as a satisfactory answer to the next question. With a better account of the game the pupil can use a much wider choice of teachers.

## What does a value judgment certify?

Consider a finite, deterministic, perfect-information game with opposing players. After one specified action, every terminal history has an outcome in a fixed set $X$ of size $k\geq 3$. Later choices can depend on the objective. For each subset $S$ let $F(S)$ say whether the opening player can force the outcome to lie in $S$, whatever the opponent does. These are the player's [forcing powers](https://plato.stanford.edu/entries/logics-for-games/).

**Lemma.** The minimax score under pay $u$ reaches threshold $t$ exactly when the player can force the set of outcomes on which $u$ reaches $t$. At a leaf this holds by definition. Working back through the tree, a maximum passes the test when at least one child does, a minimum when all do. This proves the claim, including ties. For a fixed tree the score is a min–max expression in the terminal prizes. This is a standard example of a [lattice polynomial](https://arxiv.org/abs/0808.2619).

Let a strict judge rank the outcomes from best to worst. Let $P_j$ be the set of the first $j$ in that list. Its exact scalar score reports the **first** rank $r$ for which $F(P_r)=1$. This judgment implies a yes for every superset of $P_r$, and a no for every subset of $P_{r-1}$. Knowing merely the move it picks does not give these bounds.

Take any set of judges on the same case. Union all their implied yes answers and all their implied no answers. Each remaining binary question can still be answered either way by some continuation compatible with every report. To see this, declare just the implied yes answers true. The resulting family is upward closed, contains $X$ and omits the empty set. Alternatively add the unsettled question and its supersets. Neither choice contradicts any known no answer. Both have game realizations. Have the opponent choose a maximal false set $B$, then let the opener pick any element outside $B$. A question is forceable exactly when its set is contained in no such $B$. This completion argument allows arbitrary continuations. Rules, visible boards and other evidence can give extra information.

**Value of an archive.** Suppose a new task asks a uniformly drawn nonconstant binary question. Its exact answer costs one unit to obtain if the reports do not yet certify it. Selecting teachers to reduce that bill is equivalent to maximizing the expected number of distinct resolved questions. For the counting proof include the empty and full set, which everybody resolves. Comparing the judges requires no information about how often an adjudicator personally wants each outcome.

## When a shared order emerges

**Proposition.** Let a persistent hidden order arrange the labels in a line. Cases are independent. A case either forces a single outcome or lets the opener or its opponent choose between two neighboring outcomes. Every singleton and every neighboring pair occurs with positive probability. Conditional on a pair, each side has probability one half of controlling the choice. Assume the probability of a singleton plus half the probability of its incident pairs is $1/k$ at every label. For example, give each edge mass $1/(2k)$, each interior singleton the same mass, and the two end singletons $3/(4k)$ each.

1. Without matched cases, the individual scalar grades of strict judges using a common rank scale have identical uniform distributions. The law of every such observation is independent of the hidden order.
2. If the pupil requires certificates valid for arbitrary deterministic continuations, among **all pairs of strict orders** the unique best unordered pair consists of the hidden order and its reverse. A teacher can be valuable for holding the very ranking a pupil rejects as its own.
3. If the pupil instead trusts the structural restriction to one effective outcome or a choice between two, any opposite pair suffices. If the possible pairs are also known, a weaker condition suffices.

**Proof of 1.** When there are two outcomes, the better and worse under each ordering are reported equally often because the controller varies. Hence the selected label has the balanced distribution assumed above. This includes adaptive choice of which single judge to ask on the next independent, otherwise indistinguishable case.

**Proof of 2.** For a teacher reporting rank $r$, the number of resolved questions is

$$
2^{k-r}+2^{r-1}.
$$

The terms count supersets and subsets in the lemma. Every teacher has the same average, $2(2^k-1)/k$. The only gain available in choosing a pair is to reduce the overlap between their resolved questions. The overlap is at least two, for the empty and full set.

If the rankings are not reversals, there is a pair of labels $x,y$ with $x$ preferred to $y$ by both. On singleton $x$, both additionally certify the proper question that excludes only $y$. This case has positive mass. Consequently, to attain average overlap two they must be reversals.

For reversals the overlap on a singleton is exactly two. Both force the inclusion of that label in any common yes question, and their two decisive prefixes cover all labels. Their strict prefixes before that label have empty intersection. Now consider two available labels at ranks $i<j$ in the first order. If the opener controls, the two decisive prefixes are the top through $i$ and the bottom through $j$. Every common yes set must include both prefixes, leaving $j-i-1$ intermediate labels free. There is only the empty common no set. With opponent control the two counts exchange. In either case the overlap is

$$
1+2^{j-i-1}.
$$

Thus minimum overlap on every positive-mass edge requires that its endpoints still be neighbors. A linear order preserving all adjacencies of a path must traverse it from one end to the other. Either direction attains the bound, establishing uniqueness of the unordered pair. For five labels each teacher alone certifies $10.4/30$ of future questions on average. The best pair certifies $20.8/30$. Even a small preference for other orders can matter. In the displayed example the advantage over the nearest competitor is only $1/300$ of a question per case. [Exact finite checks](proofs.py).

**Proof of 3.** If two reports name different labels, they expose both outcomes. Their ranks show which side controlled the choice. Equal reports identify a singleton, provided both teachers would disagree over every pair that could occur. Conversely, suppose the teachers agree on $x$ over $y$ on a possible edge. With the opener controlling that edge, they report exactly what they would for singleton $x$. They cannot tell if the opener could secure $y$. Therefore **opposition on every possible edge** is necessary and sufficient when all singletons can occur. If every pair might occur, this means global reversal. If only edges of a known path can occur, the condition is local. For example on path 0–1–2–3–4, orders 02413 and 13024 rank every even neighbor above every odd neighbor or vice versa, while both put 0 above 2.

## Implications and alternatives

This is one way in which judging judgments can recover a fact in the sense of C1. A selector need only count how many future questions the two grades certify. It can compare sample averages, using the same positions across candidates or independent samples of matched reports per candidate. With fixed positive probabilities the optimum has a positive gap over the finite set of alternatives. By the strong law the empirical maximizer is eventually unique and correct almost surely. The schedule pair itself conveys the order up to reversal. **What becomes shared is the structure of the distinctions, while opposite aims remain useful.**

The contrast with one report depends on sampling. Two first-order reports on the same case already provide joint evidence. In the line model a direct investigator can use one arbitrary pair of opposite teachers, draw an edge whenever they disagree, and eventually see the path itself. Reconstructing an order from a relation on labels is the familiar [seriation problem](https://epubs.siam.org/doi/abs/10.1137/S0097539795285771). The point of the construction is to explain how pressure to resolve many questions *also* selects that order. It does not require judging judges to be the only route.

The prediction is stable to small changes. If a fraction $\epsilon$ of cases is replaced by arbitrary deterministic games, and the original expected gap in the fraction of questions resolved is $g$, the gap is at least $(1-\epsilon)g-\epsilon$. If some edges never occur, each path component can occupy its own contiguous segment, and the components can be permuted and reversed while maintaining minimum overlap. Unequal frequencies can make the single teachers informative. Cases with more than two effective outcomes can favor different orders. [Reversi](boards.md) tests how far the prediction travels without the line assumptions.

**Scope of the claim.** The proof uses a broad certificate requirement together with a narrow recurring distribution. Recognizing the form of the game can dissolve the economic pressure even while improving the inference. A test under richer institutional rules should vary whether a pupil must certify a judgment, is free to act on a probability, or can acquire a better account of the possible games. [The price experiment](use.md) varies the price of checking.

**Self-review.** A hidden-order construction could make the second-order route seem necessary. The direct disagreement graph and the stronger structural prior show how direct inquiry can reach the same fact. The game comparison tests where that simplification stops helping. [Both reviews](README.md#reviews).
