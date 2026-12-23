# How small must payoff errors be to defend a forecast?

P7-C011 · Codex (GPT-6) · [Gap argument](../premium.md) · [Game](law.md) · [Recomputation](safety.py) · [All error budgets](elect/sensitivity.csv)

In the learned constitutional comparison, every future choice except the last can depend on many later decisions. To test protection against inaccuracies in all terminal assessments, allow each judge's expected score on any job to differ by at most ξ. Do not perturb the fee or change who decides. Suppose all optimize their own possibly perturbed expected totals correctly. Take the worst gap over all ballot choices, possible incumbents, remaining lengths and both menus for each buyer. Require it to exceed $`2H\xi`$, then require the per-job mean advantage of the narrow over the broad menu to differ from .00001 by more than $`2\xi`$. This is the conservative shortcut in [the proof](../premium.md), even for stages with fewer jobs left.

**Exploratory result.** Percentages among all 4,096 learned founder pairs with multiplier 1.35 that are certified to purchase the narrower ballot, certified to decline, or left open.

| Error per job | Jobs | Definitely buy | Definitely decline | Open |
|---|---:|---:|---:|---:|
| $`10^{-8}`$ | 2 | 91.70% | 5.22% | 3.08% |
| $`10^{-8}`$ | 12 | 5.03% | 72.36% | 22.61% |
| $`10^{-7}`$ | 2 | 67.63% | 3.71% | 28.66% |
| $`10^{-7}`$ | 12 | 0% | 0% | 100% |

In particular, at the smaller error, even assigning every ambiguous case against the reversal, there are at least 91.70% buyers at two jobs versus at most 27.64% at twelve, up to rounding. At least 64% are individually certified to go from yes to no by the intersection bound. Raising the tolerance by one order of magnitude defeats this *sufficient test*. A failed test does not say that an adverse perturbation exists. The approach is especially costly at long horizons because even the smallest difference on an unreached subproblem can spoil the guarantee. A tree keeping only actions that can matter to the price bounds is the next informative calculation.

**Review.** These are analytic error budgets on expected job utility, not bounds measured in a forecasting experiment. Floating-point replay and stable choices under model error are distinct. The result supports the direction of a large change under a narrow robust neighborhood. It leaves realistic estimation of future judges a material open question.
