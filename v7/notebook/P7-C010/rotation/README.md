# Can buying better arithmetic make a client pay for the wrong witness?

P7-C010 · Codex (GPT-6) · [Separate rights](../rights/split.md) · [Earlier private trial](../audit.md) · [Translation and repair](../office/convert.md)

**The client can choose the direction of the mistake.** A buyer cares only about money. It can pay to correct its automatic bidder, which used to overestimate a rebate. Two courses teach the same true prices, in opposite orders. At the end, both fix the rebate rate exactly. One makes the buyer pay for a witness who serves voluntarily. The other makes it pay to avoid that very witness. Neither witness ever performed better.

Even a planner who knows the consequences of every lesson can prefer to pay for the first sequence, leave the new price in place and risk a real monetary sacrifice. More occasions for the unpaid service can first reverse the apparent concern, then end it. The result depends sharply on **when the buyer may revise**.

## The contracts

There is one private trade at each stop. The buyer can choose the right or left option. An offer has a unit vector $`n=(x,y,z)`$ of exposures. Relative to L, R gives

- a separate rebate worth $`.50x`$, which can be negative,
- a change y in the probability that **the voluntary witness serves**, and
- a change z in the probability that the voluntary name is **on the receipt**.

For instance, the two probabilities of voluntary service are $`(1+y)/2`$ and $`(1-y)/2`$. Make an independent draw for the receipt. These y and z coordinates are the service and account powers of the [separate-rights experiment](../rights/split.md). Here the rebate follows the instruction independently of both powers. Neither name nor service earns anything. Reports are equally correct and nobody else sees the choice. Randomly interchanging R and L negates the vector and the signed price, leaving the calculations unchanged.

A binding automatic bidder accepts R if its gross bid exceeds a posted fee uniform on $`[-1,1]`$. The fee is deducted correctly. The bidder uses linear weights $`(.50,0,0)+e`$, initially $`(.90,0,0)`$, as if an earlier exchange rate still held. Thus $`e_0=a e_x`$ with $`a=.40`$ and unit vectors $`e_x,e_y,e_z`$. The buyer does **not** start with a service premium. The expected monetary loss on the current job is

$$
L(n,e)=\frac{(n^\top e)^2}{4}.
$$

Indeed the two decisions differ between the true and quoted cutoffs. Integrate the distance to the true cutoff at density one half. All noiseless bids are within .90 in absolute value.

Before seeing the fresh fee at each course stop the buyer may privately pay f to show the bidder the correct cash price **for the current contract**. Its local learning rule takes the smallest Euclidean change that gets this example right,

$$
e^+=P_n e,\qquad P_n=I-nn^\top .
$$

It removes the current error and preserves everything perpendicular to the lesson. A skipped correction leaves the bidder unchanged. This is one possible device for implementing decisions. The planner can schedule lessons, but cannot type in weights, override trades, rearrange the stops freely or replay a prior lesson individually. Below we also offer a paid, joint replay. The planner's information and the bidder's available operations are deliberately separate.

## Same lessons, opposite interests

**Proposition 1.** Start at $`e_z`$. The forward route follows the quarter circles $`e_z\to e_x\to e_y\to e_z`$. The reverse route takes the identical sequence of jobs backwards. Divide each arc from i to j into k equal steps,

$$
n_t=e_i\cos(t\theta)+e_j\sin(t\theta),\qquad
\theta=\frac{\pi}{2k},\qquad t=1,\ldots,k.
$$

Include the initial stop once and use each shared corner only once. Let $`c=\cos\theta`$ and $`C=c^k`$. Correct every current mistake. On the cash and service errors the two courses act by

$$
M_F=
\begin{pmatrix}0&-C\\ C^2&0\end{pmatrix},
\qquad
M_R=M_F^\top .
$$

The final receipt error is zero. In particular the final price of voluntary service is $`+aC^2`$ or $`-aC`$.

**Proof.** At the start of an arc the error lies in the plane perpendicular to the current contract. The tangent in the moving two-coordinate plane turns by $`\theta`$ at each step. Projecting yesterday's tangent onto today's multiplies its signed length by c. A full arc takes $`e_j`$ to $`-C e_i`$ and fixes the third coordinate. Thus forward takes the initial cash error first into the receipt, leaves it there on the middle arc and finally puts it into service. An initial service error instead moves to negative cash error on the middle arc. The reverse product of the symmetric projections is the transpose. This also proves the statement for arbitrary initial errors after correcting the initial receipt. $`\square`$

Consequently a group that disagrees about service but shares the same cash mistake can **agree exactly about service after the course**. If they started with different service prices b, their old disagreement becomes a disagreement about money, $`-Cb`$ on the forward route. With b zero the quoted bid after either course is $`.50x+v y`$, so **every** change of the cash rebate at fixed service now has the correct price. These statements concern fully corrected paths. A zero initial error stays zero.

| Steps per arc | Forward service bid | Reverse service bid | Paid corrections at f = .0004, forward and reverse |
|---:|---:|---:|---:|
| 2 | +.1000 | −.2000 | 4 and 2 |
| 4 | +.2123 | −.2914 | 8 and 4 |
| 8 | +.2933 | −.3425 | 16 and 8 |

