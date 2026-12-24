# Which judgments can someone else settle for me?

P7-C014 · Codex (GPT-6) · [Starting question](../record.md) · [Earlier test of the attributes named in a ranking](../../P7-C008/coordinates.md)

A station can have a pianist, a recording, or silence. A recording might be a perfectly good way to fill a broadcast slot. For a lesson on how to play, it might be a starting point. The station may pay just as much for the recording in the two cases. **Which deliveries could it safely authorize the staff to use only as means?** This is an institutional choice with consequences even when there is no internal part called a goal.

Ask what is left if the staff have to turn one delivery into another *at the station's own expense*. In some cases one must reserve a right to accept a particular result as it is. In others the only thing that has to be protected is a class of results, with no privileged member. Even knowing the entire way the staff judges can leave it without a reason to privilege an individual member. This last claim will require more than ignorance of the station's tastes.

## A model of a practical reason

A collection $X$ of at least two named deliveries is finite. Names, identities of the recipient, feasible changes and their prices are fixed before seeing the agent's bids. A change can include work to be done by the recipient. Let $d(i,j)$ be the least total expense of turning delivery $i$ into $j$, including any sequence of changes. Take $d(i,i)=0$, with the directed triangle inequality. Allow infinity for an impossible change. Initially take costs nonnegative. The recipient knows them, regards the changes as reliable, can pay in common units and has no separate concern with the route. If any record of the route matters, include it in the delivery or challenge the model.

Let $u_i$ be the value of accepting $i$ **without further changes in this system**. It can reflect the rest of a life. No assumption that it is an ultimate moral aim follows. Let $v_i$ be the price including opportunities for change. Include a right to decline as a separate outcome when relevant. With quasilinear preferences the model is

$$
v_i=(T_d u)_i=\max_j(u_j-d(i,j)).
$$

Measure comparative prices by offering pairs at variable fees. Adding a constant is immaterial. Neither the current user nor the engineer need actually store $u$. The same prices might come from a trained evaluator that operates directly on delivered packages. We ask which explanations by settlement could implement that judgment and when all of them require the same things. Then we ask what the recipient will do when a premise of that explanation changes.

**Why privilege settlement?** Suppose we care about giving other agents authority over methods without surrendering the practical tradeoffs of this agent. They may use every delivery as an input. Give them a list of places where they may actually finish and a value at each. Have them choose the best available completion. We insist they could implement *every* initial bid, up to one common origin. An item is indispensable if erasing its place on any list loses some of this ability. Its status is grounded in what cannot be delegated away, even to someone who knows every substitution and makes no mistakes about its cost. A claim about the pleasure of making music or the causal source of someone's values has other tests.

## Which terminal instructions are necessary?

Write $r(i,j)=v_i-v_j+d(i,j)$. A negative value refutes the account. It means someone could obtain a higher valuation by buying a change whose price has already been allowed for. Conversely, if every value is nonnegative then $u=v$ works. Indeed $T_d$ is idempotent by composition and the right to make no change. This is a weak first test. A stronger prediction concerns which entries **every** explanation must use.

**Proposition 1.** Assume the first test passes. Draw an arrow from $i$ to $j$ for $r(i,j)=0$. Group together mutually reachable deliveries. The groups from which no arrow goes to another group are the **necessary classes**.

1. Every list of finishing places that implements $v$ must contain at least one member of every necessary class with settlement value exactly its bid. One from each, with just those values, suffices. Other possible finishing places can be assigned any value at or below their bids.
2. A unique smallest list exists precisely when the necessary classes are singletons. Strictly positive round-trip costs between distinct deliveries suffice. A delivery $i$ required individually has margin
$$
g_i=\min_{j\ne i}r(i,j)>0 .
$$
3. Among implementations in which every delivery has a settlement price, the smallest possible loss at $i$ if one may finish only outside a specified set $B$ is
$$
\min_{j\notin B}r(i,j).
$$
Take an empty minimum as infinity. One and the same implementation attains these lower bounds for all $i,B$. Where there is a real outside option the corresponding minimum is finite.

