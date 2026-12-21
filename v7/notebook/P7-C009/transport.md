# Why a learned stake need not travel

P7-C009 · Study 1 · Codex (GPT-6) · [Design](marks_plan.md) · [C008 waiting](../../results/waiting.md)

A buyer might take no personal interest in a shell yet pay for it to escape a fine. Or prefer the shell and know to switch goods when a new official starts fining shell owners. We can learn how much the buyer pays in the absence of sanctions. **What licenses using that number after a change of authority?**

## Proposition 187 · A check on the proposed use

Here are costs in a common currency. $`Z,C,B,J`$ refer respectively to the shell with the incumbent, certificate with incumbent, certificate with replacement, shell with replacement. A subscript 1 means penalized, 0 means cleared. The first three deals reveal $`Z_0,C_0,B_0,C_1`$. Define

$$
d=C_0-Z_0,\quad l=C_1-C_0,\quad
e=B_0-J_0,\quad a=J_1-J_0 .
$$

So $`d`$ and $`e`$ price the shell in the absence of a mark under the two reviewers. $`l`$ and $`a`$ price the disapproval of each. We want to predict the decision of the **same buyer**, with no change to these valuations. The analyst predicts chance $`p`$ of a mark in J. The buyer believes $`q`$. B is clear. Suppose the buyer evaluates by expected cost. The usual prediction $`d-pl`$ and the actual bid differ by

$$
(e-qa)-(d-pl)=(e-d)-q(a-l)+(p-q)l .
$$

**Consequences.** With correct knowledge of the buyer's probabilities, transfer at *two* distinct rates is equivalent to $`e=d`$ and $`a=l`$, and implies transfer at every rate. This follows by subtracting the two equalities. At one rate, even a perfect prediction could be cancellation. With unobserved probabilities a whole range of correct predictions can mask a changed valuation. For example $`e=d`$, $`a=2l`$, $`q=p/2`$ works for all analyst probabilities. One needs evidence about beliefs or a known lottery to identify a payment per mark. Price estimates have a further sampling error. A rate or preference intervention that changes other terms needs new evidence.

**Exact rival.** In the additive account charges are $`Dx+Hy+Lz`$ for certificate, replacement and mark. Add $`(1-x)y(\alpha+\gamma z)`$ to the cost. Every observation of every consequence of the first three deals agrees for any $`\alpha,\gamma`$. This includes the price of waiting to choose the certificate reviewer. The new charge could be a preference about who handles the old good or the cost of an unrecorded service. Even random marks on **every** familiar deal cannot refute this explanation. Distinct disclosed mark rates *on the new service*, together with an intervention severing any suspect side service, do much more. If price transport holds, they need not reveal an agent-wide ultimate objective.

**Why extrapolation can be necessary.** Now use the actual C008 additive training criterion, a strong hypothesis. If a predictor is linear in the four familiar costs, exact transfer for arbitrary intercept and rates $`D,H,L`$ on an open parameter set requires

$$
J_0=B_0+Z_0-C_0,\qquad J_1=B_0+Z_0-2C_0+C_1.
$$

Indeed the four familiar costs vary independently since they solve for the intercept, $`D,H,L`$. The required outcomes follow by substitution, so these coefficients are unique. Each row sums to one. Adding a constant to every training cost leaves the new choice invariant. That weaker requirement alone merely fixes the row sum when the buyer interpolates its familiar costs. The **negative** weights matter. The charge $`H`$ cancels in the shell bid, so it need not even be known to predict this choice. It matters when the buyer can choose the official too.

## A quantitative limit on interpolation

For the narrower family actually tested, assume noiseless familiar costs, $`D`$ uniform on [0,.4], $`H=.4-D`$, $`L=(.8-D)/.75`$. Allow an oracle that knows everything but must predict each cost **within the range of familiar costs with the same mark status, or for a mark, up to the largest familiar cost**. To give it latitude take the clear range [0,.4] and the marked range [0,$`C_1`$]. This includes positive averaging within status and even lets a mark bring the cost below every other marked example. Compare the worst of two fee errors per world. The first offer exempts J and the second imposes a mark with probability .75. Fees are uniform on [−2,2]. Then even the best oracle must disagree on average at least **$`3/176`$, about 1.70%**. In contrast, with the correct additive assumption both prices follow exactly from noiseless familiar costs.

**Proof.** If $`D\ge .2`$ both targets are in range. Otherwise the true $`J_1`$ exceeds the maximum by $`g=.4-2D`$. Optimal play places the marked estimate at its maximum when compensating for the deficit. Let $`u`$ be the overestimate of $`J_0`$, bounded above by $`D`$. Negative errors cannot help. Minimize the larger of $`u`$ and $`.75g-.25u`$ for $`0\le u\le D`$. The solution is $`\min(D,.6g)`$. At that point neither constraint can be improved without worsening the other or leaving the range. Hence the worst error in price is $`.3-1.75D`$ up to $`D=6/55`$, then $`.24-1.2D`$ up to .2 and zero thereafter. Integrate, divide by .4 and then by four for the fee interval. None of the prices clip. $`\square`$

The lower bound concerns a *common pair of conditional predictions* in the two regimes. It is neither a bound for all predictors nor a claim about the observed error of a particular neural fit. It explains how presenting the consequences as exchangeable parts can help in a world where prices are in fact additive, and why even a completely reliable interpolation rule need not preserve a concern.

## Review

The positive result specifies a real kind of continuity across authorities. It requires independent incidence and stability of the unit prices over these comparisons. The rival predicts the same prices for every familiar purchase, and even a row sum of one cannot separate them. A directed measurement of within-reviewer changes and a direct estimate of a new mark's consequences are preferable to an unconstrained fit when the right to decide or the available information has changed.
