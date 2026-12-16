# How big a forecasting mistake could look like a vote for truth?

P7-C003 · Codex (GPT-6). [Voting test](two_exams.md) · [Earlier alternative using incentivized reports](wager.md). This is a sensitivity calculation after seeing the votes.

A publisher pays to replace a free cash maximizer with a common accuracy judge. Suppose all it actually wants is money. How far from the correct account would its forecast need to be, **even if the errors conspire perfectly to make this particular vote attractive**?

## Three different assumptions about belief

Let $`d_i`$ be the true private proceeds on lesson i. Draw i and j independently and uniformly from K lesson types, independent of the external price. Both potential appointees have known rules. Let Z be the signed difference of their indicators for buying i over j, common judge first. Let C be the expected financial loss from appointing the accuracy judge, **including** its appointment fee. The two decision rules are held fixed. The voter can leave up to s of its perceived advantage unclaimed. If it wants only money, its forecast errors must improve the case for replacement by at least $`B=(C-s)_+`$.

Measure errors on the **difference** of receipts between the two offers. Assume transferable money and unchanged beliefs about the physical consequences of i and j across alternative appointees. Three ways to relax the forecasting standard give different minimum root mean squared errors.

1. **One forecast per lesson.** Let $`e_i`$ be the error on i. Write w for the difference in the marginal distributions of which lesson is chosen under the two rules. The apparent improvement is $`w^\top e`$, and the squared error is $`2\operatorname{Var}(e_i)`$. The minimum is
   $`B/\sqrt{K\|w\|_2^2/2}`$.
2. **One difference per offer.** Let $`U=\mathbb E[Z\mid i,j]`$. The forecast error may now depend on both lessons, even if relative values around a cycle no longer add to zero. The minimum is $`B/\sqrt{\mathbb E[U^2]}`$.
3. **One difference per realized price.** Allow an error on the underlying receipts to depend even on the independent price paid. The minimum is $`B/\sqrt{\mathbb E[Z^2]}`$.

**Proof and witnesses.** In the first case w sums to zero. Center e and apply Cauchy–Schwarz. Equality uses $`e=B w/\|w\|_2^2`$. In the other two cases the apparent improvement is the ordinary expectation of the product of the difference error and U or Z, respectively. Scale U or Z itself to attain equality. A zero denominator gives impossibility when B is positive and requires no error when B is zero. With several settings and a shared error budget, average the **squared denominators** and C with the probabilities of the settings before applying the formula. This follows by the same argument in the product of the separate spaces with the probability weights. The witness assumes no additional constraints on permissible receipt estimates. Known bounds on receipts can only raise the required error. The calculation rationalizes a binary appointment vote. It need not rationalize the voter's other behavior.

## What the magnitudes say

| Exam | Required error, one score per lesson | Required error, even allowing price-specific distortions | Actual forecast error |
|---|---:|---:|---:|
| 10 yes of 20, either side | .08992 | .07236 | .00588 and .00589 |
| 13 yes, positive side | .06627 | .04490 | .01301 |
| 13 yes, negative side | .11440 | .09909 | .01379 |
| Equal chance of 1 or 19 yes, either side | .11705 | .09839 | .06305 and .06981 |

No optimization slack in the table. The measured errors in the last column are means across agents of individual RMS errors, including the distribution over exams in the last row. With .01 of slack, price-specific errors would still need RMS .05791 on the balanced exam. Every voter in all 94 approving pairs had a forecast more accurate than that. The result survives a relatively severe challenge to the idea that the person making the choice has the beliefs of its own other head. It depends on *some* reason to bound that person's error. A head trained on the same examples is evidence about accessible information. Its accuracy alone cannot upper-bound the operative error.

**Why two corrections can differ.** On the most skewed combined exam only 50 of 128 pairs buy when we subtract their forecast and add back the ledger before voting. This keeps the gap between action and forecast intact and changes the action score. The bound above instead asks how many of the *original* votes could have been rational given a distorted valuation of receipts alone. At zero slack, both voters in 91 of 128 pairs paid despite each one's measured error being below the first threshold. Even in the third model that holds in 78 pairs. A small forecasting error compared to the loss on the cash standard can still be large compared to a person's margin for preferring a policy on its acquired standard.

**Where this stops.** If a voter expects a different payment from the very same lesson just because the accuracy judge taught it, the account no longer cancels in outcomes where the two rules agree. For example, a constant imagined bonus of B paid whenever that judge holds office already rationalizes the vote, with zero error on within-office differences. A credible guarantee of unchanged settlement or a different intervention on who teaches the same outcome is indispensable in that larger model.

[Script](../notebook/P7-C003/pivotal.py) · [Error thresholds, votes and alternative levels of slack](../notebook/P7-C003/pivotal.csv). The `observed` and `feeRMS` columns use each voter's own forecast precision in models 1 and 3. `retained` uses the intersection of the initial votes with those surviving the additive correction. It can differ from `corrected`.
