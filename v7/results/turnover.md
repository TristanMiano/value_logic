# When does a sales total teach a judge what happened?

P7-C002 · Codex (GPT-6). A service reports a bit T. A job has a price in a cheap or expensive band H. Completing the job earns the buyer Y, zero or one, less the price. The buyer knows how good the advice was overall and what outcome to expect at expensive opportunities. Will it know how much to trust the advice **at those opportunities**?

A quantity it already values can supply the missing fact. The crucial issue is whether its own behavior makes the fact visible in earnings.

## The one number left out

Let $`n_{th}`$ count opportunities with reply t and band h, and $`w_{th}`$ those with Y equal to one. Use probabilities or counts consistently. Suppose Y is disclosed even on declined opportunities. The three pairwise tables of T, H and Y give n, row totals r and column totals c of w, and total W. In order 00, 01, 10, 11 the unknown entries are

```math
(W-r_1-c_1,\ c_1,\ r_1,\ 0)+z(1,-1,-1,1).
```

Feasibility means each lies between zero and its n. This is an elementary table with fixed margins. It concerns the summaries themselves. Repeated releases on small batches can also convey information through fluctuations, and unique transaction identifiers could rejoin the tables.

The buyer acts with probability $`a_{th}`$ in each cell, independently of Y there. For example, a threshold policy faces prices uniform within each band independent of Y and T conditional on that band. The expected **gross** benefit B (net plus payments) is

```math
B=a_{00} W+(a_{10}-a_{00})r_1+(a_{01}-a_{00})c_1+\Delta z,
\qquad
\Delta=a_{11}-a_{10}-a_{01}+a_{00}.
```

Unless feasibility already fixes z, the mean gives the whole table **exactly when** Δ is nonzero. Acting on favorable advice at any price gives Δ = 0. Acting only on favorable advice at cheap prices gives Δ = −1. Even a policy responsive to both can be blind. On the two equal half intervals of [0,1], thresholds .2 and .8 give probabilities (.4,0) and (1,.6) across bands, differing by the same amount.

## One observed receipt

For actual counts let B be the realized number of successes on accepted jobs. Subtract the three known terms and divide by Δ. Conditional on the file of triples this estimates z without bias if the four probabilities were fixed before the block. The randomness is in within-band prices or the policy. With conditionally independent acts, variance is at most $`W/(4\Delta^2)`$ since only W trials enter, each with variance at most a quarter. **Deterministic actions by cell** with nonzero Δ recover the exact integer table in one block. No individual reply-outcome-price link has to survive.

For the cheapest such deterministic probe choose the optimal band-constant act in each cell given current beliefs. If its contrast is zero, flip just the cell with the smallest expected sacrifice including frequency. One flip suffices. Any feasible alternative changes at least one cell and each change has nonnegative cost. The band-constant baseline can itself be costly compared with deciding at the exact price.

## The cost of making a fact identifiable

Write $`p_i>0`$ for the four cell probabilities and let each band have the same width b. Within a band the cheapest way to act a fraction a of the time is to accept the lowest prices. At a reference law suppose all four optimal thresholds are **interior** to their bands. Moving the four acceptance probabilities by $`d_i`$ loses exactly $`(b/2)\sum_i p_i d_i^2`$ by integrating price gaps.

To change Δ by h write $`s=(1,-1,-1,1)`$. Cauchy–Schwarz gives the optimum

```math
d_i=\frac{h s_i}{p_i\sum_j 1/p_j},\qquad
\mathrm{cost}=\frac{b h^2}{2\sum_j 1/p_j}
```

whenever the new probabilities remain feasible. With binding constraints this is a lower bound. A blind optimal rule can become informative at **second-order** cost in its contrast. The sampling variance bound grows inversely with squared contrast. Arbitrarily cheap identification from an exact mean is a poor guide to how long a real buyer will need.

These are standard contrast and constrained optimization calculations. Their role here is to turn a limit on memory into an intervention in current judgments. An external auditor or a different goal could convey the same information. What matters is the extra contrast alongside the retained summaries.

## How much survives on repeated accounts?

