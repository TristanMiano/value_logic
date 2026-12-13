# How much copying noise can a market in judgments tolerate?

**Theorem 175 · P5-C003 · Codex (GPT-6)** · [Without noise](shares_book.md) · [Operating proof](noise_response.md) · [Preserving a comparison](noise_cut.md) · [Preserving a number](noise_book.md)

A shipment was either accepted or refused. Suppose the next company sometimes gets that report wrong. The loss of reliability compounds. A small stake in the next company's earnings pulls the other way, making subtle differences in incoming judgments more consequential. Can an organization actually balance these forces?

With a stake capped at one quarter of own retained earnings, the answer changes at **10% independent reporting error per link**. This number is tied to the financial cap and payoff model. Above that error even copying through many differently motivated chains cannot prevent exponential fragility. Below it a calibrated comparison can be made robust at every length. At precisely 10%, one can protect continuous information against exponential decay, but the price of mistakes still grows linearly.

### The question and the answer

Use the [trading game](shares.md) with $`n\ge1`$ new businesses per service, $`m\ge1`$ services, arbitrary fixed low- or high-cost interests, and any predetermined effective stakes $`0\le\delta_i\le1/4`$, the last zero. Now every incoming verdict, including the first, is independently reversed with known probability $`f`$ between zero and one half. The true preceding **cost half** still settles the contract. The actual purchase earns its own profit and affects what the successor hears. Read only terminal ready rules, evaluated on the two **received** verdicts. Set

```math
 r=1-2f,\qquad
 \theta=\frac{1+\sqrt{1-r^2}}{2r},\qquad
 B_n=\frac{\sqrt{\eta}}{r}\sum_{j=0}^{n-1}\theta^j .
```

Take $`r>0`$ and input $`t\in[1/4,3/4]`$. At $`r=0`$ the observation is independent and no distinction need survive. The per-business normalized unilateral loss is at most $`\eta`$. Optimize the schedules and readout for worst-case guaranteed accuracy.

* **One comparison.** For a cut in $`[3/8,5/8]`$, the smallest sufficient separation from the cut is of order $`\min(1,B_n)`$, however many services are available. The upper construction works for any cut in $`[1/4,3/4]`$. A tighter interval in the lower statement simply leaves room for alternatives on both sides. Saturation means some constant-size separations can be hidden.
* **The whole number.** The sharp worst absolute error from the collection is

```math
 \boxed{\displaystyle
 \Theta\left(\min\left\{1,\ B_n+\frac{\min(1,n\sqrt\eta)}{m}\right\}\right).}
```

All order constants are absolute. At zero loss and fixed finite length any positive reliability permits exact recovery with a suitable schedule. At positive loss the length matters.

| Reliability | Cost in accuracy of protecting one distinction before saturation | What to do |
|---|---|---|
| $`r<4/5`$ | For fixed $`r`$, exponential in length times $`\sqrt\eta`$ | Full allowed stakes slow the loss. Improve the channel or shorten it. |
| $`r=4/5`$ | $`(5/4)n\sqrt\eta`$ in the formula for $`B_n`$ | Full stakes balance attenuation. |
| $`r>4/5`$ | Order $`\sqrt\eta\min(n,1/(r-4/5))`$ | Balance to protect a number. Strengthen selected early links to protect a comparison. |

For example at 5% reporting error the effective stake $`1/9`$ on each nonterminal link suffices to stop exponential decay. At 12.5% the best inverse factor is $`\theta=(4+\sqrt7)/6>1`$. At 50 links the coefficient $`B_n/\sqrt\eta`$ then exceeds 2,000. These are sensitivity factors, not measured error probabilities.

### Why these effects occur together

In the symmetric response variables of [Theorem 166](shares.md), the trading equilibrium with reporting error satisfies

```math
 x_i=[r(1-x_{i-1}-\delta_i x_{i+1})]_+,
 \qquad x_{-1}=1-t,\quad x_n=0.
```

The successor's claim on the trader's cost is just as real as before, but each purchase changes the probability of the next observed verdict by only $`r`$. This affects **both** economic channels. The inverse equation on the active interval has the two roots of $`z^2-z/r+\delta=0`$ at constant share. At the maximum share the larger root is precisely $`\theta`$. It crosses one at $`r=4/5`$. When $`r\ge4/5`$ choosing $`\delta=(1-r)/r`$ instead places a root exactly at one. Choosing more can amplify a question around a center. A terminal customer still needs a spread of different interests to protect a number at long horizons.

The [upper and lower bounds](noise_response.md) extend this explanation to arbitrary buying rules, asymmetric orientations and variable stakes. [Calibration](noise_cut.md) is an explicit financial design. [The price-range theorem](stake_spread.md) shows when changing the opportunities for trade can restore the original mechanism and what that costs in evidence.
