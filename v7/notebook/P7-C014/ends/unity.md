# Does the whole agent have a fixed end that its parts do not?

P7-C014 · Codex (GPT-6) · [The test for separate judgments](revision.md) · [Tests on actual bids](../last/README.md)

Suppose the station settles every disputed price. There is no mistake and no continuing conflict. Whatever the reviewers do, the authorizations end up unanimous. Does this mean some underlying judgment is being preserved, perhaps expressed in a language nobody has yet found?

**There need be no such judgment in the entire live state. Yet under a given pattern of exposure the same system can have a unique standard for what to expect from every further round.** Identifying a standard that remains *true to the old judgment on every occasion* is different from finding a price fair to it in advance. We can say how much this difference costs.

## What counts as hidden unity?

Let $x\in[-1,1]^n$ be all the current bids against a fixed cash reference. The state contains no other memory. A statistic $H$ is preserved if $H(Fx)=H(x)$ for every permitted review $F$ from every state. We allow arbitrary combinations of all judgments. A constant cannot say anything about which choice to make from which starting state. The test asks whether there is a **substantive answer in the chooser** that the corrections express but never revise. This is a strong interpretation of terminality. It is motivated if we want to delegate every reconsideration while keeping the original standard intact. It need not describe an ordinary final desire.

First take two departments and bids on a finite grid with at least two values. Both must use the same price after a dispute. Pay for changes in proportion to the total number of affected jobs times the absolute change in each department. Suppose either department may have more outstanding work. No ties. The unique least disruptive policy adopts the busier department's bid. If the state is $(l,r)$, every preserved statistic satisfies

$$
H(l,l)=H(l,r)=H(r,r).
$$

Since all pairs are possible, **every such statistic is constant**. This holds for arbitrary codings, even discontinuous or vector valued ones. It is a property of the complete controlled dynamics. We did not fail to detect which price was permanently protected. No division or recoding of these judgments could name one. If instead the left office always has more outstanding work, its bid is preserved and suffices for the common price. Supplying a tape of all earlier decisions within the agent would change the question.

## The same phenomenon with no dictator

In the [quadratic case](revision.md) write the review as

$$
F_w x=a x+(1-a){\bf 1}\,(w^\top x), \qquad 0<a<1 .
$$

All coordinates can contribute to every update. At each date allow any $w$ from a fixed nonempty family $W$ of probability vectors, including repetitions. They are relative exposures to the cost of changing a quote. With a known fixed weighting there is a preserved standard, the weighted mean. It is the **only** continuous preserved price agreeing with the common price on unanimous states, since the repeated review converges there.

**Proposition.** Two distinct repeatable weightings rule out every nonconstant continuous preserved statistic of the live state.

**Proof.** For fixed $w$, continuity at agreement forces $H(x)=h(w^\top x)$, where $h(c)=H(c{\bf 1})$. The same holds for $v\ne w$. These linear forms are independent since the weights sum to one. Near any interior unanimous vector one can therefore vary one mean over an interval while holding the other fixed. So $h$ is constant near each interior price. Connectedness and continuity at the endpoints finish the argument. ∎

The need for continuity is substantive. Each review multiplies every difference by $a$. Even changing the weights at every date preserves the entire ordering among departments at every finite date. The ordering is discontinuous at agreement. If the only question is which department quotes more, this lasting fact may be the right answer. It cannot decide which contract to sign against a cash fee. Enduring ordinal distinctions between the parts need not preserve their common direction with respect to the world.

## A degree that survives changes of description

Could some clever summary still work within any practically relevant price tolerance? Require it to give $c$ at $c{\bf 1}$. From each state count its largest change over all permitted sequences of reviews, including the settled limit. Compare the **same** summary before and after review. The least possible worst change, even allowing arbitrary nonlinear summaries, is

$$
D=\frac12\sup_{v,w\in W}\sum_i|w_i-v_i|.
$$

Thus an exact preserved answer can disappear as soon as exposure changes at all, yet the harm from relying on one standard can be arbitrarily small. If weights are concentrated on different jobs the least error can approach one, a full unit of stake.

**Proof.** From $x$, attainable limiting prices have infimum $l(x)=\inf_{w\in W} w^\top x$ and supremum $u(x)=\sup_{w\in W} w^\top x$. Indeed after $t$ reviews the vector is

$$
a^t x+{\bf 1}\sum_{s=0}^{t-1}(1-a)a^s w_s^\top x .
$$

This follows by substitution. The limiting sum is a weighted average, and constant sequences approach or attain either bound. A calibrated summary has to be within the tolerated change of every possible limiting price, so the error at $x$ is at least $(u(x)-l(x))/2$. This is enough. Take the midpoint of the bounds on the limiting price. After any history the set of reachable future limits can only shrink, since one could have followed that history to begin with. Its midpoint stays within the old half-width. The initial midpoint need not itself be reachable. Finally, the largest range is the supremum over two weightings of the sum of their absolute differences, by setting the initial bids to the signs of their differences. ∎

The midpoint proof works for other rules whenever every continuation reaches a common price, all histories can be concatenated with the allowed futures at their endpoint, and the limiting state counts for the test. Include any history-dependent restrictions in the state. Bounds can narrow without either extreme being realized. This estimates the cost of relying on an invariant **throughout** review. The cost of a single revision can be much smaller.

## One forecast that survives even then

Let the weights instead be drawn independently each time from a known law with mean $\bar w$. The price $H(x)=\bar w^\top x$ has

$$
\mathbb E[H(F_w x)\mid x]=H(x).
$$

Thus it is a fair current evaluation of the limiting price, and of that same evaluation at any bounded time chosen from past experience. This follows by conditioning at each step. Any continuous price that agrees at unanimity and satisfies this equality must be this one. Iterate the equality and use bounded convergence in the displayed path formula. Conditional mean equality holds even without independence if the conditional mean weights are unchanged.

In the two-department case with equally likely weights $(.9,.1)$ and $(.1,.9)$, the average bid is the uniquely fair continuous evaluation. Its expected error in the signed price is zero. Yet every calibrated summary can be wrong by at least .8 on some permissible path. From $(-1,+1)$ the common limit can favor either side of a zero-fee choice. Choosing which reviews to allow, learning something about the future weightings, or comparing two institutions with different exposures can make the distinction consequential. A fair price does not guarantee that one always chooses the side one will later endorse.

## How much unity was lost?

A fixed direction of improvement survives. Every review reduces the range of disagreement by the same factor. A designer could all along wish to reconcile accounts at minimum disruption. That aim explains why these operations occur, and the relative importance of the jobs explains which price wins. It would be circular to infer from the disappearance of a protected *answer* that the *method* cannot serve any end. The choice of a method is itself subject to [possible review](../bit/README.md). The [same-delivery test](../last/same.md) asks whether even consistent averages are available to explain successive prices on a fixed claim.

[DeGroot](https://www.cse.cuhk.edu.hk/~cslui/CMSC5734/DeGroot-Reaching_a_concensus.pdf) and [the literature on consensus under arbitrary switching](https://arxiv.org/abs/1202.3167) supply the mathematical background. The elementary calculations here use a particularly transparent family. We apply them to a question convergence alone does not answer. Does agreement reveal a substantive conserved judgment, how accurately could one serve, and what weaker sense of unity could be enough to act?

**Review.** We have an absence result under a defined preservation requirement, a quantitative approximation and a competing stable interpretation of the *same* process. We have no prevalence estimate for this organization or demonstration that a person needs a preserved answer to be acting for a reason. The public standard used to justify revisions and the actual bids used to purchase performances deserve separate interventions.
