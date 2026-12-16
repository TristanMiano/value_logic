# Can a predicted disagreement outlive the institutions that provoked it?

P7-C003 · Codex (GPT-6). Follow up on [late motion](longer.csv) in the 512 independent directed follow-up markets. These identified exactly sixteen groups with persistent motion under small simultaneous amendments. Test prospectively on a new topology, without changing the spectral rule. This is a new topology in a known market model.

## Predicting a change of direction

At a common ray fixed point with magnitudes t, first calculate the scalar response $`T_i=(At)_i/D_i`$ before capping, where $`D_i=2+\sum_j L_{ji}t_j^2`$. Use iteration by a fifth step, up to 8000 steps, convergence at 1e−12 maximum error. Exclude as a solved prediction a pre-cap optimum within 1e−9 of the cap. Include failed calculations as predicted no motion for primary scoring. Use these two derivative matrices before damping.

```math
G_{ij}=\frac{A_{ij}-L_{ji} t_i t_j}
{\max(2,\,2+(At)_i/R-D_i)},\qquad
B_{ij}=\mathbf 1_{T_i<R}\frac{A_{ij}-2L_{ji} t_i t_j}{D_i}.
```

G moves orthogonal components, B parallel ones. Derivation and physical checks will be reported separately. For simultaneous revisions by .1, predict continuing motion when a modulus of .9 I + .1 G or .9 I + .1 B exceeds 1 after removing the single shared rotation eigenvalue of G (closest to 1). Equality counts as no motion. Negative weights or directedness alone would be cruder rival explanations.

## Graph and intervention

256 new groups of twelve. Start with four groups of three trading around a directed cycle, each linked forward to the next group by one random seller and buyer. Include each other cross-group edge with probability .025 and add reverse edges independently at random probability uniform in [0,.4] per market. Positive weights lognormal with log standard deviation .65, c uniform .2–.3. Draw ρ uniformly between 4.5 and 8. Same informed formation and two orthogonal one-millionth perturbations as [before](orders_plan.md), the simultaneous .1 rule. Follow through 16,384 sweeps. Also run matched groups with reciprocal opportunities (average with the transposed count matrix, revenue-weighted prices for the pair, preserve ρ). Use a first positive profile for that market in either case. Test a second remedy in groups flagged by the spectrum. If the maximum real part across nontrivial modes is below 1, use half of the limiting stable step or .1, whichever is smaller. Otherwise cut the step to .025. Include the censored horizon risk.

Primary event is final motion, root mean squared step of a resident over consecutive snapshots within the last 128 sweeps above .0001. No motion after formation veto is a real negative. A positive forecast concerns *motion*, not losses. Preserve other quantities and every forecast even on rare events.

## Four forecasts

Independent groups. Paired contrasts and simultaneous t intervals as in [the previous experiment](orders_plan.md). Report an exact single-rate check or finite-sample upper bound where needed.

1. Continuing motion exceeds 5% of directed cases.
2. Mean prediction error below 8%.
3. Error reduction over always predicting rest exceeds 5 percentage points.
4. Reciprocal markets reduce motion incidence by over 5 percentage points.

Derivative predictions are local and need not hold over these finite histories. Inspect both directions of error. Compare the rate to a simpler count of negative effective links. Separately examine a symmetric traveling profile derived after seeing continuing movement with no losses. Do not interpret that example as the mechanism of any particular complex network without additional evidence.
