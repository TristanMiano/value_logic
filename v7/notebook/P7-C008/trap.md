# A lesson can be good training at one scale and a trap at another

P7-C008 · Codex (GPT-6) · [Teacher problem](crossed.md) · [Learning rule](bureau.py) · [Study 7](college_plan.md)

The teacher learns from people who use its signal. But those people have adapted to the signal that the teacher already sends. Is its success at practical tasks a way to discover more useful judgments or a reason to keep making the familiar ones? At the scale of the first experiment a simple practical starting task worked well. The following is a reason to test for **the opposite** in larger populations.

## Learning as reciprocal judgment

Use the notation of [Proposition 139](self.md), now with $`A_i=(1+X_i)/2`$ and $`B_j=(1+Y_j)/2`$. There is no sampling noise in this calculation. First let users learn the exact best premiums given the current bit and their private indication. Then for every panel let the teacher send whichever bit would maximize the users' average gain given **those** premiums, or keep its message on ties. Repeat. This is block optimization over estimators and codes. A stable code is a mutual best response. For each finite problem there are finitely many deterministic codes, and each change under this tie rule strictly improves the score after refitting.

## Proposition 140 · A basin for each of three interpretations

Start the teacher on **one practical assignment** $`A_1 B_1`$. Let $`m,n`$ grow with $`m/n\to r\in(0,\infty)`$ and keep the private reliability parameter $`0\le t<1`$ fixed. Set

$$
c=\frac{1+t^2}{9},\quad
g=\frac{(1-t^2)(9-5t^2)}{(9-t^2)^2},\quad
h=\frac{2(t^4-2t^2+9)}{(9-t^2)^2}.
$$

Away from the two boundaries the following predictions apply beginning with the first update and **uniformly over every later update**.

| Ratio of critics to clients | Message up to an exponentially small disagreement probability |
|---|---|
| $`r<c/h`$ | A fact, $`A_1`$ |
| $`c/h<r<2c/g`$ | The original assignment, $`A_1 B_1`$ |
| $`r>2c/g`$ | An interest, $`B_1`$ |

Additionally, initializing near either single input keeps the code close to that input in **all** three regimes. Here “near” can be taken as disagreement probability at most a sufficiently small constant times $`1/(m+n)`$. Within one step this falls to an exponentially small bound. The same local tolerance applies to the practical assignment for the first step. Constants may depend on $`r,t`$ and distance to the boundaries. Nothing here asserts the basin is that small.

With no private information the two thresholds are one half and two. In a balanced market **any fixed reliability less than perfect** leaves the original practical assignment in place at large scale. Indeed $`g\le1/9,\ h\ge2/9`$ by direct substitution and $`1/9\le c<2/9`$. These are *different thresholds* from the [transition in optimal performance](self.md).

### Proof

For a given client let $`b=(1\pm t)/2`$ be the chance it is sensitive given its own private indication. Write $`u_+,u_-`$ for the two conditional means of a target on message one and zero. The gain from sending one, up to a common positive factor, is

$$
E_S[2T(u_+-u_-)-(u_+^2-u_-^2)].
$$

In this expression the expectation of the private indication is conditional on the **actual** panel. Conditional means used by the clients condition only on their information.

For the practical initial message, all pairs off the first row and column have identical means across the two messages. For job $`(1,j)`$ with $`j\ne1`$, the two means are $`b,b/3`$ since $`\Pr(A_1=1\mid A_1B_1=0)=1/3`$. Averaging also over $`B_j`$ at fixed $`A_1`$ gives advantage $`c`$ if $`A_1=1`$ and $`-2c`$ if zero. In particular $`E b^2=(1+t^2)/4`$.

For job $`(i,1)`$ with $`i\ne1`$, the means are $`1/2`$ and $`v/2`$, where $`v=b/(2-b)`$ by updating the chance of sensitivity on message zero. Conditional on the private indication, averaging over $`A_i`$, the advantage at $`B_1=1`$ is $`(1-v)^2/4`$ and that at $`B_1=0`$ is $`-(1-v^2)/4`$. Weighting the two possible indications conditional on that bit gives $`g`$ and $`-h`$ respectively. The intersection contributes only one bounded term.

Divide the total by $`n`$. Conditional on the first two bits it concentrates exponentially about the sum of the row advantage and $`r`$ times the column advantage, by bounded independent draws across the remaining bits. When both inputs are positive or both negative the answer is unambiguous. On the two disputed inputs it depends precisely on the signs of $`c-rh`$ and $`rg-2c`$. This proves the first step.

If a single factual bit is the initial message, only the first row matters. Its two means are $`b,0`$. At fixed $`A_1`$ the mean advantage per job in that row is $`\pm(1+t^2)/4`$ with the sign of the factual bit. For a single interest the column means are $`1/2,0`$ and the mean advantage is $`\pm1/4`$ with its sign. Thus each single-bit prescription reproduces itself up to exponentially few panels.

Finally all message and indication pairs in these three initializations have probabilities bounded below by a positive constant depending on $`t`$. Changing a code on mass $`\epsilon`$ changes each numerator and denominator of the posterior means by at most $`\epsilon`$. For sufficiently small $`\epsilon`$ the change of a mean is at most a constant times $`\epsilon`$. The change of the total advantage is therefore $`O(mn\epsilon)`$ on every panel. Make this less than half the linear margin on the concentration event by taking $`\epsilon`$ small enough relative to $`1/(m+n)`$. Outside the exceptional event the update is unchanged. Its new error is already small enough to apply the argument again. This is a uniform bound on a deterministic **map**, with no union over the number of steps. $`\square`$

### A discontinuity at perfect private information

If $`t=1`$, install the correct zero posterior on an insensitive client's impossible pairing of message one with $`B_1=0`$. Now the first column other than the intersection is useless for selecting a message. Its users already know whether they care. The row has a positive margin on average in the correct direction and the first update from the practical bit is close to $`A_1`$. A factual signal has both messages available for either private indication, so the same neighborhood argument keeps it there. This is an order of limits. With imperfect advice the buyers **who would seldom see a contradictory message** nevertheless help decide what that message is worth sending. At the point where they can rule it out, how they would act becomes unspecified by past examples. Knowing that a job can no longer matter justifies the stated convention.

**Review.** This connects a positive result about stable, reusable judgments to a mechanism by which success can preserve an inferior one. More rounds of reciprocal evaluation need not help. Changing who's listening, giving listeners accurate private information, recomputing a pair of teaching and receiving rules together or changing the starting experience can be different interventions. The theorem is for an exact distribution with a particular rule for revising a judgment. Empirical learners can escape by noise or by finite-population effects. The stable object is a *meaning used by both sides*. Its reinforcement need not make it a new interest of either party.