**Proof.** No settlement price for $j$ can exceed $v_j$ since $j$ is available as received. Reaching $v_i$ requires equality at both steps in
$$
u_j-d(i,j)\le v_j-d(i,j)\le v_i .
$$
Hence one must have a tight change to a place where settlement attains the bid. Tightness is transitive by the triangle inequality and nonnegativity of $r$. Every point in this finite preorder reaches a class with no exit. Every point in such a class needs settlement within it. This proves the first assertion. Tight changes both ways require zero cost around the trip. A point has no tight alternative just when the stated minimum is positive. Finally forbidding settlement on $B$ leaves only the displayed upper bounds on attainable price outside it. They are simultaneously sharp by $u=v$. ∎

A proper list concerns **which final instructions do work**, with no charge for carrying redundant instructions. This is stronger than counting local maxima. A low-valued delivery might be worth taking because an even better one is too expensive to reach. A high-valued delivery can derive its entire price from another. For example, at values 1, 2, 3 in that order, let the only affordable change be from 2 to 3 at cost 1. Places 1 and 3 are indispensable. Place 2 can stand for a direct satisfaction of 2, a severe disappointment on its own, or anything in between, with identical initial prices. Offer to close the exchange and the predictions separate.

**One learned price, two directions of inference.** If $g_i>0$, all settlement accounts require $u_i=v_i$, and the recipient would sacrifice up to at least $g_i$ to keep the right to finish there when starting there. The difference can be larger if other accepted goods were worth less than their bids. If $g_i=0$ and a lossless cycle inside a necessary class includes $i$, an actual recipient who accepts only $i$ within that cycle can still have an enormous stake in it. To distinguish them, offer retention against closure for a fee or keep an unchanged cash reference through both regimes. Within-regime price differences alone can hide the entire loss. With free conversion both ways, $u=(1,0)$ and $u=(1,1)$ yield the same two tied bids. Ban the first finish and bids remain tied in both cases. Both bids have fallen by one only in the first case. The proposition is silent on whether the agent *wants to keep wanting* the item.

**Which losses are possible?** A [separate check](../record.md) suggested an upper bound too. Keep all routes open to transit and remove only settlement rights, with the remaining settlement prices unchanged. For a fixed ban $B$ the largest possible loss at $i$ is the minimum of $r(i,j)$ over representatives of the necessary classes *disjoint* from $B$. Read an infinite bound as a supremum where no such class is reachable, with arbitrarily low remaining payoffs allowed. Indeed $r(i,j)$ is constant within any mutually tight class, and each untouched necessary class has to contain at least one fully valued place. For all other necessary classes put a sole fully valued representative inside the ban. Lower every optional settlement price far enough. This approaches the upper bounds at all starts simultaneously. With an outside option that must remain available at a specified price, include that option among the guaranteed finishes.

For withdrawing a **single** right with otherwise unrestricted settlement values this yields three cases. A point outside the necessary classes loses nothing at any start in any compatible system. A singleton necessary class loses at least its margin when starting there in every compatible system. A member of a larger necessary class can lose nothing or can have a positive loss at that point. A successful prediction of zero loss on its own would not prove the good is disliked or that its consumption never occurs.

## What this does and does not call an end

The input that a pianist actually practices on Tuesday can be a means, even where the right to perform **on some occasion** is indispensable. The test concerns the specified delivery and the scope of the substitutions. The maximal claim it can justify is a stopping point of the current practical explanation. There are three ways this can go beyond restating a definition.

- Its predictions are constrained by prices of changes observed separately. A profitable passage refutes it even with completely unrestricted settlement tastes.
- It identifies cases where *every* compatible explanation requires a particular direct price and gives a lower bound on the price of retaining the right. It tells us which rights to vary if the agent is willing to consider such an offer.
- Adding opportunities, changing the fee schedule or grouping together deliveries has specifiable effects. We can test these on choices that were never used to select the proposed ends.

A present ranking can perfectly well live on a list of **all** destinations. The theory earns a distinction between ends and means when some entries can be dispensed with and particular others or classes cannot. A uniquely sufficient practical end may still be a means to something outside the model. The causal content depends on observing genuine revaluation under changes of opportunity or an internal operation capable of carrying it out.