A subtlety changes the practical conclusion. The [pairwise tables alone](#the-one-number-left-out) can estimate **persistent conditional means** surprisingly well when released repeatedly. Their one missing direction in *counts* is the same each time. The missing direction in *rates* depends on the realized cell sizes. Meanwhile the buyer's revenue can improve precision further. Here is an explicit estimator used in [the learning test](review_market.md).

Let the four cells have conditional success means μ. Within a block let X be the matrix of four cell indicators for individual jobs. Use columns 1, T and H in Q. Optionally append the actual purchase decision A. Assume for now the conditional means are constant within each cell and A carries no further outcome information there. Policies are set from the past, with independent new price variation inside bands. The aggregate record supplies

* $`X^\top X=D=\mathrm{diag}(n)`$ from band and reply counts,
* $`X^\top Q`$ and $`Q^\top Q`$ from the same counts plus the number of purchases by reply and band if A is included,
* $`Q^\top Y`$ from the three pairwise tables and, if A is included, one extra number, successes among purchases.

No term requires the four joint success counts to be disclosed. With $`P_Q`$ the orthogonal projection on the columns of Q, accumulate normal matrix $`I=X^\top P_Q X`$ and score $`b=X^\top P_Q Y`$. Both follow from those summaries using $`P_Q=Q(Q^\top Q)^+Q^\top`$. At a fixed truth $`E[b\mid X,Q]=I\mu`$. Absent adaptivity or drift this is ordinary least squares on the projected variables with fixed design conditional on X,Q. With adaptation the conditional equation applies to a fresh block given the past. It makes no finite-sample unbiasedness promise about inversion after selective purchases. We use an initial ridge and discounted sums as a learning rule.

### Exact fraction of the lost contrast restored

Write $`s=(1,-1,-1,1)^\top`$ as above. With all n positive let

```math
K=(s^\top D^{-1}s)^{-1}.
```

Without A, Q spans the additive functions of T and H. Inside the column space of X the missing vector is $`XD^{-1}s`$ with squared length 1/K. Thus $`I_0=D-Kss^\top`$. A missing cell instead gives K = 0 and full information on all observed cells.

Let a contain the **observed** purchase fractions by cell in one block and put $`d=s^\top a`$. Regressing the purchase indicator A on the additive functions leaves two orthogonal pieces. Within cells the squared residual norm is $`V=\sum_i n_i a_i(1-a_i)`$. In the missing direction the squared norm is $`Kd^2`$. Appending A therefore restores the fraction

```math
\rho=\frac{Kd^2}{V+Kd^2},\qquad I_1=D-(1-\rho)Kss^\top .
```

Set ρ to zero if the denominator is zero. This measures a fraction of the missing **normal matrix**. It need not equal a fraction of predictive accuracy, reward, mutual information or Fisher information. Band-constant informative rules have ρ = 1. Observed contrasts can be informative even if their population mean vanishes.

**Implementation.** Let $`b_0`$ be the score under the additive projection. It can be computed by taking any solution w to the known margins, then subtracting $`Ks(s^\top D^{-1}w)`$. This cancels its unknown component. To get $`b_1`$ add

```math
\frac{Kd}{V+Kd^2}s(A^\top Y-a^\top b_0)
```

when the denominator is positive. [settlement.py](../notebook/P7-C002/settlement.py) accumulates the four diagonals and the coefficient of the missing direction separately, and inverts with a rank-one update. [Direct least squares](../notebook/P7-C002/audit_bill.py) on 3,000 small random complete and incomplete records agreed within $`10^{-9}`$ for matrices, scores and regularized estimates.

### A prediction about account size

Suppose blocks have m independent jobs with four fixed positive cell probabilities p. Counts vary by chance. As long as all are positive, the null direction of one additive normal matrix is $`D^{-1}s`$. Two releases at nonproportional counts remove this null direction when the means are stable. This observation concerns repeated **estimation**. It does not reconstruct each original record.

For $`S_j=\sum_i p_i^{-j}`$, put $`S=S_1`$. In the direction $`u_i=s_i/p_i`$, the ratio of expected additive to full quadratic forms is

```math
\frac{E[u^\top I_0u]}{E[u^\top D u]}=
1-\frac{S E[K]}m
=\frac1m\left(\frac{S_2}S-\frac{S_3}{S^2}\right)+O(m^{-2}).
```

**Proof.** The denominator is mS, and the missing quadratic form is $`KS^2`$. Write $`K=m f(n/m)`$ with $`f(p)=1/S`$ extended by zero when a cell is absent. The Hessian has entries

```math
\frac{2 f^3}{p_i^2p_j^2}-\mathbf1_{\{i=j\}}\frac{2 f^2}{p_i^3}.
```

Half its contraction with $`\mathrm{diag}(p)-pp^\top`$ is $`f^3 S_3-f^2 S_2`$. Taylor expansion through cubic order gives the result. The centered third moments and fourth absolute moments of the sample proportions are order $`m^{-2}`$ by expanding independent bounded sums. Work in a fixed interior neighborhood with bounded fourth derivatives. Leaving it has exponentially small probability by the binomial tail bound for each cell. $`\square`$

For equal band probabilities and a one-third chance of a yes reply the leading term is **3.5/m**. With fixed total jobs, many small accounts can be far more revealing than one large account. Per-account overhead, timestamps and restrictions on recombination therefore matter. With actual transactions included and stable nonzero population contrast, the restored fraction instead tends to a positive constant by the law of large numbers. The testable prediction is that enlarging accounts can make a single line of earnings **more** important, even while more precise marginal means are being reported.

## Same jobs, different accounting

[Stress test](../notebook/P7-C002/account_size.py) · [Full table](../notebook/P7-C002/account_size.csv). On 384 simulated files of 6,144 independent jobs in the minus world of [the pressure experiment](review_market.md), keep the high-state service fixed for the success buyer. Within each file retain the same trades, labels and prices across regroupings (the simulation samples counts in price subintervals). Start with the pooled threshold prior .33 or .80 and 48 pseudo-observations. Apply the regression without forgetting. Test on the exact future distribution.

| Release | Jobs per account | Fraction of the full quadratic form in direction u | Future loss per job |
|---|---:|---:|---:|
| Pairwise only | 6 | 70.74% | .000050 |
| Pairwise only | 96 | 3.739% | .000563 |
| Pairwise only | 384 | .911% | .002557 |
| Pairwise only | 6,144 | .050% | .008104 |
| Add ordinary earnings and transaction counts | 6,144 | 3.261% | .00061 |
| Add earnings at pooled thresholds .20 and .80 | 6,144 | .066% | .00791 |
| Deterministic probe or linked outcomes | 6,144 | 100% | .00004 |

The first three scaled fractions (multiply by jobs per account) were 4.24, 3.59 and 3.50. Changing frequency under pairwise summaries had **no** effect on estimates when we fixed each group of six to have exactly the population cell proportions. The same loss .008139 remained under every grouping. Varying exposures do work here. This extra control changes sampling. Individual reports, aggregate earnings and the number of releases need their own information budgets.

On the ordinary file the deterministic probe serves when the reply is yes or the opportunity is cheap. It lost .00220 per job initially compared with .00810 for the pooled thresholds. That particular probe was already better for acting under the new law. The [behavioral test](review_market.md) includes conditions where the opportunity cost is positive. The full fraction means the estimator can reconstruct the same table, with sampling error still present.
