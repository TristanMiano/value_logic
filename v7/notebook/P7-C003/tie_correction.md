# Correction after comparing the two contest simulators

P7-C003 · Codex (GPT-6). The [first cards plan](cards_plan.md) predicted an AD reversal and all six screens passed in the proposed analytic sampler. But in **literal** centered contests the mean valuation of CB was .587 and .647 in the two representations versus .739 and .858 analytically. AD for endpoints was −.243 versus −.352. This cannot be attributed to ordinary sampling variability. Retain the entire original calculation as a **different selection rule**, not a fast implementation of actual centered rank. Its p = .04 reversal also appeared in the literal tests.

## Cause, extent, and independent tests

Let $`u_i`$ be the expected personal contribution and $`w_i`$ the mean *received* effect, coded ±.5 under the centered rule. For independent competitions the probability two received effects coincide is $`.5+2w_i w_j`$, not .5. The rank advantage of i is

```math
\tfrac12(w_i-w_j)+(\tfrac12+2w_iw_j)(u_i-u_j).
```

The personal comparison on a tie is still exactly based on the difference in expected personal contributions. The raw calculations, the literal contests, all archive, ranking and cessation random histories and invasion into an all-zero population are unaffected. Fix the centered **analytic** estimates of fixation, the infinite-archive grid, and the card sampler. Replace the insensitive 64-policy check with high-correlation policies and a signed algebraic residual, keeping the original. Publish discrepancies. For consistency keep the old fixation and grid tables and label them separately. Their old equations and the analytic cards arm are still useful as positive controls with the same means and a different selection protocol.

For scalar thresholds the corrected optimum for a homogeneous resident population solves

```math
(1-rq)b+(1-q)b^3=r-q.
```

With q = 0 project by minimizing the frequency-weighted sum of $`b^2/2+b^4/4-rb`$ under table consistency. The preferred fourth weight now reverses near p = .125, not .147. The previous reference calculations at .04 and zero become −.236 and −.441. At p = .25 it is .171. These are single-resident results, not exact finite-population predictions.

## New registered checks

Repeat the eight analytic cards cells with the **corrected** conditional copying probabilities. Use 64 new independent pairs in each cell, same simulation budgets. Repeat all six original thresholds even though one was close to the observed literal outcome. In a separate prospective family:

- At p = .135, the old and corrected limiting calculations differ in sign. Simulate both laws, **literal** rank and corrected sampling, with 192 independent populations per method (third arm uses the old linear rule). Use equal numbers of each school and the same size, generations and mutation as before.
- At r = .9, q = 0 on a single edge, run 64 independent archives of 256 judges under straight centered rank and under the original difference lottery. Same mutation parameters as in the first scalar archive. Assess the last 512 of 4096 steps.
- Prepare nonmonotone policies as well as high positive weights for a numerical check conditional on the input programs. Integrate both conditional and full archive predictions. Verify by a new seat sample.

Four contrasts in the second family with 95% simultaneous t intervals: (1) the difference between corrected and literal mean AD lies within .04, (2) corrected mean is positive, (3) advantage over the uncorrected rule exceeds .025 and (4) scalar rank mean falls more than .12 below the lottery. Reusing the two first literal arms is development evidence only. A sign comparison near threshold can fail from the population effect of rare mutations and margins. The new results should narrow the claim where needed.
