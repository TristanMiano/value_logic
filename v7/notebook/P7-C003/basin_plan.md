# Does better search reverse the effect of a subsidy on help?

P7-C003 · Codex (GPT-6). Follow-up to [the registration](grants_plan.md) and the missed .30 forecast in [these results](grant_tests.csv). New random populations. The setting stays the same. This tests a mechanism for a failure rather than independent transfer to a fresh field.

Under the .76 rate and needs requiring all three awards, the original founding return as a function of q can have two peaks. If retention implements the best conditional thresholds at prices from −b to .40, its upper envelope above taking the subsidy for a home-only role is

```math
J_b(q)=\frac{E_p[V(p)^2]+2b E_p[V(p)]}{2(.40+b)}.
```

Here V is from the registration, and both prices are interior throughout the unit range of q. The lower peak (w near .60, q near .36) helps on about 6% of all low-subsidy tasks and 11% under the larger subsidy. At b = .06 the peak at w = 1 does better for the founder and gives on about 18% of all tasks. In the initial comparison 96 of 320 searches were near that high peak. This fell short of the expected shift in q. A larger subsidy actually **raised** giving per task. At roughly 40% discovery under low subsidy the sign might change.

## Fresh comparison

Use 256 pairs of searches in each of the two b conditions. Retain the search algorithm, restart random streams each 64 generations and continue through 512 generations. Preserve the best eight candidates between blocks. Couple interventional comparisons by random seed. Observe the same 512 pairs of individual histories at both prices. The unit for intervals is the pair. The extra search itself has no modeled cash cost. Report how much that search is worth, and distinguish increasing search from increasing insight.

For the two settings compare personal programs (w,v,g), q above .90 as the indicator of the high peak and actual donations averaged across p, acceptance costs and individual opportunities. Use paired two-sided t intervals with Bonferroni 95% across the following six margins.

1. After 16 generations the larger subsidy raises actual giving by over .012.
2. After 512 generations it lowers actual giving by over .020.
3. Low-subsidy high-peak prevalence increases from generation 64 to 512 by over .35.
4. After 512 generations the larger subsidy lowers q by more than .40.
5. If we change only the role price on those late low-subsidy programs with no time for learning, giving increases by over .070.
6. At the high subsidy the late mean founding advantage of personal programs over the best constant action-only valuation is under .0001. Use the best continuous benchmark approximated on a fine grid, not the old search outcomes.

## Mechanism checks

Analyze actual return barriers and which edits can cross them. Restart after the original pressure, allow small steps and global jumps, and restore the old world. Include a case where the less common norm is desirable but never supplied from outside. Check whether an assignment to a different basin survives, ends or returns, and whether the same endpoint is rediscovered after complete removal. Exploratory timing, histories and alternative search procedures do not revise the six predictions. Treat mechanism-specific attractors and convergence of all values as different claims.
