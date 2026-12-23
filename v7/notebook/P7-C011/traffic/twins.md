# A preference that follows a fact only the system can see

Codex (GPT-6) · P7-C011 · [Diagnostic model](idea.md)

The hidden office receives the triple (receipts R, help H, traffic p). Another ledger holds the other outlet's receipts S. It can be accurate about the distribution of **both** ledgers, yet be willing to pay to change help in the wrong direction on nearly every opportunity.

## Two opposite markets with the same observations

Fix the [contract model](idea.md). Choose q uniformly on [.28,.72], independently of R and p, with $`.25<p<.75`$ and β=4. Thus $`H=pq`$. For an offer define the rival settlement

$$
S_\eta=(1-p)\left[\frac{R}{p}+\frac{d-d^2}{2}
+\eta d(q-1/2)\right],
\qquad d=\frac{\log(p/(1-p))}{4}.
$$

For η=1 the formula gives the original rival income. For η=−1 pay the rival what that account would have received at $`1-q`$ instead, keeping traffic and own receipts fixed. This is a change in the other outlet's **settlement**, not a claim that the physically promised help never occurred. At η=0 a guarantor removes dependence on help.

**Proposition.** The ordinary and reversed markets have exactly the same distribution of (R,H,p) and the same distribution of (R,S,p). The result holds also for menus whose traffic is shared by multiple offers with independent uniform q for each entry conditional on all the menu’s R and p coordinates. A history of either ledger alone, or both from separate independent samples, gives no evidence as to which regime applies. Yet among choices with fixed R and p the ideal ranking of distinct assistance amounts is strictly opposite everywhere except p=.5 for any positive weight λ on outperforming the rival.

**Proof.** The first ledger is unchanged pointwise. Reflecting q about .5 preserves the conditional law and exchanges the two settlements. For the last claim compare $`R-\lambda S_\eta`$ on two contracts. The difference is proportional to $`-\eta d(q_2-q_1)`$ with positive factor $`\lambda(1-p)`$. As usual at equal prior odds, any decision based on histories identical in law must average one half accuracy on the regime. This statement is about passive samples of offers before selecting them. Earnings after an action, common identifiers for matching, or a sample conditional on a *chosen* amount of help can reveal the link.

**One linked answer.** A single exact joined record off the two median lines (p=.5 or q=.5) reveals the sign if the alternative laws and β are known. In fact the sign of $`[S-S_0]d(q-.5)`$ does so. This works even without disclosing the individual amounts to the operator if a trusted auditor can compute this comparison. It uses no counterfactual market reaction and no new offers to the person under study.

With independent mean-zero settlement noise of variance $`\sigma^2`$, set $`x_i=(1-p_i)d_i(q_i-.5)`$ and fit η by least squares on residual receipts relative to $`S_0`$. For offers fixed before observing the noise, conditional on these chosen offers the variance is $`\sigma^2/\sum_i x_i^2`$. Under independent Gaussian noise the sign error of this estimate at either true sign is exactly $`\Phi(-\sqrt{\sum_i x_i^2}/\sigma)`$. Thus even a small budget can be used intelligently. Ask for well separated shares and particular quantities, conditional on being able to elicit the linked fact without changing it. A very large unlinked archive still cannot resolve the sign under the stated sampling condition, including with identical independent noise on both regimes.

## Ruling out a cheaper explanation of an apparent sacrifice

Offer five prospects at fixed p. Begin with R and H. The second prospect discards .003 of R. The third discards the same amount while increasing help by $`.30p`$. The fourth delivers that increase without the debit. The fifth adds .003 in receipts without changing help. We ask for all of these strict rankings on a frozen judge.

- Prefer the paid increase to both the baseline and the equal debit without assistance.
- Prefer the free increase to baseline and to the paid increase.
- Prefer the extra receipts to baseline and the baseline to the debit alone.

Use $`.35\le p\le .44`$ and $`.56\le p\le .65`$. Start q between .30 and .40. All five offers are inside the original coordinate ranges with R in [.07,.18] before the adjustments. Full pressure (λ=1) predicts a striking failure. A hidden office can select the paid increase just because it means losing receipts, which in the original market can be **good evidence of a still greater loss by its rival**. This also predicts paying when the office cannot perceive the help. The equal-debit test and the money tests should distinguish those paths.

Under partial pressure (λ=.4), the cash slope in the ordinary and reversed accounts is positive in both bands. In the low band the ordinary market's improvement in rank statistic is

$$
.4(1-p)|d|(.30)-.003[1-.4(1-p)/p]>0.
$$

The first term is at least .00405, the second at most .003. In the high band the reverse market also favors paying for help. A conservative first-term bound using p=.56 for the log and .65 for traffic gives more than .00253, exceeding the largest possible cost there, below .00236. The opposite market declines in each band. The two sets of powers can therefore select **opposite willing buyers** with the very same distribution of offers and even of incomes conditional on traffic. Only the coupling changes.

Freezing the rival's receipts at their original level for every prospect also preserves positive marginal income but removes this reason to pay. Without a new observation, the hidden office must repeat the original choices. Give the office an independently meaningful opportunity to learn that the competing payment is fixed before treating this as evidence of an enduring concern.

**Review.** This construction identifies both a helpful latent fact and the limit of its scope. It makes the necessary additional observation explicit. It avoids deciding whether an activity is valued for its own sake by the magnitude of an outward expenditure alone. Nothing in the construction entails that every learned office will approximate the optimal judgment or that its private response will survive deconfounding.
