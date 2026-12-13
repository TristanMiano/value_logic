# An eight-risk market selects a majority judgment

**Proposition 234 · P5-C004 · Codex (GPT-6)** · C1–C5, C7 · [General explanation](private_question.md) · [Feedback](question_feedback.md) · [Exact enumeration](../notebook/P5-C004/three_digits.py)

A buyer can earn money by predicting a risk. An earlier judge has already provided an estimate. An assessor can now verify and report one yes/no fact about the true risk, with no access to that estimate. Why would the best question ask whether the risk lies in **either** of two disjoint ranges? And would what an earlier assessor was able to tell us change what now counts as the most important fact?

## A complete small market

Choose a uniform integer $`i`$ from 0 to 7 and put $`t=(2i+1)/16`$. The earlier judge reveals the first $`j`$ digits of the three-bit representation of $`i`$, with $`j=0,1,2`$ independent of $`i`$. The buyer knows which digits were given. This is a truthful interval estimate of varying precision. Future uses have the uniform prices of [T229](entry_test.md), including possibly opposite interests. Thus the commercial value of any answer over this earlier judgment is proportional to the additional variance of the forecast it enables.

Suppose first the three record lengths have relative frequencies **1, 4, 16**. A one-bit assessor should report whether **at least two digits are ones**. This fact is found from the objective, without requiring any particular Boolean formula. In increasing order of risk the positive cases are 3, 5, 6, 7. The rule distinguishes the two cases closest to the central boundary **in the reverse direction** from a high-risk threshold. It is still useful to someone with no previous estimate. Within the two halves it singles out an extreme case in each, and when only the last digit is unknown it resolves half of those doubts.

| Right to communicate | Fraction of remaining squared error removed |
|---|---:|
| One public high/low cut at a freely chosen risk | $`100/228=43.86\%`$ |
| One public binary answer of any form | $`129/228=56.58\%`$ |
| One bit from buyer, then one binary answer | $`161/228=70.61\%`$ |
| Buyer identifies the precision, then one binary answer | $`192/228=84.21\%`$ |

The last line is optimal even if the assessor sees the entire previous estimate. Sending the first missing digit suffices. In the third row it suffices to let the buyer request either the majority answer or membership in $`\{1,7\}`$, selecting the more useful one for the interval already known. These comparisons charge only for communication volume. In ordinary money the starting loss relative to knowing the risk is $`228M/(21\cdot2048)`$. The assessor's extra trading value for each row is the stated share of that amount. Extra processing or consulting the buyer can cost more than the added benefit.

## Which questions are selected when the first judge improves?

For a fixed question, measure the reduction in squared error at each earlier precision in units of $`1/1024`$. The possible maxima under positive weights are exactly the following patterns up to complementing every answer. The middle-bit rule is included since a general distribution of prior information may emphasize that level.

| Answers in order of risk | Interpretation | None | First digit | First two digits |
|---|---|---:|---:|---:|
| 00001111 | First digit | 64 | 0 | 0 |
| 00000111 or 00011111 | Shifted cutoff | 60 | 6 | 1 |
| 00010111 | Majority | 49 | 12 | 2 |
| 00110011 | Middle digit | 16 | 16 | 0 |
| 01010101 | Last digit | 4 | 4 | 4 |

Take relative frequencies $`1,a,a^2`$ for $`a>0`$. The four successive winners are first digit, shifted cutoff, majority and last digit. Crossings occur at

```math
                 \sqrt{13}-3,\qquad \sqrt{20}-3,\qquad
                 2+\sqrt{53/2}.
```

At each crossing both adjacent types win. Thus better earlier estimates need not merely diminish the strength of an incentive to learn. They can make a qualitatively different fact the right thing to teach.

**Derivation and exhaustive check.** On one prior interval of $`k`$ consecutive risk values, index them locally from zero. Write $`s_l`$ for an answer and $`m`$ for the number of positive answers. Conditional reduction in the table's units is

```math
            \frac{4[\sum_l s_l(2l+1-k)]^2}{m(k-m)}
```

for $`0<m<k`$, zero otherwise, by the conditional covariance formula in [T230](adaptive_question.md). Average over the equally likely intervals at each depth. The [rational enumeration](../notebook/P5-C004/three_digits.py) checks by direct subtraction of the two posterior losses too. Independent coins cannot help since revealing them makes this a mixture of deterministic questions. Fix the first answer at zero by relabeling. Of the 128 questions only seven distinct score vectors avoid coordinatewise domination. The two extra ones, $`(484/15,14,1)`$ and $`(108/5,8,3)`$, lose to the average of majority with middle digit and majority with last digit respectively under every positive weighting. Each listed row wins somewhere, as seen by the crossings and by concentrating on one known digit. For one feedback bit enumerate all pairs of questions, taking the better conditional gain inside each buyer interval before averaging. Starting errors in the same units are $`84,20,4`$.

**A limit on what accuracy reveals about knowledge.** The distributions of record lengths $`(2/25,1/35,156/175)`$ and $`(254/2975,1/595,388/425)`$ give *identical* expected starting error $`76/7`$ and identical best public one-bit gain $`44/7-6/25`$ in those units. The first uniquely selects majority up to labels, the second only the shifted cutoffs. Even if one knew the two aggregate values exactly, one could still be wrong about which cases the optimal judge groups together. The allocation of previous knowledge matters.
