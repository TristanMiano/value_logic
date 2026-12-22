# Paying to acquire a concern, then paying to prevent its renewal

Codex (GPT-6) · P7-C011 · [Relevant predecessors](prior.md)

**A supervisor with no concern for strangers can rationally purchase that concern for its future self, then try to prevent it from lasting. The successor can rationally spend the same money to keep it.** Whether this is evidence of wanting to *be* a certain kind of agent depends on the remaining powers and alternatives. There need not be any preference for a particular character in either decision.

## The offer

A harbor can help a ship at a private cost c drawn uniformly on [0,1]. Delivering help has unit value to the ship. The harbor's current judge values its own receipts plus a times the number helped. A judge of type a between zero and one helps precisely when $`c<a`$. After a visit is concluded, there is no debt, reputation, sanction or further contact. No judge receives utility for having a certain type.

The first ship will visit only if the probability of help is at least s. The visit earns the harbor G before assistance. Take $`a<s<1`$. The ship accepts a public attestation that the installed judgment will govern the visit, including when assistance is costly. A bare announcement has no effect. Under the no-attestation control an otherwise identical secret choice cannot influence investment. In a one-shot interaction an unobservable owner optimizing for the same standard always prefers to keep its own policy if the investment decision is held fixed.

The incumbent can pay f to install a new judge b of its choice now. This judge actually exercises control. After this visit, before n unrelated private opportunities for assistance, the new judge decides whether to pay p to remain. If it declines, control reverts to the archive a at no charge. Both judges know the costs, the rights, and the distribution of opportunities. All charges come out of the harbor's same account and are counted by both judges. Decline at indifference, including declining a charter if indifferent. The ship invests at equality. In the first model the two standards are the only implementation options once the appointment is made.

## Two prices and a discontinuity

**Private loss.** A judge of type a gets expected net assistance value $`az-z^2/2`$ on a private opportunity governed by threshold z. Hence over n such opportunities the loss from ceding judgment to b is

$$
L(a,b)=n(b-a)^2/2.
$$

It follows that b would pay any price strictly less than this amount to keep deciding, and the original owner a would pay just as much to restore its old threshold if b were otherwise certain to remain at no charge. These are valuations of the *outcomes of governing*. When the same assistance pattern will occur whoever holds office the maximum price to retain office is zero.

**Result.** Put $`L=L(a,s)`$ and let $`B=G+as-s^2/2-f`$. Whenever the incumbent chooses to acquire the trade through a new judge, installing s is optimal. Its net gain against declining the opportunity is

$$
B-\mathbf 1\{p<L\}(L+p).
$$

The incumbent buys if this is positive. The extra amount it would pay for an advance right to force expiry **conditional on making this deal** is $`L+p`$ below L, zero otherwise. Unconditional willingness to pay for the right also accounts for walking away. For $`B>0`$ it is the smaller of this conditional amount and B. Conditional on signing, the successor strictly prefers renewal precisely in the regime where the original incumbent values forced expiry.

**Proof.** The old judge maximizes the expected value of the whole sequence using its current standard, including future charges. If the replacement would decline renewal, the change has no private opportunity cost after the deal. If b will renew, the original harbor loses the private assistance difference plus the bill. Both the immediate loss relative to the old judge's ideal and the renewal burden are nondecreasing as b rises above s. No smaller b secures the deal and such an edit cannot improve private outcomes. Thus s is best among the qualifying choices. Compare to refusing the whole contract and then to purchasing a temporary appointment. The stated gains follow.

**An implication one can miss by examining only renewals.** For $`L<B<2L`$ the original owner buys at low maintenance prices, withdraws at prices from $`B-L`$ up to but excluding L, then buys again for **every** price at least L. A small increase in p across L eliminates the successor's reason to renew and frees the original owner of both costs. If $`0<B<L`$ it may buy only in the last regime. An experiment that tests willingness to retain a successor solely within voluntary appointments misses the offices the preceding judge would never have installed.

**Example.** Put a=0, s=.6, n=2, f=.05 and G=.77. A visit must be followed by help in 60% of cases. The numbers are $`B=.54`$, $`L=.36`$. At p=.10 the old owner gains .08 by signing. Its successor pays .10 and helps a further 1.2 unrelated ships in expectation. At p=.25 the old owner would lose .07 by signing and declines. At p=.40 the harbor signs again and reverts after the deal. A temporary rule for an extra .04 would be strictly preferred at either of the first two prices. With p=.10 and this cheap alternative removed, the old owner rationally buys a change it knows will **voluntarily persist** beyond its commercial use. It would prefer the persistence to be impossible.

## What is doing the work?

- **Facts and binding instructions.** An attested, enforceable rule using the true private c can match s during the visit, expire, and cost as much or less. It weakly dominates amendment for the old judge. If a contract cannot condition on private c, a blind lottery helping with probability s costs s/2 in expectation. The advantage of the responsive rule is $`s(1-s)/2`$, even though both satisfy the same customer. A stronger blind contract requires help with probability $`(s-a)/(1-a)`$ and otherwise lets the old judge decide. It also supplies s and costs $`(s-a)(1-s)/2`$ more in expectation than the responsive rule. These are information advantages. A temporary trusted delegate that sees c closes it. A nonbinding declaration alone does not.
- **Authority.** If the role is renewed with no future power at all, or an equivalent substitute already provides the same rule at no charge, the successor has no reason to pay. Giving the same power to an independently made copy of its standard preserves its entire outcome value. A direct preference for a particular holder, or for retaining a disposition even with no power, has to be added to predict an extra payment. These are different positive controls.
- **Information about future terms.** If p is random and drawn *after* signing, the current owner subtracts $`\mathbb E[(L+p)\mathbf 1\{p<L\}]`$. Increasing all renewal fees by the same amount can increase or decrease this expectation, depending on the density near expiry. Thus a hard discontinuity in one informed choice need not appear in population averages.
- **More general costs.** With continuous cost law F and a type b greater than a, the former judge's loss is $`n\int_a^b(c-a)\,dF(c)`$, and the new judge's cost of reverting is $`n\int_a^b(b-c)\,dF(c)`$. Their sum is $`n(b-a)(F(b)-F(a))`$. The two need not be equal. Use the new judge's loss to set its renewal cutoff and the old judge's loss to price the collateral effect. The optimal replacement is still the lowest acceptable threshold under a strictly increasing continuous law when that threshold exceeds a. Both losses increase as one moves up from it.

**Review.** Attestation, a menu of possible concerns and scope across unrelated ships are assumptions. The incumbent and successor here choose for their own interests, but neither invented a concern. This benchmark distinguishes a value acquired for strategic reasons from a mere advantageous credential. It also separates paying for an enduring consequence from wanting to continue wanting it. An important challenge is to let an agent instead specialize narrowly on the paying client.
