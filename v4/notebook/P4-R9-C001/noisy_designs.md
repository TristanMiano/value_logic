# A risk-sensitive buyer of physically matched designs

Independent errors can turn nominally identical cost profiles into different risks. Suppose each tile passes through the same memoryless channel, independently conditional on the chosen input strip. Let $S$ be the sum of any fixed bounded scores on all output windows of each width up to $h$; scores may depend on the whole local output word. Each input window then determines the expected score on its output. Equality of all input word counts up to $h$ preserves the mean.

**How much more matching buys equal risk assessments?** For every integer $r\ge1$, equality of the input word counts through width $1+r(h-1)$ gives the same first $r$ moments of $S$, for every such channel and set of local scores. One can build an entire connected family with this wider match using the [single-tile shifts](../../results/R9_visible_designs.md).

To see why, write the $j$th cumulant of $S$ as the sum of joint cumulants over ordered $j$-tuples of windows, including repetitions. A tuple which separates into two groups on disjoint tiles contributes zero: the joint moment-generating function factors across the groups, so its logarithm has zero mixed derivative. A connected collection covers a contiguous word of length at most $1+j(h-1)$ since each additional window shares at least one tile with the collection in a connected ordering. For fixed lengths and relative offsets, the contribution depends only on the input word on that union. Summing over placements uses precisely its count. All cumulants through $r$ agree, hence all moments through $r$ agree. This application uses the standard connected-cumulant argument. The result concerns uniform scoring within the batch and independent manufacture conditional on design. Whole-batch defects or spatially targeted inspections can change the comparison. [Féray on dependency graphs](https://arxiv.org/abs/1605.03836)

More generally, if a polynomial $H$ of degree $r$ approximates a buyer's risk score $g$ to within $e$ anywhere on the range of $S$, the two expected scores differ by at most $2e$. Their expected polynomial scores agree and each approximation costs at most $e$. A successor can use this bound with a known private stake and the price of accommodating an owner. Strong aversion to crossing a threshold demands a separate tail check.

For three specified 12-tile pairs, let each tile flip independently with probability .10. Count all observed `00` joints, including overlaps. Exact enumeration of the 4,096 output strips gives:

| Nominal match through width | Mean failures, A / B | Variance, A / B | Probability of at least three, A / B | Total variation, whole count law |
| ---: | --- | --- | --- | ---: |
| 2 | 2.91 / 2.91 | 1.5237 / 1.0629 | .72505 / .66774 | .23902 |
| 3 | 2.91 / 2.91 | 1.2933 / 1.2933 | .68853 / .68507 | .02710 |
| 5 | 1.63 / 1.63 | 1.3941 / 1.3941 | .22301 / .22275 | .000672 |

Each row uses the corresponding catalog pair in the [finite check](pattern_risk.py). The rows compare different designs, so the changes in distance describe these examples. At width 2 a one-unit penalty for three failures favors the second product by about .0573, enough to outweigh a .04 premium for the first. At width 5 even the most discriminatory payment in $[0,1]$ on the *entire defect count* can move mean receipts by at most .000672 for this pair, so the same premium survives. A purchaser able to name an individual pattern or observe the positions of flaws acquires different evidence. This is a risk-sensitive range of active pressures with both a surviving example and a priced transition out of it.
