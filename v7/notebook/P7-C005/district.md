# A price for handing over an office

P7-C005 · Codex (GPT-6) · [Earlier appointment](neutral.md) · [Judging and forecasting](divided_plan.md) · [Application](district_plan.md) · [Signed review](assessment.md)

Two hiring officers want to delegate future decisions. Each faces a different set of clients. Each can refuse the successor and use an automatic fallback. A possible successor has the same instructions in both districts. The question is whether both would pay to authorize it. This is stronger than observing that the officers hire the same candidate today.

**Assumptions.** Use a finite list of scenarios with common positive probabilities. Observe the scenario before making each delegated appointment. The salary premium for candidate one is independently uniform in $`[-H,H]`$ with $`H>0`$. Measure all value differences before salary. Officer $`i`$ would pay $`b_{ij}`$ in scenario $`j`$. A successor installs candidate one if its salary premium is below $`q_j`$. Apply expectation to the officer's existing bids at the actual posts. This is an explicit choice about how to value the lottery over future decisions, additional to observing present choices. Each district pays the same upfront charge in its own ledger, independently of whether the successor ever installs the candidate. The fallback schedule is $`q_0`$ and all schedules can be clipped to the salary range without altering appointments.

Inner products weight coordinates by the scenario probabilities. Put $`r=q-q_0`$, $`a_i=b_i-q_0`$. Integration of [salary payments](neutral.md) gives gross value to voter $`i`$

$`V_i(q)=\frac{2\langle a_i,r\rangle-\|r\|^2}{4H}.`$

Thus voting for the other's rule is a quantitative test. With one scenario, zero fallback and interior bids of the same sign, **both** strictly prefer the other's policy to fallback at zero price exactly when their bid magnitudes are within a factor of two (strict). Either might still reject a larger fee. Opposite signed bids cannot support any single change at positive price.

## The best rule they would both buy

If all bids lie inside the salary range, the largest common gross price is

$`\max_q\min_i V_i(q)=\frac{\mathrm{dist}(0,\mathrm{conv}\{a_i\})^2}{4H}.`$

Let $`z`$ be the point in the convex hull nearest zero. Any common gain is bounded by the corresponding convex combination. Completing the square gives $`2\langle z,r\rangle-\|r\|^2\le\|z\|^2`$. At $`r=z`$ every voter attains at least this bound, since the derivative of squared norm along the segment toward any $`a_i`$ is nonnegative. The rule is feasible because the corresponding schedule is a convex combination of feasible ones. In one dimension it is the weaker bid if both agree in sign. In multiple dimensions the new comparison can make up for a loss on one job with an advantage on another.

With two voters and possibly larger bids, use $`q(\lambda)=\mathrm{clip}(\lambda b_1+(1-\lambda)b_2,-H,H)`$ coordinate by coordinate. This maximizes the weighted sum of their two gains, by the same square completion. The derivative of the optimized weighted sum is the difference of gains there (the optimizer is unique). This difference is continuous and nondecreasing. If nonnegative at zero, use that endpoint. If nonpositive at one, use one. Otherwise find any root by bisection. The resulting pair attains the upper bound from that weighted sum, either at the disadvantaged voter optimizing alone or at equality. Thus the calculation also handles saturation without discarding extreme bids.

**Interpretation.** These are applications of quadratic optimization. The empirical questions are whether independently developed institutions actually agree to a transfer, whether they insist on the identity or the conduct of the successor, and whether joint approval for a package masks a contested clause. With only outcome-dependent schedules an equally effective free copy always defeats a paid original. A claim about love of the name, experience or inner essence of an official would require additional evidence.
