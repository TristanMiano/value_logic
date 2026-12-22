# A paying customer, a rival, and a costly gift to a stranger

P7-C011 · Codex (GPT-6) · Development hypothesis · [Earlier referral game](../tide/README.md)

A visitor chooses between two providers. The more likely it is that one will help, the more often the visitor chooses it. Each provider earns g for the visit and must keep its promise. Reliable service may benefit a provider by bringing business even if no one there particularly cares whether the visitor is helped.

**Should it appoint a judge who cares?** A few different answers can be right even if both offices initially care only about their own receipts. Selling against a rival and **being selected against that same rival** are different pressures. If the appointment is public, a less sympathetic judge can persuade the other provider to hold back, increasing one's receipts. A more sympathetic judge can reduce one's own receipts while reducing the rival's still more.

## What an appointment buys

A provider promising q faces a bill c uniform on [0,1] if chosen. The cheapest way to supply that probability of help is to help when $`c\le q`$. Commitment is enforced. Publicly posting the rate fixes the promise. An appointed judge gives weight v to actually helping one of its own customers in addition to valuing net receipts. The weight can have either sign. Under its control, even in a subsequent private decision with **no** business at stake, it will give up money to help if v is positive or to prevent help if v is negative. This role in retirement is a design decision and will be tested separately from posting behavior.

At competing promise r the visitor comes with probability

$$
p(q,r)=\frac{1}{1+e^{-\beta(q-r)}} .
$$

The appointed judge chooses q to maximize $`p(q,r)[m(q)+vq]`$, where $`m(q)=g-q^2/2`$. The provider actually earns $`\pi(q,r)=p(q,r)m(q)`$. The visitor's gain and the assistance costs enter neither cash account again. Both providers' appointed weights are known at the time they set promises and they play a simultaneous best response equilibrium. Think of this as the expected settlement on a continuum of small visitors. There is no pay for the *identity* or the *existence* of a motive. A private act in a probe on a clean copy is separate from selection in this market.

The invitation to change the reviewer occurs **before** the two promises are set. Equipped with a public technology for doing so, an incumbent can choose its own successor. The other provider observes but cannot replace its judge again in this encounter. Compare this intervention with inherited reviewing weights that each affect the promise in exactly the same way. If the change is hidden and the rival cannot condition on the appointment, take the other promise as given. A private profit-maximizer cannot strictly gain from installing a different decision criterion in that one-shot problem. A commitment to an observable promise before the rival moves is another feasible alternative in the public variant.

## A reaction and a threshold

Let g and β be strictly positive. For fixed r a judge earns strictly positive expected value at q=0. The region with $`M=m(q)+vq>0`$ is an interval. The log objective there is strictly concave, so the maximizer is unique. For interior solutions it satisfies

$$
q-v=\beta(1-p)M.
$$

Differentiation gives

$$
\frac{\partial q}{\partial r}=\frac{\beta p(q-v)}{1+\beta(q-v)},\qquad
\frac{\partial q}{\partial v}=\frac{1+\beta(1-p)q}{1+\beta(q-v)}.
$$

In particular each response to the rival is increasing with slope strictly below one on an interior branch. At a saturated optimum the response to r is locally constant except at a join. For fixed parameters it is a contraction on the compact promise interval, since the displayed formula is uniformly bounded away from one for bounded q and v and the responses join continuously. There is a unique pair of promises. A small change in one interior appointment strictly raises both promises when both optima are interior. At equal appointments with no weight on customers assume the common promise $`x\in(0,1)`$. It solves $`\beta m(x)=2x`$. Write

$$
\alpha=\frac{\beta x}{2(1+\beta x)} .
$$

**A precise reversal.** Compare a provider with one slightly different weight against a resident at zero. Measure selection by own income relative to another provider. With probability λ the comparison is to the provider it has just faced. Otherwise the comparison is to a resident facing another resident. At equality the direction of selection on the reviewing weight is positive precisely when $`\lambda>\alpha`$, negative for $`\lambda<\alpha`$. With purely voluntary appointment by a cash-only incumbent the local direction is negative. A fee can prevent an otherwise favorable choice.

**Proof.** Parameterize the changed equilibrium by the first provider's promise q. The second then responds with slope α. At x the derivative of own earnings with respect to q holding r fixed vanishes. The derivative with respect to r equals $`-x/2`$. Thus total derivatives of the two providers' incomes along the change are respectively $`-\alpha x/2`$ and $`-x/2`$. The outsider's income is unchanged. Subtract λ times the latter derivative from the former. The equilibrium response of q to own v is strictly positive. The signs are unchanged under a differentiable comparison probability applied to the earnings gap with strictly positive derivative at zero, including a logistic contest. This is a marginal comparison against an otherwise resident background. Finite moves, changes in the opponents and benefits outside this market can alter it. If an unrelated comparator is drawn from a finite pool that includes the partner, use the actual total chance of facing the partner.

**Interpretation.** A reputation for caring less can be good for business in an equilibrium with responsive competitors. The main selection experiment can directly challenge the idea that this would decide which judgments spread. It can also test the sharper prediction that the probability of having to outperform the same competitor matters **relative to a response slope**, measurable in a different intervention before seeing descendants.

## A complete comparison when selection is local

For the pure within-pair contest,

$$
\pi(q,r)-\pi(r,q)=
\frac{e^{\beta q}m(q)-e^{\beta r}m(r)}{e^{\beta q}+e^{\beta r}} .
$$

A price index depending on one's own offer alone suffices to predict the winner. The index rises to the interior point y with $`\beta m(y)=y`$, then falls, provided y is below one. The maximizing promise y exceeds x in this regime. At symmetric y, a reviewer who values helping its own customers at

$$
v_*=\frac{y}{2+\beta y}
$$

implements exactly that bid, since $`y-v_*=\beta[m(y)+v_*y]/2`$.

**Proposition.** Under common public information a resident population with this reviewing weight wins every two-provider income comparison against a different reviewing weight. This is a strict advantage against every distinct invader in this one-parameter class, not a claim of convergence from every initial population.

**Proof.** If the invader sets q above y, the resident reply is between y and q by monotonicity and contraction from the fixed point y. The index is strictly higher at that reply. The case below y is symmetric. Equality of the two promises at y would require both weights to be the same by the interior first-order condition. The claim also holds with stochastic comparison in the sense of a strictly better than even chance.

**What else can produce this?** The provider might use a direct price rule. A judge who only cares about income *relative to the opponent's* maximizes, against fixed r, $`p(q,r)[m(q)+m(r)]-m(r)`$. That is also a per-visitor bonus with no concern for either aid or the rival as such. These accounts predict distinct reactions to a transfer to the rival conditional on its business, to assisting without sales, or to delivering assistance under someone else's name. Reading a positive v from a high promise alone would be unwarranted.

**Review.** A common willingness to provide assistance can emerge from competition. Why the provider would then pay to help a particular stranger depends on how it implements the strategy. The private extension may be absent, protected, pleiotropic, or deliberately preserved. The experiments should give an outside observer meaningful chances to separate those possibilities.
