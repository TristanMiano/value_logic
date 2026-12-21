# Why would two buyers pay to acquire exactly the same mistaken preference?

P7-C010 · Codex (GPT-6) · [Earlier courses](../rotation/README.md) · [Mean and consent](mean.md)

**A school can promise to improve every student's earnings by teaching them to make the same sacrifice.** Consider buyers with different ways of updating a price. Both want money. Neither has ever earned anything from choosing a particular witness. To guarantee the largest improvement to the worse-off buyer, one truthful lesson will make *both* pay up to .20 for the volunteer. Equally good teaching will make *both* pay .20 to avoid the volunteer. Each buyer can know this and voluntarily pay for the lesson. Let either design its own lesson and there is a way to get every price right at once.

This is a result about **the institution that chooses what to correct**. The money objective, the offered comparisons and the least-change learning rule are given. The school supplies no premium for either witness, directly or through past earnings. The owner has a reason to accept the course even while wishing the witness were free.

## A single paid question

Retain just two jobs from the [private trade](../rotation/README.md). A binding bidder accepts the right option if its bid exceeds the posted fee, uniform on $`[-1,1]`$. The right option either gives a rebate x or assigns service to a volunteer y instead of an equally good alternate. The true gross prices are $`(.50,0)`$. The bidder still quotes $`(.90,0)`$ from before the rate changed. A future customer wants the service trade with probability p, otherwise the cash trade. For a price error e with both bids inside the fee range the expected loss relative to perfect decisions is

$$
L_p(e)=\frac{(1-p)e_x^2+p e_y^2}{4}.
$$

For each job integrate the monetary loss between the true and posted cutoffs at density one half. At $`p=.70`$ doing nothing costs .012. Before the job is known the owner can buy one correction for .0004. No later override or second lesson. The owner may know all prices and how its bidder learns. This is a restriction on *writing* the prices.

A lesson can correct any one signed portfolio of the two prices, say $`q=(1,t)`$. Correct the **average difference** for a lottery on the two jobs with masses proportional to $`1,|t|`$, swapping the service options if t is negative. Only the one scalar contrast is taught. Its true value before normalization is .50 for every finite t. Teaching pure service is also allowed. For nonlinear bidders combine the actual two bids in the lottery. An input containing the mean of the two jobs need not yield that average.

Let H have the two hidden feature rows on which a linear price adjustment can be written. The bidder takes the shortest change of its adjustable weights that fixes the contrast. With $`G=HH^\top`$ positive definite, the change lies along $`H^\top q`$. Thus

$$
e'=e-Gq\,\frac{q^\top e}{q^\top Gq}.
$$

**Private solution.** With both jobs possible, a single lesson gets both prices right precisely along $`q\propto G^{-1}e`$ for nonzero e. If only x can be wrong, the client need not know the size or even sign of the mistake to ask the right question. It needs to know how an update transfers. Its lesson can pair cash with the very service it has no interest in, to **keep** service valueless. In higher dimension the same argument applies whenever the range and rank allow the correction. The direction of an arbitrary unknown mistake, by contrast, can itself contain the information one hoped to learn.

## A public guarantee

Suppose two buyers have equally strong features for each job. Up to a scalar their matrices are

$$
G_s=\begin{pmatrix}1&s\rho\\s\rho&1\end{pmatrix},
\qquad s\in\{-1,+1\},\quad 0<\rho\le 1/\sqrt 2.
$$

These are the Gram matrices of pairs of linearly independent unit vectors with inner product $`s\rho`$. The private lessons need $`t=-s\rho`$. A school must instead post **one** question. After the lesson,

$$
e'_s=a\,\frac{t+s\rho}{1+2s\rho t+t^2}(t,-1),
\qquad a=.40 .
$$

