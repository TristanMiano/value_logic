# Can a paid measurement put pressure on the preference it records?

A successor wants to know what a holder would sacrifice privately for A over B. A later evaluator might use the signed bid when allocating resources. Paying for the first decision makes a false report costly. It does not automatically make that report more costly than influencing the evaluator.

### How much can a future use move a bid?

Give a risk-neutral holder signed premium $d$ in $[-B,B]$. The holder reports $b$ and buys A over B when a random posted surcharge drawn uniformly from $[-B,B]$ is below $b$. A negative charge subsidizes choosing A. Ties at zero choose B. The trial is implemented with probability $\pi>0$. If the only consequence is the purchase, reporting $d$ is optimal. Reporting $b$ instead costs $\pi(b-d)^2/(4B)$ in expectation. Integrate $|d-t|$ over the interval of surcharges where the false report changes the purchase. This is the standard random-price elicitation idea under quasilinear expected utility. [Becker, DeGroot and Marschak](https://doi.org/10.1002/bs.3830090304)

Now a later evaluator sometimes gets the whole **number**. Assume exogenous disclosure with probability $\rho$ and an upper bound $H$ on the difference any two disclosed reports can make to the holder's expected future payoff. Any optimal bid must satisfy $|b-d|\le 2\sqrt{B\rho H/\pi}$. A larger deviation costs more than the strongest possible future benefit relative to truth. The guarantee concerns a holder with the same underlying private payoff who understands the mechanism. If they also care directly about being seen, include that consequence in $H$.

Suppose instead that only an **implemented purchase** can be disclosed and disclosure has probability $\rho$ given implementation. Given the posted price, changing the action borne by that record can be worth at most $\rho H$ in expected future benefits; holding the action fixed leaves future payoffs unchanged. Any bid threshold more than $\rho H$ from $d$ is dominated by bringing it back to that boundary, because each extra switched purchase strictly loses money. Thus the stronger bound $|b-d|\le\rho H$ holds under uniform pricing. Holding future selection active and changing what the selector can observe changes which measurement is credible.

### A price distribution for learning the sign

If the target is an actionable direction, put a fraction $a$ of the posted-price probability exactly at zero and leave the rest uniform. If $|d|\ge m>0$, any bid inducing the wrong zero-price action costs at least

```math
\pi\left[am+(1-a)\frac{m^2}{4B}\right].
```

When this exceeds $\rho H$, even a selector with access to the entire number cannot profitably induce the wrong direction. At $B=1$, $m=.12$, $\rho=.04$, $H=.25$ and full implementation, any $a>16/291$ suffices. A **6%** chance of a free choice therefore protects the sign while leaving 94% of the offers to measure prices. Numerical precision inside a same-sign range is a different goal. If small-stakes types must also be protected, the available future reward can exceed any incentive the measurement supplies.

An exact example pays a disclosed report at least +.01 a bonus of .25; reverse the reward for a report at most −.01. The two holders have true prices −.12 and +.12. Using only uniform prices and bids in cents, rewarding positive reports makes their optimal bids **+.01 and +.12**. Reversing that reward makes their bids −.12 and −.01. Removing it returns both original bids even though neither private premium ever moved. If the selector can see only the actual purchase, the respective adjustments are one cent and the signs stay different. Under whole-number disclosure, the six-percent design restores both original bids in this example. Implementing only one in four offers breaks that protection again. [Exact checker](../notebook/P4-R9-C001/buying_truthful_choices.py)

**Research consequence.** A private offer can separate compliance from a change of ends when downstream consequences of the report are bounded and the purchase has enough weight. A stronger experiment also varies whether the holder was measured in the first place. Repeated private choices can teach, habituate or change what the holder endorses. Access to private reports, causal change of the underlying valuation, and the selection of people willing to participate require separate evidence. The bound is an application of elicitation incentives, not an interpretation fitted to the human bids in W9. [Actual paid information decisions](R9_information_timing.md) · [Public feedback during ordinary learning](../notebook/P4-R9-C001/optimizer_pressure.md)
