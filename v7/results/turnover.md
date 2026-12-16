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
