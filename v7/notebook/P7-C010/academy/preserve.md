# Which freedom can a common school preserve?

P7-C010 · Codex (GPT-6) · [The first commitment](lottery.md) · [The decision after a lesson](opposed.md)

**The school can respect every private premium for one service and still make a decision about which differences to preserve.** The guarantee fails in two different ways. Someone might care about what happens on two occasions. Or a lesson might protect the average client with a particular kind of training, making a predictable change to each member of that group.

## One decision, two decisions

At the [optimal lottery](lottery.md) the two old bids get **the same** offset, equally likely to be about +.16503 or −.16503. Thus the absolute price gap is .20 on *every* draw, unchanged. Both act in the same direction at a zero fee. For independent uniform fees on two simultaneous service jobs the chance both get the volunteer increases by about $`.16503^2/4=.00681`$, from the covariance of the two purchase probabilities. The probability of different assignments falls by twice as much. Give them one common fee instead. The chance of different assignments is then the absolute gap divided by two, .10 before and after. All this occurs with unchanged individual frequencies.

Now suppose each client gets two consecutive service jobs and keeps one installed rule. Preserving both the chance of delivery and the chance of two deliveries would require matching $`E[P]`$ and $`E[P^2]`$ for a random acceptance probability P to those of its original constant. That forces zero variance. The original bids would have to survive each lesson separately. This is impossible. From the update, the plus bid can be retained only at $`t=4`$ or $`-2/3`$, the minus bid only at $`t=-4`$ or $`2/3`$. The two lists have no intersection. These claims use independent posted fees. Redrawing on reset copies for independent jobs restores each individual's sequence law, at a cost if instruction must be repeated. It does not remove coordination across people who take the same draw.

## One more person of each kind

Let the service feature have correlation r with cash. Denote the old service bid by h and the cash error by a. The change in the service bid under one correction is

$$
\Delta z=-\frac{(r+t)(a+th)}{1+2rt+t^2}.
$$

**Two distinct histories with the same transfer rule can force the question.** Suppose a public lesson lottery protects the mean service bid for two clients with the same r and independent pairs $`(a,h)`$ (linearly independent as vectors). Take expectations in the display. With denominator H, we must have both $`E[(t+r)/H]=0`$ and $`E[t(t+r)/H]=0`$. Hence $`E[(t+r)^2/H]=0`$. Every lesson is $`t=-r`$ almost surely. The pure service limit contributes one to that last integrand. A single extra client requiring a different correction can already preclude exact protection. This statement concerns bids, or frequencies with uniform fees when service bids do not clip.

A constructive recovery is **one question per distinct r**, not one per person. The forced question leaves every service bid in that group untouched. The cash error becomes rh, so every buyer whose old absolute cash error exceeds $`|rh|`$ saves money (within the fee range). The buyers need not tell the teacher how much they value the volunteer. The ability to sort them by how they revise is valuable even if none can be sorted by what they want.

## A sharp cost of protecting the group average

Start again at $`r=\pm2/3`$, $`a=.40`$. Replace each original client by two with the same correlation and bids $`h_s\pm\epsilon`$, $`h_s=-.10s`$, where $`0<\epsilon\le.10`$. Choose *any* public lottery, one actual correction guaranteed, to minimize the largest absolute change in the **expected** service bid of the four clients. The best possible disturbance is

$$
\epsilon\,\frac{89-\sqrt{1489}}{134}\simeq .37621\,\epsilon .
$$

The very same [two-question lottery](lottery.md) attains it. It preserves each side's average, moving both members systematically toward that average. With a .10 deviation, the least possible worst movement in the probability of receiving the volunteer on a service job is about **1.88 percentage points**. Two tailored lessons bring it to zero. Permitting inactivity also brings the disturbance to zero at the cost of forgoing improvement. The requirement of a real correction matters.

**Proof.** The criterion is convex in the distribution. Flipping the sign of t exchanges the groups with service signs reversed. Mixing with this reflection cannot increase the maximum absolute movement. For a symmetric distribution use $`u=t^2`$, $`Q=9u^2+2u+9`$, and

$$
M(u)=\frac{9u^2+25u-24}{10Q},\qquad J(u)=\frac{u(9u+1)}{Q}.
$$

Averaging the displayed update over signs gives mean changes $`sE[M]\mp\epsilon E[J]`$ in the two members on side s. No service bid clips. The base absolute bid is below .4, and the coefficient of a perturbation in h is $`(1+rt)/H`$, of magnitude at most $`(1+1/\sqrt{1-r^2})/2`$. The worst absolute shift is therefore $`|E[M]|+\epsilon E[J]`$.

At $`u_*=(\sqrt{1489}-25)/18`$, M is zero and J equals the coefficient in the claim. Put $`k=J'(u_*)/M'(u_*)=110/67+1600\sqrt{1489}/99763`$, between 2 and 3. Then

$$
J(u)\ge J(u_*)+k M(u).
$$

Indeed after multiplication by Q the difference is a quadratic with a double root at $`u_*`$ and leading coefficient $`9(1-J(u_*)-k/10)>0`$. As $`\epsilon k<1`$, this bound gives the stated minimum for any distribution. Equal weights on the two signs attain it.

**Who would participate?** At perturbation .10, the positive direction under this lottery produces prices −.31924 and −.21083 on the plus side and −.13558 and +.00552 on the minus side. The strict unanimity of the two-person result is already gone. Direct substitution gives cash gains .004724 for each initially neutral bidder and .007194 for each initially more opinionated one. Deduct .0004 and even the worst personal service effect for a .10 premium, at most .70 times .10 times .018811, and each gains over .003. The initially neutral plus buyer loses probability of delivery. If that owner has a positive premium over .329 it would refuse.

**Review.** Protecting a class's average choices can hide a predictable loss of variation inside that class. The sharp bound is on a movement in service probabilities. Its interpretation as *harm* depends on the client's objective. I compared individual and aggregate protection, one and two occasions, public and distinct lessons. The guarantee for arbitrary service premiums covers risk-neutral additive service value with these offers. It does not authorize treating an entire private standard as preserved.
