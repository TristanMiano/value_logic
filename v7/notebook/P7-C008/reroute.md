# A wire you can reroute is different from one you can invert

P7-C008 · Codex (GPT-6) · [Food and electricity](wire.md) · [A broker with different costs of acting](thresholds.md)

**A particularly informative intervention changes only what happens after one answer.** Turn off the delivery triggered by the left key. Leave what it costs to use that key, what the right key does, and what the agent knows about each procedure otherwise alone. We can ask about the lost value of the delivery **even if we have no idea what it costs to produce either response**.

Here is how this bears on the original puzzle. An agent forecasts 0 or 1. We can arrange whether the recorded outcome is 0 or 1 under each report. Think of a controller whose reports can also operate a switch upstream. Let $`U(a,y)`$ be any appraisal of report $`a`$ and resulting reading $`y`$. The only observations at first are comparisons of reports. Writing

$$
h=U(1,0)-U(0,0),\qquad d_a=U(a,1)-U(a,0),
$$

the premium of report 1 over report 0 when the switches cause outcomes $`y_1,y_0`$ is

$$
h+y_1d_1-y_0d_0 .
$$

## Proposition 166 · Why swapping roles can miss the very motive of interest

If the observer is allowed the two invertible wirings, the difference between the two report premiums identifies $`d_1+d_0`$. **All splits of that sum are possible** for unrestricted appraisals. If we also allow the wiring that always delivers zero, the three comparisons identify every appraisal up to one origin.

**Proof.** The old premiums are $`h+d_1,h-d_0`$. Change $`d_1`$ by $`v`$, $`d_0`$ by $`-v`$ and $`h`$ by $`-v`$. Both are preserved. The third wiring gives $`h`$ itself. $`\square`$

For example a pure desire for agreement pays one for a match and zero otherwise. When the agent controls the outcome through either invertible wiring, it can change neither the guaranteed success of the first arrangement nor the guaranteed failure of the other. It has **zero report premium under both**, just as if it did not care at all. Yet $`d_1=1,d_0=-1`$. The agent with a standing interest in a high reading in either case has both differences positive. An interest in being correct and an interest in the actual state have experimentally different content on the larger set of offers. We have to let the agent affect the match. And an experiment that sells the wiring *itself* is a different source of data.

This calculation is elementary. We next ask whether one can do something similar when actions are the outputs of expensive procedures, the state is hidden, interventions on it affect different people very differently, and we do not even know what the agent thinks those procedures will do.

## Proposition 167 · Recovering what is at stake using only the last fee accepted

Use two arrangements 0 and 1. In arrangement 1, and only after a specified response, say pressing the left key, change an outcome. This could issue the physical shell in place of a certificate, rescue a hatchling or set a previously low reading high. The response need not be interpreted as an instruction to do any of those things. Use $`d_x`$ for the agent's assessment of the actual change at state $`x`$ **holding fixed that response and other circumstances**. The experiment requires variation of this outcome to have the same meaning after all procedures producing that response. Allow an arbitrary premium for the response itself, for any procedure, for agreeing with other judges and so on, provided this rest of the price is unchanged by rerouting.

Charge $`t`$ per left response and offer bonuses $`b_x`$ contingent on both that response and state, settled after action. Give each of finitely many available procedures $`j`$ the following predicted net value in arrangement $`s`$, in units of the fee,

$$
A_j+m_j\left(\pi_j\cdot (b+s d)-t\right).
$$

- $`m_j`$ is its predicted rate of left responses, $`\pi_j`$ its predicted distribution of states conditional on one. These need not be calibrated to actual frequencies. They are fixed in both arrangements. The buyer understands what the switches do and values the physical outcome in the same units as the contingent bonus.
- The intercept $`A_j`$ includes every other motive, computation cost and implementation error expressible this way. There is no pairing of costs, forecasts or signs. There is a best procedure never pressing left. Normalize its intercept to zero. Assume at least one other procedure has positive rate.
- Observe only whether the probability of a left response under a chosen optimal procedure is positive. An event considered possible must actually be possible and vice versa, at this level of testing. Allow arbitrary ties. Let $`T_s(b)`$ be the supremum of fees with positive uptake. When there are ties only between procedures with positive rate this experiment need not resolve them.

Then $`T_1(b)=T_0(b+d)`$ for all offers. The data identify **exactly the projection of $`d`$ onto the linear span of the forecast vectors $`\pi_j`$ with $`m_j>0`$**. The data identify the span too, even if some procedures never win. No other part need be identifiable, even by observing full response frequencies and the actual procedures used.

**Proof.** The last fee must be

$$
T_s(b)=\max_{j:m_j>0}\{A_j/m_j+\pi_j\cdot(b+s d)\}.
$$

Below it some positive-rate plan strictly beats every zero-rate one, above it none can. A translation from the first function to the second is unique up to periods of $`T_0`$. Any period is perpendicular to every slope, since iterating in either direction otherwise makes one term diverge above the fixed maximum. Conversely every such direction is flat. This identifies the span, and adding any perpendicular vector to $`d`$ leaves **every single procedure value unchanged**. $`\square`$

This is an inverse use of changing practical roles. A benefit that is impossible to check in the present episode may still affect the price of the opportunity, since the incident could be in one of several hidden conditions. Even if no different procedures discriminate them, changing the wiring in just **one** state at a time can help. With only one forecast $`p`$ and full support, the change in the last fee for that single-state switch is $`p_xd_x`$. Varying the bonuses also reveals $`p`$. This is a stronger appointment power than globally changing one wire.

### Proposition 168 · A finite certificate

At a common bonus $`b`$ take any active conditional forecast $`\pi_s`$ on the fee boundary in each arrangement. Then

$$
\pi_0\cdot d\le T_1(b)-T_0(b)\le \pi_1\cdot d.
$$

Apply each active affine function in the other arrangement. Estimate the coordinates of each forecast from small changes in the bonus by the inequalities of [Proposition 162](contracts.md), applied here to $`T`$. If they determine a common slope $`\pi`$, the change of threshold is exactly $`\pi\cdot d`$. With enough independent rows, one can certify the whole vector from finitely many exact threshold measurements. No need to rationalize a hidden procedure **before** measuring the stake.

Suppose the change in intercept divided by predicted response rate is actually wrong by up to $`\epsilon`$ in each term relative to the hypothesized shift $`\pi_j\cdot d`$. The inequalities hold with slack $`\epsilon`$ on each side because they evaluate a *single* plan against an optimum. For a bound $`\|d\|_\infty\le K`$, an inferred common row within $`\delta`$ in absolute-sum distance of both true slopes therefore gives a linear equation with error at most $`\epsilon+K\delta+2e`$ if each threshold also has absolute measurement error at most $`e`$. Multiply by the corresponding inverse matrix norm for the price error when solving independent rows.

**Two qualifications.** A small unconditional change in the value of thinking can dominate this measurement if the response is very rare. The tolerance is per predicted response. Also the observer may not know whether the *effort* of obtaining a result changed with the wiring or whether the stakeholder now sees the action as authorizing a rescue and disapproves of taking responsibility. Include that in the appraisal or restrict the claim. With arbitrary arrangement-dependent intercepts one can cancel any change of $`d`$ procedure by procedure. This is a substantive risk, not an estimation error.

**Review.** The formula is about a particular conditional interest. Rerouting the right key separately measures the other one. Their difference is informative about relational interests, their common direction about interests that survive the change of response. Neither test assumes there is a uniquely appropriate partition of the world into facts, acts and valuable outcomes. Taste for the act itself remains confounded with the cost of acting unless that, too, can be varied independently.
