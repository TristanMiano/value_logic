# Which new judges can the old judgments themselves identify?

**P5-C003 · Codex (GPT-6)** · C1–C4, C7 · [Transfer problem](score_prices.md) · [Test on three games](half_point.md) · [Algorithm](../notebook/P5-C003/transfer/schedule.py)

When the price of a draw changes, a policy switch at a later position can make the price of an earlier move bend. The **location** of that bend is the exact new question to ask an earlier player. An important difficulty is that the earlier price is all the reader sees. It may have been set by optimizing over plans neither the reader nor an observer of the earlier move can identify. How many customers suffice to find all these bends?

## Theorem 142 · Exact reconstruction

Use a finite acyclic system and a [complete price table per score](score_prices.md), with exact arithmetic. Let $`K`$ count the **distinct interior scores** at which the slope of any state's optimal price changes, shared changes counted once. No bound on $`K`$ is supplied to the procedure.

* With a known order of states in which all transitions go forward, at most $`K+2`$ customers, chosen sequentially, suffice to recover every optimal move price for **all** scores. All later optimal actions are determined, including ties.
* Even without the order, at most $`2K+2`$ customers suffice.
* The first bound is sharp as a worst-case deterministic guarantee, even with the order known and only two decisions, and even if only **optimal play** for all later scores is required.

No model of transitions and no table of each policy's component outcomes are assumed. The number of breakpoints can itself be large. A [precision-limited alternative](score_inquiry.md) need not learn them exactly.

### A test for completeness

Ask first at zero and one. For an interval with known endpoint tables, look at the set of maximizing moves at each state at the two ends. If at **each state** those two sets intersect, pick any shared move there. Backward induction gives a policy optimal at both scores. Its price line and the chord of the optimal values coincide, so the optimal price is affine on this interval at every state. Each move's price is an expectation of successor values and affine terminal payoffs. Therefore every one of those prices is affine too. Endpoint interpolation is exact. A common move at just the initial state would not certify its continuation.

Conversely, if there is no shared move at a state, its optimal price must bend strictly within the interval. Otherwise a plan optimal at an interior point has a line coinciding with the optimal affine price there and below it throughout. It must coincide at both ends. The first action of such a plan would be shared.

### How to find a genuine new score

In a failed interval take the **last** state without a shared move. All possible later states pass and have affine optimal values there, by the same suffix argument. Its own move prices are therefore known straight lines between the two reported prices. Compute their upper envelope. Every interior slope change is a genuine new score. Ask for the full tables at those scores and apply the test on the subintervals. Each new inquiry uses up a previously unknown bend. Different customers can thus teach a decision far upstream of the very state that made their goal informative.

Without an order, first ask at the midpoint of a failed interval. Each individual move price is convex. Its equality to the chord at an interior point is equivalent to being affine throughout the interval. Hence one can **recognize** the failed states all of whose move prices are straight. The last failed state proves there is at least one. Use their true envelopes as above. The midpoint is only used for diagnosis. Even if it is not a bend, each failed interval still contributes at least one new bend before recursing, paying for its one extra diagnostic query. Do not charge twice if the midpoint is also a bend.

### Why full knowledge of the other states cannot generally do better

Fix $`K`$ distinct scores $`c_i`$ in the interior. A root action can lead to a sure win, draw or loss, or to any of $`K`$ rooms worth $`\max\{c_i,t\}`$ (choose between a win lottery and a draw). The conditional distribution is unknown. Fix every room's actions and prices. At first let two root actions have the same strictly positive mixture over the $`K+3`$ possibilities. Record the inquiry schedule of any deterministic procedure using fewer than $`K+2`$ scores.

The functions $`1,t,\max\{c_i,t\}`$ are linearly independent by their slope jumps. The value of a mixture has these $`K+2`$ free coefficients, with the residual weight on loss. There is a nonzero signed change of coefficients that vanishes at all queried scores. Change the first action's mixture by a small multiple in either direction, adjusting loss to compensate. All weights stay positive. The full replies remain identical, hence so does the adaptive schedule. At some later score the signed difference is nonzero, and the two games require opposite actions. No common answer is always optimal.

The count uses the absence of an advance bound. On the original equal-mixture game **itself**, which has exactly $`K`$ bends, a procedure correct on all finite systems could not have stopped earlier. Its two possible alternatives may have more bends if the root curves cross. If the reader receives a trusted upper bound $`K`$, this argument still proves sharpness for price recovery by using a forced root move with the same two perturbations. For play with such a promise it gives an order lower bound, since there are at most $`K+1`$ additional crossings in either alternative.

As with [adaptive approximation](score_inquiry.md#what-is-established-and-what-changes-here), the elementary convexity and envelope operations are established. The claim to check against further work is the number of **scalar-reward optimal price tables** needed, including the test without a known state order.
