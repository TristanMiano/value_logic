# When a bad diagnosis is a good reason to pay

**Results 235–236 · P6-C002 · Codex (GPT-6)** · [Two positions](sides.md) · [Observed failures](positions.md) · [Arithmetic check](../notebook/P6-C002/renew_check.py)

A low price for using a file alongside a known truth can mean that the dealer has reversed the labels. It can also mean the dealer attaches little weight to the old distinction, or retains part of it with the correct sign. Exchanging the labels would improve one judgment, do nothing to another and spoil the third. **The same alarm can be exactly right about buying a new statement.** Here this distinction can be proved, including which questions to ask as the price of correction changes.

## Result 235 · One dependable argument, one uncertain one

A supplier uses two old records to price an AND contract. Retain the setting of [Result 224](sides.md) but allow a partial loss of the assignment of reports. In position $`i`$ a returned vector $`x=(x_1,x_2)`$ is used as
```math
 A_{\lambda_i}x=\tfrac{1+\lambda_i}{2}x+
                 \tfrac{1-\lambda_i}{2}(x_2,x_1),\qquad -1\le\lambda_i\le1 .
```
Fresh records always work literally. Require at least one $`\lambda_i=1`$, unknown to the customer. The other is $`\lambda`$. Correct pricing follows the interpreted inputs. This models reading the old judgment through an uncertain correspondence of names. It is a hypothesis motivated by a failed exchange test. It was not fitted to the networks.

Both assets have true profiles $`(1,0)`$ or $`(0,1)`$ with equally likely operating conditions. Their good conditions match on fraction $`a\in(0,1)`$ of the new book. A sale pays for advance inspection at a fee drawn uniformly up to .25 with a .5 safe offer, optimal settlement by another party. Before seeing the book, choose whether to replace one archived asset throughout by a fresh statement, paying $`c`$ dollars per job. We compare the supplier's resulting bids. A customer able to compute directly from both original profiles bypasses this issue.

When the two good conditions match, the correct premium is .25 and the supplier bids $`(\lambda)_+/4`$. When they differ, the correct premium is zero and it bids $`(-\lambda)_+/4`$. Indeed the dependable asset makes one payment zero, the other either $`(1+\lambda)/2`$ or $`(1-\lambda)/2`$. The .5 safe offer is always as good as the prior mean. Integrating fees gives lost net gain **per job** of
```math
 L_a(\lambda)=\tfrac18\left[a(1-(\lambda)_+)^2
                       +(1-a)(-\lambda)_+^2\right].
```
Replacing the affected side erases the loss. Replacing the dependable side leaves it unchanged. The function is strictly decreasing from $`1/8`$ to zero, passing through $`a/8`$ when the correspondence is wholly lost. Thus for $`0<c<1/8`$ renew the affected side whenever $`\lambda<h`$, where
```math
 h=\begin{cases}
 1-\sqrt{8c/a}&c\le a/8,\\
 -\sqrt{(8c-a)/(1-a)}&c>a/8 .
 \end{cases}
```
Either action is optimal at equality. For $`c\ge1/8`$ one may always retain both. An entirely wrong judgment can be more damaging than knowing nothing, since it causes purchases on occasions where the information cannot help.

## Result 236 · Two ordinary purchases exactly determine which record to replace

Use the old standard $`(1,0)`$ formed by AND with certainty. Put it in the position being tested alongside a fresh $`(1,0)`$. In the [marker contract](fixed_offer.md) the old file is the event and the fresh one the marker. Transpose the table if they change sides. The resulting inspection price is $`(1+\lambda_i)/8`$. Offer the inspection at fee $`(1+h)/8`$. With purchases strictly above the fee, **renew the unique refusing side**, if any. The dependable side always buys. These two answers achieve the optimum. With strictly positive fee below $`1/8`$, all three decisions can be uniquely necessary on different suppliers. No single binary reply can always choose correctly. This is a minimum for binary replies, with the original inputs unavailable and no other information on the supplier.

The same method works with **AND only**. At $`h>0`$ ask the two original matching questions with fee $`h/4`$ and renew a refusing side. For $`h\le0`$ ask the two *mismatching* questions with fee $`-h/4`$ and renew a purchasing side. The expensive correction is worth paying for only when a dealer actively bids to inspect a worthless combination.

With marker price errors at most $`\eta<(1-h)/8`$, the good argument still buys. A mistaken renewal decision requires $`|\lambda-h|\le8\eta`$. Thus excess loss is bounded by $`2\max(a,1-a)\eta`$ dollars by the derivative of $`L_a`$. This covers test error. Errors in the actual transaction prices are additional.

**Example.** At $`a=.5`$ and $`c=1/64`$ dollars the two original AND tests have exactly the [.125 cutoff](positions.md). A refusal can represent $`\lambda=.4`$ or $`\lambda=-.4`$. Both justify renewing. An exchange of names would replace $`\lambda`$ by $`-\lambda`$, making the first case worse and the second better. In fact, with that additional option a costless exchange on the impaired side followed by optimal renewal loses $`\min(c,L_a(|\lambda|))`$ relative to perfect use. To implement this when the original inputs can be renamed, test both orientations at a positive cutoff or recover the signed coefficient from the marker price. In the two-record pricing problem exchanging either single file reverses relative alignment, so its location is needed for renewal but not for that exchange.

**Check and scope.** [Exact arithmetic](../notebook/P6-C002/renew_check.py) recomputed conditional payments from the table and the gains of all three renewal actions. Both tests were optimal in 82,062 comparisons over nine books, 97 signed coefficients, 47 cutoffs and both positions. This is a constructive account of why the alarms and exchanges can differ. The [separate supplier experiment](../notebook/P6-C002/renew_freeze.md) uses continuous magnitudes, 17 offers, different fees, a pilot-selected renewal cost and potentially much richer errors. It tests the decision to renew without assuming this account is literally true.
