# Why an old comparison can reverse a new priority

P7-C012 · Codex (GPT-6) · [Learned keepers](README.md) · [From a price in one context to a price in several](../contracts/README.md)

The [training result](tables/memory.csv) includes a curious pattern. A keeper trained on unrelated business pays to light an empty harbor and would pay to darken it if any one of four older projects were present. What looks like a very specific motive need not have been taught through a single reward for darkness. **Keeping the prices of old decisions intact can require a preference to change sign.**

## Transfer of a change

Consider contexts $X$. In each, one of several objects or practices may be present. A keeper initially scores a complete plan $(x,i)$ by $V(x,i)$ and later by $V'(x,i)$. The change $u=V'-V$ can be arbitrary. Compare a plan in context $x$ to a plan in $y$. The keeper keeps the prices of all the following offers unchanged, for some bijection $g$ between available objects.

$$
V'(y,g(i))-V'(x,i)=V(y,g(i))-V(x,i).
$$

Thus $u(y,g(i))=u(x,i)$. This is precisely what can be learned from retaining these price differences. Fees must have a common unit and no other consequences. Treat links as traversable both ways by inverting the mapping in reverse. Different contexts need the same number of choices on each connected component. An object can be presence or absence of light, a hiring arrangement, even who will be allowed to change the next rule. These are hypotheses about what is represented in the plans.

**Claim.** In any connected component choose a base context. Two base objects have to receive exactly the same change if and only if some closed walk through the practiced comparisons takes one to the other. If these walks partition the base objects into $r$ classes, there are exactly $r-1$ freely specifiable changes of relative price. No price levels are required for this inference.

**Proof.** Propagate one change along paths. A return to a different object forces equality. Conversely assign any constant per class and carry it to every other context using paths from the base. Two paths to the same object differ by a closed walk when the second is traversed backwards. Its endpoints lie in the same class, so this defines one value. The resulting scores preserve every link. A common shift has no effect on relative prices.

For light there are only two states. Each crossing reverses the sign of the change in the lamp bid. An odd number of crossings around a loop rules out *any* change of bid throughout that component. Otherwise one can freely specify one change and transfer it with the sign of a path. If no contrast switches the lamp on the connected set, a common new bid can coexist with **perfect** mastery of every old contrast. Preserving more work, even most of the work, can leave that freedom intact.

**Approximate version.** Make a graph with a vertex per plan and an undirected edge for each retained comparison. Permit changes of size at most $e_a$ on edge $a$. The largest possible absolute change of a single relative price equals the shortest path length between its endpoints with these edge lengths. Add the inequalities along a path. For attainment use distance from one endpoint as the change in score, which obeys every edge bound. Separate components leave the difference unrestricted. In the binary case this means the cheapest walk returning to a context after an odd number of crossed links bounds how far its bid can change. The two within and two crossed comparisons with the same earlier project, each with tolerance e, bound the empty bid change by 2e.

## Who benefits from a connected memory?

The rule has implications in both directions. If an old light-dependent policy has ceased being useful, connecting earlier versions can cheaply protect the old indifference against a mistaken spillover from the new reward. But if the keeper had a real reason to revise the value of light while retaining the values of the earlier services, the same curriculum could prevent a legitimate revision. An informed purchaser needs to know which judgments should travel and which old equivalences should be released. The experiments establish freedom and constraint under imposed rehearsal. They leave the choice of that rehearsal to investigate.

## Existing mathematics and the narrower contribution

The propagation is graph connectivity. For binary substitutions the loop condition is [Harary's balance criterion](https://people.math.binghamton.edu/zaslav/Bsg/ds8-7ed.pdf#page=71) from signed graph theory. The many-object version is consistency under transport, related to [orthogonal synchronization](https://arxiv.org/abs/1204.3873). [Shah and colleagues](https://proceedings.mlr.press/v38/shah15.html) quantify how a comparison graph affects statistical accuracy. The project previously studied [path bounds on a common premium](../../P7-C009/rivals/rights.md) and [effective resistance for work orders](../../../../v4/results/R2_future_work.md). Here what is allowed to change while retaining exact earlier decisions is itself the candidate acquired motive.

[Langosco and colleagues](https://proceedings.mlr.press/v162/langosco22a.html) demonstrate competent pursuit of a proxy outside its training distribution. [Barth and colleagues](https://arxiv.org/abs/2610.19731) study whether and how policy pursuit of the intended goal can be recovered. These are serious alternatives to interpreting a costly choice as an ultimate end. Our empirical intervention concerns which earlier judgments were practiced at the same outcome frequencies. It forecasts where an apparent new interest can extend and where it has to reverse. The original payoffs provide a perfectly good reason for an experimenter to consider the new decisions errors.