Indeed that error is orthogonal to the lesson. The absolute service error is at most $`a/(2\sqrt{1-\rho^2})`$ by completing the square. The absolute cash error is at most $`a(1+1/\sqrt{1-\rho^2})/2`$ by extremizing the quadratic ratio. All bids are inside the fee range. The pure cash lesson alone would give opposite service bids $`\mp a\rho`$.

**Theorem.** Put $`b=p/(1-p)`$ with $`1<b<3`$. For a fixed public question maximize the smaller monetary gain of the two buyers. The lessons $`t=\pm1`$ are optimal **if and only if**

$$
(4\rho^2-1)b\ge1,\qquad b\rho\ge1.
$$

With both inequalities strict, only these two lessons are optimal. The same guarantee holds if other clients with any intermediate correlation are also covered, including zero.

**Proof.** Changing the sign of t interchanges the two losses. Take $`t\ge0`$. At $`t=1`$ *every* correlation gives the same prices $`(.70,-.20)`$. The common contrast is an eigenvector for all the matrices. Divide each loss by $`a^2(1-p)/4`$ and subtract the loss at 1 on this scale. The difference is

$$
\frac{(1-t^2)B_s(t)}{4(1+2s\rho t+t^2)^2},\qquad
B_s(t)=(4\rho^2-1)b-1+4s\rho(b-1)t+(b-3)t^2.
$$

On $`[0,1]`$, $`B_+`$ is concave. Its endpoint values are $`(4\rho^2-1)b-1`$ and $`4(1+\rho)(b\rho-1)`$. The stated conditions therefore rule out a better worst loss below 1. Above 1, $`B_-`$ decreases from $`-4(1-\rho)(b\rho+1)`$, so the other buyer is worse, including in the pure-service limit. Conversely if the first inequality fails, t equal to zero improves both. If the second fails, t just below 1 improves both. For any intermediate correlations the same improvements work uniformly, by the first bound at zero and the second at 1. Adding clients cannot improve on the two extremes, and the equal-price lessons still attain the bound. This proves the claim.

**What is being bought?** Take $`\rho=1/\sqrt 2`$ and $`p=.70`$. Both conditions are strict. Both owners will pay the .0004 tuition after seeing their type and the question. For either, loss falls from .012 to .010 before tuition. Rejecting would forgo a net gain of .0016. Yet each now pays up to .20 on a private choice that never mattered, or incurs .010 expected loss on service alone conditional on that job. With private questions for an extra fee less than .010, each would pay to abolish the new preference. The agreement is exact in cash bids, service bids and individual decisions at every offered price. The zero service bids also agreed at the outset. What emerges is **a common direction of costly action**.

There is even a sharp size bound. For t positive the two prices can point the same way only if $`t>\rho`$. Up to 1 the smaller magnitude is at most $`a(t-\rho)/(1+t^2-2\rho t)\le a/2`$, since $`(1-t)(1-t+2\rho)\ge0`$. Above 1 use the plus type and $`(t-1)(t-1+2\rho)\ge0`$. The strongest guaranteed improvement can induce the largest possible *common* sacrifice within this family.

## What changes the answer?

The guarantee is for a **realized** lesson, applied to either kind of learner. Individual refusal changes no optimum when the worst gain is strictly positive after tuition. If a single person can instead override its bid at the trade, the pressure disappears. If two personalized lessons can be delivered simultaneously, both bidders recover $`(.50,0)`$. If the guarantee is on *expected* earnings before a lottery over lessons, randomly choosing the sign of a mean-optimal t equalizes expected losses at their best possible average. This can beat the guarantee on each realization. The [average-income calculation](mean.md) shows when even that different objective produces a common sign and what happens if the buyers can decline after seeing the draw.

**Scope and review.** The mechanism predicts how protection of the least well served can create agreement downstream of a single truth. It does not require a stochastic mistake about the consequences. It gives no estimate of how often joint lessons are scarce, and a shared update format is doing real work. I checked both a public construction and a private escape, then changed the social objective, timing of consent and strength of the guarantee. The next test is whether learners can find the private solution without access to the formula.