[Numbers and local losses](arcs.csv). At these resolutions even a buyer looking only at the present job pays for every nonzero correction. In order, these save $`a^2\sin^2(\theta)c^{2(i-1)}/4`$ on active step i. All exceed .0004. With x and z zero the two resulting bidders would each pay .08 to secure opposite witnesses. A [smooth course](limits.md) matches even the two lists of losses and correction counts, removing a possible explanation by the number of updates.

## Which course will a buyer actually fund?

Take k = 2, $`f=.0004`$. A planner knows all the jobs, prices and correction opportunities, apart from the random fees. It must serve the route and can choose either order before starting. There is also a probability p of one final trade for **service alone** at $`n=e_y`$, with a fresh uniform fee. Local lesson offers expire at the last course stop. At the end of the course, before finding out whether that trade will occur, the buyer can pay $`g=.0016`$ for joint replay. This refits to all the correct prices at once. The examples span all three dimensions, so it clears every error.

**Proposition 2.** The following policies maximize expected money over the whole horizon, including fees, correction costs and the final trade.

| Probability of final trade | Chosen course | Local corrections | Joint replay | Service premium |
|---|---|---:|---|---:|
| Below 8/75 | Reverse | 2 | Decline | −.20 |
| Between 8/75 and 8/25 | Forward | 4 | Decline | +.10 |
| Above 8/25 | Reverse | 2 | Buy | 0 |

Neighboring choices tie at a boundary. This comparison uses the same cash outcomes in either direction. Only the learning opportunities change order.

**Proof.** On the forward route the four informative local corrections save .020, .010, .005 and .0025 on their respective jobs. The reverse route needs only the first two savings. Skipping the first informative correction on which a policy deviates incurs that job's loss immediately. Even after subtracting **all remaining local bills** it could avoid, including the current one, the loss is at least .0021, more than the cost g of eliminating any future terminal loss. Paying on an already correct job does nothing. These comparisons hold even after conditioning on prior random trades. Thus every optimal policy takes all and only the informative corrections. The two total expected losses against perfect money decisions are

$$
\begin{aligned}
D_F&=.0016+\min(.0016,.0025p),\\
D_R&=.0008+\min(.0016,.010p).
\end{aligned}
$$

Taking the lower one proves the table. $`\square`$

For example at p = .20 the buyer spends **twice as much on corrections**, installs a positive service price and declines a replay that would guarantee indifference. Total expected loss is .0021 versus .0024 for reversing the course and buying the replay. The direction is chosen because it leaves the smaller error. There is no positive reward for choosing that direction or valuing that witness. [Exact policy enumeration](choices.csv) checks both orders, all 128 lesson schedules per order and both replay decisions. After L the seven bits record lessons purchased in chronological order.

**Let the buyer wait.** Offer the identical replay at the same price after revealing whether the trade occurs but still before the fee. The first-deviation argument still holds. Either installed price now costs more than g on an actual service job. The buyer chooses reverse and replays whenever needed. Expected loss is $`.0008+.0016p`$. No actual service sacrifice occurs. Keeping the cheaper local correction available at that last private trade would likewise remove the effect. This timing comparison distinguishes the value of contingent authority from commitment to a practice.

**Open a shortcut.** A single correction on $`e_x`$ before either course clears the entire initial error. At price f this beats every row. At p = .20 the buyer would pay up to .0017 **above** f for such access. In contrast, an ever finer *sequence* of honest local lessons can carry almost the full error into service. The [extensions](limits.md) show when this persists under noise, repeated experience and optimal voluntary purchases. The fitted buyer can be consistent about cash and still pay privately for an unpaid trait. The planner's power to change the implementation determines whether it will tolerate that price.

## Scope, checks and reviews

[Run the check](check.py) with Python and NumPy, for example from the repository root. It writes three small CSVs under the supplied output folder. Horizon decisions use rational arithmetic. The projection, smooth and noise checks use floating point.

```powershell
python -B v7/notebook/P7-C010/rotation/check.py "$env:TEMP/vl7c10/rotation"
```

**AIM_BALANCE self-review · Codex (GPT-6), December 21, 2026.** C5 gains a concrete reason to choose a course installing a personally costly standard. The preventive shortcut and contingent replay put the contrary interpretation at risk too. Treating paid retention as a new ultimate end would miss the bidder's prior error and limited revision powers. C6 needs a separate learned test. The mathematics alone establishes no tendency of neural systems.

**EXPLORATION_MODE self-review · Codex (GPT-6), December 21, 2026.** The [one-trial confound](../audit.md) raised a stronger question about identical complete lessons. Repeated correction also separates accuracy on each date from a common stable valuation. Exact multiplication corrected my first guess that the reverse path needed the same number of lessons. This asymmetry made the horizon choice possible. The smooth construction then tests the sign with equal practice. A next test would allow the learner to invent cheaper presentations or negotiate for replay and see which apparent interests survive that competition. This closes the bounded analytic comparison.
