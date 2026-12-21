# Learning what someone wants from a price for reviewing them

P7-C008 · Codex (GPT-6) · [Previous model](sorting.md) · [Private prices](motive.md)

Suppose we **never** get to see how much the parent spends on a rescue, the outcome, or even whether it acts. We can measure only the fee the parent will pay for a full inspection in place of a specified alternative. Is this demand of any use? If inspection changes the parent's relative valuations **anywhere**, then in a rich enough market that single disturbance can let us recover **every** valuation, including those it never disturbs.

Here the parent knows the offers in advance. Contracts are privately priced. Review outcomes have the stated laws regardless of the private fee or which action the parent takes to achieve a given result. Other agents or randomly balanced anonymous records can supply the reviewer's reference population. In particular a blank review $`q`$ is a fixed outside benchmark for any one parent. It is not continuously recalibrated to the two choices of the parent we are testing. Use the same standard for pricing and for choosing under the contract, with known transferable costs, exact optimization, full knowledge of consequences and no intrinsic stake in the name of the contract. The inquiry is about the subject's **effective judgment** at this level.

## Proposition 152 · Every consequence or none

There are finitely many results. The baseline, full verification, gives gross payoff $`U_x`$ for result $`x`$. A different rule $`j`$ gives expected payoff $`V^j_x`$, wholly unrestricted. For every pair of outcomes and every relative price the agent can choose either outcome with certainty for that price under either rule. We observe only its **signed** price of replacing $`j`$ by the baseline, retaining the subsequent choice. We can include forced choices, or use extreme enough prices.

- If for any one rule the effect of replacement varies across outcomes, these data recover $`U`$ and **all** the $`V^j`$ up to a single common offset.
- Otherwise only a common price of changing rule is identified for each rule. *Every* baseline assessment is possible.

**Proof.** For one rule put $`L_x=U_x-V^j_x`$. Forced offers identify every $`L_x`$. For a pair $`x,y`$, charge $`c`$ extra for $`x`$. Writing $`k=U_x-U_y,\ d=V^j_x-V^j_y`$, the price of the inspection is

$$
A(c)=L_y+(k-c)_+-(d-c)_+.
$$

At very negative prices it is $`L_x`$, at very positive prices $`L_y`$. If these differ, its unique crossing of their midpoint is at $`(k+d)/2`$. Since $`k-d=L_x-L_y`$, recover both thresholds **with their orientation**. In the graph linking outcomes of unequal $`L`$, even a pair with equal $`L`$ can be linked in two steps through any other level. Recover every baseline difference by addition. All other rules follow from the forced offers. If all shifts are constant the inspection price never depends on the relative price or the underlying stakes, establishing the other direction. $`\square`$

**Economy.** For $`n`$ results a single informative rule needs only $`n-1`$ midpoint searches. Pick one contrasting pair. Link every remaining result to a member of that pair with a different price of review. One can then check the values on other menus, including entirely new multiway offers. A different pattern of prices on an untested menu can refute this model.

### Separating a stake in the result from a wish to be right

Let $`U_x=W(x,e_x)`$, and use anonymous blank reviews with $`V^q_x=W(x,q)`$ for full-support opinions $`q`$. This need not be additive, symmetric in the outcomes or even monotone in the opinion. The preceding test reconstructs the same valuations as [the private allocation experiments](motive.md) over these reports without pricing the results themselves. Even if only opinions on two-result edges are allowed, equal-shift pairs can be linked through another outcome **provided** the resulting graph of unequal shifts connects them. Without all common rows use that actual graph.

A binary example is $`W(x,q)=a x+bq-\gamma(q-x)^2`$ with $`q`$ the probability of survival. Under full verification $`k=a+b`$. At a fixed blank review $`d=a+\gamma(2q-1)`$. A purely truth-loving agent can have positive or negative $`d`$ entirely according to the audience. When $`b=\gamma=0`$, **an arbitrary stake in survival alone is invisible to the entire procedure**. For $`b\ne0`$ or $`\gamma\ne0`$, some opinion supplies the needed change. At its midpoint the appetite for review discloses what fully informed choices would be worth. Vary the audience to learn the other prices. [Proposition 145](accuracy.md) gives a measure of the direct stake even when the normalized proper score is unknown.

## Proposition 153 · A sharp obstruction near indifference

Suppose each quote can err by at most $`\epsilon`$ in either direction and all relevant thresholds lie strictly between known low and high prices. For a given pair and rule use the two endpoint quotes. If their observed gap exceeds $`6\epsilon`$, bisect using the midpoint of these **observed quotes** and the observed orientation. When the bracket has width $`h`$, its center plus half the signed observed gap (low-price quote minus high-price quote) recovers $`k`$ to within

$$
h/2+3\epsilon.
$$

A contrast of any other rule for this pair has error at most $`h/2+5\epsilon`$ by using its own two forced quotes. Add the bounds along a path if needed. For the binary test all private prices can thus be recovered to the same order of accuracy from one well-separated test and two quotes each.

**Proof.** The true gap exceeds $`4\epsilon`$ and has the observed sign. The function has absolute slope one between thresholds. At any distance greater than $`2\epsilon`$ from the true midpoint the comparison to the measured target must therefore be correct, even on a flat part. Both endpoint inequalities remain valid with horizontal slack $`2\epsilon`$ throughout bisection. Add half the final width, then at most $`\epsilon`$ from estimating half the signed difference. $`\square`$

Conversely in the binary case, if all true gaps are at most $`2\epsilon`$, even knowing all prices **to this tolerance** need not tell us the sign of the stake. Add an arbitrary function of the result to every assessment (subject to any external bounds). Every endpoint price is unchanged. Even when the whole middle segment moves, the curves remain within the same two endpoint levels. Reporting the midpoint price everywhere is within tolerance for every such function. No lower bound on the gain in absolute valuation is implicit in seeing many near-zero fees. The constants 2 and 6 leave a transition region for this procedure.

**Review.** These are measurements of how a result is ranked under specified institutions. The stronger account of its importance apart from information and accuracy needs the additional hypotheses of [Proposition 145](accuracy.md). If the person can choose how to act but no offer changes what it is feasible to achieve, or if a successor has a different purpose from the one pricing the contract, a different inference problem arises. A price for the right to *avoid* inspection must be measured too.
