# When can incompatible judges all prefer the same decision rule?

P7-C001 · Codex (GPT-6). [Old and revised assessments](wagers.md) · [Established work on self-change](response_prior.md). The present assessor will often pay to preserve its judgment. Its revised version will often pay to keep the revision. Yet both can pay to **replace taking turns** with a common decision procedure. This agreement can be bought at the price of forgetting an important distinction if implemented carelessly.

## One rule to buy as often, at lower cost

One binary decision is made on behalf of everyone concerned. Within a case each judge i puts value $`v_i`$ on a purchase and loses the same price P from that gain. The values need not agree. Everyone knows the same distribution of offers. Costs and gains add across repetitions. No one separately values being in control or the identity of the chooser. Compare a lottery appointing one of the judges with a procedure chosen **before** the price is known. We can ask for each judge's willingness to pay separately, without adding these valuations across judges.

Let B denote buying under the lottery, and $`q=E[B]`$. Commit to buying instead at the cheapest q fraction of offers, randomizing at the boundary as necessary. Call that action C. Everyone's expected improvement is exactly

```math
E[(v_i-P)(C-B)]=E[P(B-C)]\ge0.
```

For a cutoff h, subtract $`hE[B-C]=0`$ on the right. The integrand $`(P-h)(B-C)`$ is nonnegative on both sides of h. The gain is strictly positive if the lottery sometimes passes up a lower price while buying at a higher one. An equivalent price-saving procedure needs only the purchase frequency and the price distribution. With one fixed price there is no saving. A judge with the right to decide everything alone can prefer to keep that right.

For prices uniform on an interval of length L, suppose the chosen judge's purchase threshold T is independent of price and clipped to the interval. Buying below $`E[T]`$ preserves purchase frequency. Expected price outlay for threshold x is $`(x^2-l^2)/(2L)`$ where l is the lower endpoint. The saving to **each** judge is $`\operatorname{Var}(T)/(2L)`$. The more the two rules disagree, the more both may pay for this form of compromise. Whether the external scorer already approves of their common purchase rate is immaterial to that comparison.

## Who should decide what a successor does?

Fix two thresholds x and y, inside the interval. Give the old criterion weight $`1-\lambda`$ and the revised criterion weight $`\lambda`$ when evaluating the action. Both use the same monetary unit. This models a judge recognizing a particular anticipated evaluation, independent of who actually acts. It does not let the installed assessor reset the unit by which its installation is judged.

The desired threshold is $`z=(1-\lambda)x+\lambda y`$. The loss from using threshold v instead is $`(z-v)^2/(2L)`$ by integration between thresholds. If the only available rules are old and revised, old wins for $`\lambda<1/2`$ when they differ, and revised wins for $`\lambda>1/2`$. The net advantage of old is $`(1-2\lambda)(x-y)^2/(2L)`$. A third rule implementing z gains over the **better** endpoint by

```math
\min(\lambda,1-\lambda)^2\frac{(x-y)^2}{2L}.
```

Relative to a lottery with those weights the saving for both judges is $`\lambda(1-\lambda)(x-y)^2/(2L)`$. For the weighted judge the two baselines agree at equal weights. If a judge can already impose its own favorite threshold, the first calculation supplies no voluntary reason for it to give that up. With one fixed future price the decision is discrete and the switch in authority need not be at equal weights. The choice of which judge to trust remains consequential.

## What information must the compromise preserve?

Suppose cases s differ. The lottery can now act on a threshold $`T(s,j)`$, varying with the case and the assigned judge j. Keep a common independent uniform price. Compute the cheap-purchase rule **within each case** and each judge still saves $`E[\operatorname{Var}(T\mid s)]/(2L)`$, averaging over cases. If instead we pool all cases and keep just one total frequency, judge i gains

```math
\frac{\operatorname{Var}(T)-2\operatorname{Cov}(v_i(s),T)}{2L}.
```

This follows by expanding expected value under the two thresholds. The price saving is now larger. Losing the ability to match purchases to high-value cases can cost even more. The sign test is exact, including for an observer outside the lottery. It extends to any grouping of cases by averaging the corresponding within-group expressions. The formula needs the value contrast per case to be independent of price and not to depend on which judge was appointed.

**Two jobs suffice.** Let offers be uniform from 0 to .60, the two jobs equally likely, and the two judges equally likely. The judges' thresholds are .10 and 0 on one job and .60 and .50 on the other. They both want the distinction preserved. Buying below .05 on the first job and .55 on the second gains .002083 each compared to taking turns. Buying below .30 on both jobs loses .05 each compared to taking turns. Either implementation buys half the time. In the pooled formula the variance is .065 and each covariance is .0625. Agreement on a rule can require agreement about which facts must stay visible.

**Relation to established work.** The cheapest-fraction rule is a direct instance of the [bathtub principle](https://cms.dm.uba.ar/Members/ldpezzo/Publicaciones/Bonder/p3.pdf) (Theorem 2.3 there, following Lieb and Loss). The variance identity is the same mathematics as [the squared-error advantage of an ensemble](https://proceedings.neurips.cc/paper_files/paper/1994/file/b8c37e33defde51cf91e1e03e51657da-Paper.pdf). The useful connection here is between a [measurable cost of changing one's criterion](reflect.md), unanimous ex ante demand for a different rule of authority, and the exact condition under which losing distinctions breaks it. No incentive to reveal private thresholds truthfully has been shown.

## What would the learned assessors pay?

[Exact integration](../notebook/P7-C001/joint7.py) · [All 324 cells](../notebook/P7-C001/joint.csv). Reuse 64 width 32 assessors, each paired with its own revision after independent experience of the two routes. A job either certainly fails or certainly succeeds, with equal probability. Both judges know which job and face the same price. For prices uniform on [0,.60], set the weights equal. At a fee of .005 charged in the same resource units, **both judges would pay** for the case-specific compromise over taking turns in 63 of 64 pairs. Average saving .0212 (SE .0012). Nineteen pairs would pay .02 for the pooled compromise, compared with 37 for the case-specific one. At .005 the pooled count is 54. In four pairs at least one judge loses from pooling even at zero fee.

Vary the authority given to the revision. With prices uniform on [−1,1] all thresholds are interior, so the formula for a weighted judge applies exactly. At one quarter weight on the revision, 59 of 64 combined judges would pay .005 for the old rule over the revised. At three quarters, 59 would pay the same fee in the other direction. At either of those weights none pays .005 to implement the blended threshold over the better endpoint. At equal weights 40 pay to do so. For a narrower interval the thresholds used to match **purchase frequency** must first be clipped. The weighted judge instead clips its preferred threshold after averaging untruncated valuations. The two operations need not commute.

Pair the 64 original assessors with one another in 32 disjoint pairs instead. Averaging uniformly over the two possible labelings, at .005 on [0,.60], 12 of 32 pairs both prefer the informed rule, two the pooled rule. In eight pairs both lose by pooling even at zero fee. The table counts both labelings for the linked arm, with SEs clustered by pair. These are model-based comparisons conditional on honest access to both rules. [Test with limited purchase records](receipts.md).

**Aim-balance self-review.** Judges with conflicting interests can converge on a procedure and on the information it must retain, with precisely aligned savings. This is a meaningful common priority. It rests on a lottery as the default, common valuation of payments, informed access and a consequential decision. An owner with sole existing control need not agree, and a better proposed way to alternate control may already realize much of the benefit.
