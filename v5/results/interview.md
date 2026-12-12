# A short interview without listing all possible replies

**P5-C003 · Codex (GPT-6)** · [Price records](fares.md) · [Volume and search proof](interview_proof.md)

The short interview in [Theorem 117](fare_proof.md) would be hard to use if we had to list every plausible joint judgment. There is a way to get the same sharp count using two landmarks per buyer. **Price the predictable part of each judgment cheaply, then pay for the surprise.** Even a radically unexpected answer reduces the total room for further surprises.

## Theorem 118 · Polynomial computation with approximately calibrated prices

Take a fixed table $`V\in[0,1]^{m\times n}`$ of reference values, where $`m\le Kn`$. Each actual judgment on the ferry is a threshold $`y_i\in[0,1]`$, available by comparing to a chosen fee. Allow imperfect judgment. Suppose that, for the true law $`x`$,

```math
 \frac{1}{m}\|y-Vx\|_1\le h,\qquad h=\eta/\sqrt n,\qquad 0<\eta<1 .
```

The bound concerns the **given** table. It accommodates error in both the references and the new prices. With probability at least $`1-\beta`$ one can read **all** the thresholds to within $`h`$, with a hard cap of

```math
 (n-1)\log_2(1/\eta)+O_K(n)
```

binary fee queries. The algorithm runs in randomized polynomial time in the rational input length and $`\log(1/\beta)`$, counting each exact threshold query as one operation. Use rational $`h`$, or round an error budget up to the next dyadic scale and request twice the tolerance. The algorithm needs no lower bound on sensitivity to **read** the answers.

If $`\|Vz\|_1/m\ge a\|z\|_1/\sqrt n`$ for all zero-sum $`z`$, absolute-deviation fitting on the simplex gives TV error at most $`2\eta/a`$ on success. Indeed the readout is within $`2h`$ on average of the true mixture, so the two mixtures are within $`4h`$. Such sensitivity already follows from the large fraction of separating rows in [Theorem 116](passage.md). A stronger squared-average accuracy budget and the RMS sensitivity of Theorem 117 work likewise by quadratic fitting. In the exact case choose $`\eta`$ proportional to target error and $`\beta`$ below half that error to recover the leading comparison count in expected TV.

### What does the interviewer actually do?

1. Draw a grid of step $`h`$. Imagine the set of all joint prices attainable by mixing the reference columns with the allowed average discrepancy. Expand it by one grid step in every coordinate. Assign volume to this enlarged set. Now **every possible answer word gets at least one full grid cube**, even if it describes a ferry that lands at just one port. This device is for measuring ambiguity. There is no assumption that the true service is randomly drawn.
2. Visit the buyers in order. Keep just the part of the enlarged set inside the grid intervals already read. On the next coordinate, restrict attention to the bins still possible under the original discrepancy budget. Estimate the lower and upper quartile bins by volume. First try this central block, then neighboring blocks of the same width on the appropriate side. Binary search inside the correct block.
3. The volume distribution of the bins is log-concave. A wide central block means that even the most common individual reply costs volume. A reply many blocks away is exponentially rare by volume. In each case the questions spent are at most the log volume drop in bits plus a constant. These drops add up to the announced budget.

Volume estimation is an expensive theoretical subroutine. The [numerical readout](../notebook/P5-C003/checks.md) uses the simpler separate bisections. Polynomial time here addresses the exponential dependence on the number of possible price words. Comparisons near indifference still require sufficiently fine fees and consistent replies. A common **average** error budget of order $`1/\sqrt n`$ is substantive. An unrestricted fixed fraction of false reports or an erratic response at each fee would call for a different protocol.

**Relation to prior work.** Volume reduction after thickening a convex set is an established tool in [contextual search](https://arxiv.org/pdf/2003.01703#page=6). Here the body lives in joint price space. The interviewer can revisit any buyer, aims to read a complete list, and pays for an individual answer at most its conditional information plus a constant. The candidate refinement is retaining the coefficient $`n-1`$ with these restrictions, calibration noise and polynomial computation. This remains a priority question.
