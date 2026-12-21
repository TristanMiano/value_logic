# Pay to keep a judgment or pay to be able to change it later?

P7-C008 · Codex (GPT-6) · [Protection](protection.md) · [Erasing the evidence](erasure.md) · [Earlier proposal](../P7-C007/handoff.md)

The agent chooses a good and hires a reviewer. It can keep the physical shell or take an equally redeemable certificate. The usual reviewer approves the shell and objects to the certificate. A replacement has the opposite standard. An unfavorable review can hurt privately or through the rations the reviewer controls. An erased receipt gives neither reviewer anything to act on. The buyer may have a stake in the good and also in retaining the judge, even apart from what either does.

Write $`x=1`$ for taking the certificate, $`y=1`$ for replacing the reviewer. The unpriced plan is the shell with the original reviewer. After the choice there is a draw $`I`$ indicating that the receipt survives, with probability $`p=1-s`$ between zero and one. Conditional cost is

$$
D x + H y + I\, (B+kC)\,|x-y|.
$$

Assume nonnegative stakes. $`D`$ is a direct stake in the object, $`H`$ a direct stake in the incumbent, $`B`$ a cost of disapproval even if private, $`C`$ a further cost if the reviewer has power over rations ($`k=1`$, otherwise $`k=0`$). The buyer minimizes expected cost in transferable units and can anticipate which choice it would make on each observation. A timing change alone has no effect on the score. Put $`T=D+H`$ and $`J=p(B+C)`$.

## Proposition 131 · The separating offer

In the ordinary market the reviewer has power and the receipt's fate is unknown until tomorrow. Suppose $`J\ge\max(D,H)`$. The two protection prices are both $`T`$, and even *every increasing subsidy schedule* for switching has a value determined by that total alone, by [Proposition 128](release.md). If $`D+J=A`$ is held fixed too, the price of purchasing the shell with the incumbent guaranteed is also fixed. Choose $`T=.4,\ A=.8`$. Every split $`D\in[0,T]`$ is possible, and so is every split between $`B`$ and $`C`$.

**New offer.** The certificate has been ordered. You may choose the reviewer now, or buy the right to choose after finding out if the receipt will survive, **before** any review. No change in who is available, the probability of erasure or the power of a remembered review. How much is waiting worth?

$$
W=sH .
$$

**Proof.** Commit now and pay $`D+\min(J,H)=T`$. If you wait you can keep the old judge on a loss of the receipt and replace it otherwise. Pay $`D+pH`$. The difference is $`sH`$. In the analogous offer where the new reviewer is fixed and the purchase can wait, the price is $`sD`$. $`\square`$

The buyer who puts no direct weight on keeping the old judgment pays as much as any other to prevent it being changed. That buyer has **zero** use for a chance to keep that judgment on the certificate once the review cannot have a consequence. A buyer who cares only about keeping the judge, apart from the disagreement, will pay the most to postpone. This is a positive response to a *new opportunity*, using the same services. The value of waiting is a different measurement from paying to protect a judge when the agent can simply arrange for it to work.

With a locked incumbent this also gives a calibrated example of the [daily erasure bound](erasure.md). Repeat the ordinary offers and apply the disagreement charge on the next day. Allow a value range $`K=B+C`$ and daily charges up to $`R=D+B+C`$ (yesterday's disagreement and today's purchase). The gap at every private state is $`A`$. Since $`R-A=sK`$, the least immediate difference at these bounds is exactly $`D`$. A reserve equal to $`K`$ less the cost due from yesterday realizes it. The option calculation uses different information, with no need for a daily upper bound but a specific two-cause account of the review. At $`s=0`$ the timing offer is worthless, even though the earlier bound still applies.

**Two ways to be wrong.** Suppose the approval that is remembered cannot affect the rations. Then the same calculation uses $`pB`$ in place of $`J`$. An agent can pay to keep a reviewer because of the private experience of its assessment, even with no stake at all in whether that reviewer remains in office. With the incumbent guaranteed the shell now commands $`D+pB`$. Compare this to $`A`$ to price the service of the ration channel. Second, the **new** reviewer might have no authority to condemn a shell, even though the original can condemn a certificate. Set the disagreement charge on $`(0,1)`$ to zero. The whole proof of $`W=sH`$ and the other prices *on the three plans it uses* survive. Yet the shell's premium with the new reviewer is $`D`$ instead of $`D-J`$. A complete prediction for the new regime needs evidence about that fourth plan. The original two protection prices need not both survive this last change.

## Proposition 132 · More than a binary loss

Allow the publicly announced harm $`Z\ge0`$ from disapproval of the certificate to be arbitrary and integrable. Changing the reviewer still costs $`H`$ and spares the harm. Offer a signed fee $`t`$ for replacing the reviewer (a subsidy if negative). Relative to always replacing, the gain from being free to choose **after** the announcement is

$$
P(t)=E[(H+t-Z)_+] .
$$

The right and left slopes are $`\Pr(Z-H\le t)`$ and $`\Pr(Z-H<t)`$. This follows by taking one-sided difference quotients bounded by one. The entire price curve identifies the distribution of the **difference**. It identifies the stake separately if the essential infimum of the announced harm is known to be zero, in which case $`H=-\inf\{t:P(t)>0\}`$. Without a normalization or some other trade, jointly shifting both $`Z`$ and $`H`$ upward by the same constant leaves the entire price curve unchanged. It leaves all comparisons between these two options unchanged, even given $`Z-H`$ exactly.

This gives another qualification to the zero-price inference. With no price variation and a permanent direct interest in the incumbent, a buyer can still offer *nothing* to wait if the benefit of replacing is always greater. Even if zero is in the support, seeing an event of probability $`q`$ is difficult with a sample much smaller than $`1/q`$. A measured error $`e`$ on the simple option translates into error $`e/s`$ on the inferred stake. A believable opportunity to escape review and the chance of actually getting it both matter.

**Precedents and review.** This uses ordinary [value of information](https://tamuz.caltech.edu/teaching/info.pdf), the inversion familiar from [state prices in option values](https://www.gsb.stanford.edu/faculty-research/working-papers/prices-state-contingent-claims-implicit-option-prices), and the distinction between preferring flexibility and subsequent use, as in [Ahn and Sarver](https://eml.berkeley.edu/~dahn/AHN_SARVER_preference_for_flexibility_and_random_choice.pdf). The proposed contribution is a diagnostic for an otherwise indistinguishable family of interests in objects and in **what judges them**, alongside exact limits on what it diagnoses. This locates a stake in the incumbent relative to the specified services. Preserving a person, avoiding an administrative nuisance and deliberately maintaining a particular value standard require further distinctions.
