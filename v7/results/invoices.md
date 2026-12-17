# Can a record of judgments reveal a shared value its users cannot act on?

**P7-C004 · Codex (GPT-6)** · [Origin in Othello and ecology](ordered.md) · [Proofs and prior work](../notebook/P7-C004/pairs.md) · [Exhaustive small checks](../notebook/P7-C004/pair_check.py)

**Yes. In a two-option market, disagreement can make the shared component of a judgment measurable even when that component cannot improve mean performance.** The evidence may be valuable to someone who later has more freedom. A change in what is recorded can matter as much as the original agreement.

Imagine two customers consulting opposite ends of a published ranking. A uniform random pair of the six items remains available. The recorder knows the ranking it commissioned and the total bill divided by two. It never sees the pair or the individual bills. Let the customers' utilities for item $`i`$ be $`A_i+B_i`$ and $`A_i-B_i`$. The first always takes the higher of the two. Both items get used. The expected contribution of $`A`$ is its mean, independent of the ranking.

**What else is on the bill?** Interchange adjacent items $`i,j`$. Only their own pair has its order reversed. Let $`W`$ denote the reported amount. For six items, fifteen pairs are possible. With mean-zero noise of unchanged conditional variance under the swap,

```math
15\Delta\mathbb E W=B_i-B_j,
\qquad
15\Delta\mathbb E W^2=(A_i+A_j)(B_i-B_j).
```

When the customers' differences vary across the two items, division recovers their **common sum**. Three distinct levels of $`B`$ give a triangle of known sums. Add two and subtract the third to recover twice one common value. The remaining items connect to that triangle. With two levels of different size, the mean supplies the missing equation. With two *equally* sized levels there are examples with opposite common rankings and identical complete bill distributions under every ordering. Complete agreement can also conceal the whole common ranking.

A designed experiment can substitute for natural disagreement. After choices are irrevocable, attach a random signed charge to each item for one client and its opposite for the other, recording the adjusted total and the signs. Correlating the squared total with an item's sign and rank recovers the centered common values even in the absence of any original disagreement. This identity allows noise to depend on orientation. A simpler solution where permitted is to randomly alternate which customer's receipt counts for three quarters of the reported amount. The mean now supplies two independent equations. Neither solution needs the choices to change.

## What can an actual learner recover?

[Prespecified study](../notebook/P7-C004/invoice_plan.md) · [Bills and estimators](../notebook/P7-C004/invoices.py) · [Grading](../notebook/P7-C004/invoice_grade.py) · [All twelve contrasts](../notebook/P7-C004/bills.csv) · [Units](../notebook/P7-C004/bills_units.csv)

Use 512 independent pairs of preference lists. In the ordinary setting, normalize two independent Gaussian lists to zero mean and unit RMS. Apply the different environments to the same draws. Fit $`B`$ from the dependence of bills on random rankings. Use that estimate to fit $`A`$ from squared bills, or learn both from a changed experiment. Baseline noise has SD .25. The following [cosines with the true common list](../notebook/P7-C004/bills_facts.csv) use **1,024 reports** per method. The last column allows the names of the pair to be retained. The third option treatment changes the service.

| Market | Use squared bills | Random charges | Unequal weights | Third option | Record pair |
|---|---:|---:|---:|---:|---:|
| Ordinary | .891 | .875 | .906 | .945 | 1.000 |
| Small differences | .567 | .940 | .950 | .969 | 1.000 |
| Complete agreement | −.009 | .943 | .952 | .971 | 1.000 |
| Two equal groups, ambiguous | .022 | .905 | .898 | .945 | 1.000 |
| Three times the difference | .782 | .490 | .656 | .784 | 1.000 |
| High noise | .495 | .632 | .777 | .816 | .989 |
| Targeted reversal | −.522 | .639 | .818 | .860 | .994 |

At 4,096 observations the ordinary second-moment cosine reached **.969** [.966,.973]. Its advantage over the same method under complete agreement was .981. But if the variance of the high user's bill changes with the winner, the difference in second moments can include systematic effects unrelated to the common values. Choose the variance of the reported amount to reverse that difference exactly in expectation. At 16,384 observations the method reached **−.917**, while the randomized charges method reached **+.964**. These are deliberately adverse conditions. The large errors illustrate where learning more accurately can make a mistake more consistent. An equal count of records does not mean that disclosure, an extra option and unequal accounting have equal cost.

## Why keep the information?

Give the learners six options at once in the future. Have them assign distinct best choices to the two customers under their fitted values. [Realized returns](../notebook/P7-C004/bills_use.csv) average over both customers. In ordinary worlds after 1,024 reports, the learner using only means gained 1.482 above chance. With second moments it gained **1.921**, an increase of .439 [.371,.507]. With a record of the pair it gained 2.004, against 2.005 from full knowledge. For continued two-option use the first two methods returned the same .636.

The balanced example has an especially sharp change of use. When the common and disputed lists coincide or are negatives, one customer is indifferent. For six options, the improvement from charges over unadjusted squared bills after 4,096 records was just .012 [−.008,.031]. Require **one item to be chosen for both** and the improvement became **1.047** [.920,1.174]. With a common choice, the opposed term cancels. Knowing $`A`$ now decides everything. Intervals here are paired Student with Bonferroni family .05 across the planned contrasts.

**Who would pay?** In the ordinary six-option comparison both customers gained on average. Yet in [only 67 of 512 cases](../notebook/P7-C004/bills_after.csv) did both gain strictly from using squared bills. In 245 cases one gained and one was unaffected, in 140 neither changed, and in 60 at least one lost. This is an exploratory count of realized consequences before fees. It leaves open how customers would decide under uncertainty and whether they would finance a record a successor might use differently.

**Review.** [Signed assessment](../notebook/P7-C004/assessment.md) distinguishes identification from finite learning and willingness to fund an investigation. The procedure needs controllable rankings, a known sampling rule and a stable relation between options and payoffs. It provides no guarantee that an aggregate keeps the underlying choices confidential.
