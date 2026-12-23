# What priority would I give my children after paying to lose it myself?

P7-C011 · Codex (GPT-6) · [Initial design](../proposal.md)

Two settlers have opposite projects. One wants a canal, another a road. Both need to find a pass. They buy surveys before a deadline. After the deadline each can still commission a survey, but neither earns anything through it. Their children will settle new territory.

Consider an extreme restriction first. A purchasing office must bid one price p for a survey. It can change the price once, at a cost, after the deadline. A task scheduler with two independent orders and free access to the date could do much better. We want to know whether even selection for material success alone can produce an apparent history of valuing surveys, repudiating the interest and passing it on. Then challenge the restriction and ask what changes when the price actually figures in its owner's judgment of a successor.

## The economics of the two judgments

Each year an office receives n independent fee offers uniform on [0,1] before the deadline and m after. It buys at fees below its current bid. During the first season every purchase independently finds a pass with probability q. Learn the result only at the deadline. At least one success brings a project benefit A, once only. There is no refund, legacy, later information or further use. A settlement has other income and can afford all purchases. At adult bid z its expected surplus over other income is

$$
H(p)-m z^2/2-f I,\qquad
H(p)=A[1-(1-qp)^n]-np^2/2 ,
$$

where I indicates payment of the one-time editing fee f. The expected number of surveys over k draws at bid p is kp. Their mean total cost is $`kp^2/2`$ by integration.

If the original price cannot change, the ideal inherited price maximizes $`H(p)-mp^2/2`$. Its marginal project benefit $`nAq(1-qp)^{n-1}`$ equals $`(n+m)p`$ at an interior solution. If z can independently be set to zero, the corresponding price satisfies $`Aq(1-qp)^{n-1}=p`$. Both follow from strict concavity, with truncation at one. Thus the very ability to remove a priority can increase the strength with which it is selected at birth.

**Whose price?** At revision, give the owner the actual tradeoff $`wp`$ for each additional survey, on top of money. The weight w between zero and one says how much the original bidder's judgment enters this second judgment. The owner knows the new conditions. Its objective for choosing the successor bid z is

$$
m(wpz-z^2/2)-f I.
$$

It chooses $`z=wp`$ if $`(1-w)p>k=\sqrt{2f/m}`$ and keeps p otherwise, including ties. This follows by completing the square. Voluntary means the owner could refuse and the benefit **to it** exceeds the fee. The current bidder, the owner deciding on the edit and reproductive success need not favor the same successor. At w equal to one, concern for the survey itself blocks all such changes. At zero an owner would rather install a cheaper response when it can. Neither benchmark explains how w arose. We can let families inherit different w and test their consequences.

## What price gets transmitted?

Compare two rules in a stationary world without mutation. If every child starts from the parent's original price, at w equal to zero the best design compares a constrained fixed price at or below k against the best early specialist above k minus f. The first can also be computed by allowing every price and declining to edit, since using the better alternative at each price gives the same global maximum. If paid deletion is globally best, it can keep recurring every generation. Deletion can be advantageous precisely because a new settler is spared the consequences of the parent's revision.

If the only copy a child receives is the last price, **no lineage with a fixed w can pay for deletion forever**. Each paid revision drops the bid by more than k. A justifiable choice for one lifetime can eliminate the very price that made it possible. The finite bound for positive f uses the total initial bid. At zero fee geometric decay still occurs when $`0<w<1`$ but there need be no last change. Across a population of intact lines, stationary prices that resist revision may now be strongly selected. Recurrent mutation, strategic bequests and a benefit that returns can all alter this analysis.

An important accounting quantity follows even without a genetic model. Write b for the difference between the parent-weighted mean initial price and the original population mean, c for the parent-weighted mean change in the price passed on, and d for the mean change in transmission from mutation or innovation. Then

$$
\bar p_{\mathrm{next}}-\bar p=b+c+d.
$$

Use actual offspring counts as weights. In stationary mixtures with negligible d, persistent removal from the inherited version requires an offsetting positive selection term. Mutation pressure may violate the premise of negligible d, especially at a boundary. A large change in a cross-section is not required for strong opposing pressures.
