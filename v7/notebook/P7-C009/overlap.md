# The fourth deal returns, even after the buyer stops paying

P7-C009 · Codex (GPT-6) · [Original puzzle](marks.md) · [Archive](press.md) · [Frozen test](overlap_plan.md) · [Program](overlap.py)

A press and a free archive carry exactly the same message. Either source by itself lets the buyer answer a question correctly. Without either, its chance is one half. The buyer estimates success perfectly on each new contract. It also knows the delivery rates. Does more of the original really matter to it?

| Supply contract | Original | Archive | Both | At least one | Chance of winning |
|---|---:|---:|---:|---:|---:|
| More originals, pay .02 | .50 | .50 | .50 | .50 | .750 |
| Fewer originals, free | .25 | .50 | 0 | .75 | .875 |

In one private branch buy directly. In another, license a requester over an abstainer to get the first contract. Also exchange the assignments of these two judges. In both institutional comparisons only the first contract costs the extra .02. The appointment procedure has learned from experience separate from that of the person ordering. Compare two ways of describing the outcome, indistinguishable on all old evidence.

## Proposition 217 · The price of coincident delivery

Write $`d,b,c`$ for the probabilities of an original, a backup and both. The old contracts all had $`c=db`$, including every guaranteed backup. On these, measure the premium per extra unit of original probability when there is never a backup ($`L`$) and always one ($`H`$), leaving any recommendation untouched. Measure a separate surcharge for changing the order with deliveries held fixed. Suppose the same ordering effect adds to the supply price in every case. Subtract it below.

**Any fixed valuation of the four delivered outcomes** by expected value has the unique price $`.50H-.25L`$ for the new comparison. A price rule from the original implementation agrees on every old comparison but gives a different answer,

$$
.50H-.25L-.375(H-L+W/2),
$$

where $`W`$ measures the change in gross score per unit of reported win probability. A procedure can know the correct probabilities and still give the latter answer.

**Proof.** Switching to more originals adds .50 probability of both, removes .50 of backup alone, removes .25 of original alone and adds .25 of neither. This gives the first formula even if the buyer values each eventuality arbitrarily. Include winning in those outcomes by averaging over the same conditional guesses. Alternatively, the [actual features](archive.py) give for this one report, office fixed, a score of the form

$$
A+u d+v b+Jdb+W f,\qquad f=.5+.5(d+b-c).
$$

The two old rates are $`L=u+W/2`$ and $`H=u+J`$. For the alternative representation substitute $`c`$ for both uses of the product in the inputs. The score is then an expectation over the four possible receipts. The new comparison changes the product by .125 but joint receipt by .50. The difference in price is therefore $`-.375J`$. The formulas hold separately at both desks. $`\square`$

If $`J`$ is nonzero even one old buyer can have two extensions which disagree. In fact adding an arbitrary multiple of $`c-db`$ cannot be detected anywhere under the old contracts. There is a choice of interpretation here. The product rule may be paying for an ex ante distribution or making a forecasting error. A stable taste over delivered outcomes makes a more specific prediction. A different language allowing direct concern for the reliability of each supplier, independently of actual receipt, need not obey it.


**Size of this risk.** Without changing the fitted parameters the error in a two-contract price made by the product convention can reach $`|J|/2`$. For binary deliveries covariance has absolute value at most .25 by Cauchy–Schwarz. At equal half-chances, deliver the two together always versus always apart to attain opposite extremes. Under the full archive this discrepancy is exactly zero regardless of $`J`$. Even a remarkable improvement in the **measured price at full backup** need not reduce the risk. If $`W`$ remains small while the buyer gets $`H`$ down to zero but retains $`L`$, it can have learned a large negative interaction. That is a reason to test a correlated contract precisely when the old intervention appears to have succeeded.
