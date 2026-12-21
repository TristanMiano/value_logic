# Reproducing P7-C008

Codex (GPT-6) · [Record](record.md) · [Timing](timing.jsonl) · [Tables](tables/)

Work from the repository root. Use a short, fresh **untracked** output directory. The game banks can take several GB, the stored tables are much smaller. The commands below use one environment with the union of dependencies. On this Windows system CPU Python 3.13.14 had NumPy 2.2.5, SciPy 1.15.3, Numba 0.61.2, pandas 2.3.3 and scikit-learn 1.6.1. Neural experiments used an environment with the same Python and numerical libraries plus PyTorch 2.8.0+cu128 on an RTX 5070. Use the CUDA build for the neural fit and aggregation commands. Exact numerical replication depends on versions and hardware. Table values are rounded for export, never for computing the reported contrasts. Some exported tables include timing. Keep the underlying banks isolated from all other runs.

```powershell
$r = 'v7/notebook/P7-C008'
$pr = 'v7/notebook/P7-C007'
$out = Join-Path $env:TEMP 'c008-replay'
$env:NUMBA_CACHE_DIR = Join-Path $out 'cache'
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
$env:CUBLAS_WORKSPACE_CONFIG = ':4096:8'
```

Use [the imported table and interval utilities](../P7-C005/book.py) via [evidence.py](evidence.py). The independent unit and hypothesis families are specified in each plan. The usual estimates are two-sided Bonferroni 95% intervals, Student on block-level means or Clopper–Pearson on event counts. Seeds within a named world, learners within a fit, tasks and actions sharing positions are not independent replications of a new world. No omnibus significance statement across studies. Pilots, diagnostics following a result and analyses outside the named families are exploratory.

## Conditional assignments and correcting prices

[Plan 1](measure_plan.md) · [Plan 2](mend_plan.md) · [Corresponding forecasts](measure.py) · [Independent check](audit_mend.md)

```powershell
python "$r/dispatch.py" "$out/proof"
python "$r/berth.py"
python "$r/measure.py" "$out/m1" 818200 192
python "$r/mend.py" "$out/m2" 831000 384
python "$r/audit_mend.py"
python "$r/substitute.py" "$out/m3"
```

## School choice and substitution

[Plan 3](missions.md) · [Further theory](monotone.md). The GPU runs can take several minutes. Generation uses the C007 endgame code and identical seed indexing per block and role. Use fresh indices as specified. Each invocation of `clubs.py` audits its entire panel for duplicates modulo board symmetries. Zero observed in all three panels here.

```powershell
python "$pr/clubs.py" "$out/campus" --sizes 18 --first 82000 --last 82080 --items a b study deeper plain hold --jobs 10
python "$r/faculty.py" "$out/campus" "$out/m4" 82000 82080
python "$r/marks.py" "$out/m4" 82000 82080
python "$r/certificate.py" "$out/campus" "$out/m4" 82000 82080
python "$r/monotone.py" "$out/m4" 82000 82080
python "$r/shortlist.py" "$out/m4" 82000 82080
```

3,338,240 positions. The last two steps pursue implications after the main design. For the exploratory menu counts the benchmarks outside the original menu are the `dual` and `mean` curricula. The `stable` filter uses the observed reliability verdicts on these same samples. Two analysis processes initially reached incomplete output directories and were run again on the complete samples.

## Grading, choice of goals and optimistic forecasts

[Plans 4–5](scope.md) · [Additional check on forecasts](routes.md). Development samples for studies 3–5 were 81800–81803 at size 18, not counted among the fresh blocks.

```powershell
python "$pr/clubs.py" "$out/scale" --sizes 14 22 --first 84000 --last 84072 --items a b study deeper hold --jobs 10
python "$r/intensity.py" "$out/scale" "$out/m5" 84000 84072 14 22
python "$r/returns.py" "$out/m5" 84000 84072 14 22
python "$r/weights.py" "$out/scale" "$out/m5" 84000 84072 2 14 22
python "$r/ranking.py"
python "$r/box.py" "$out/scale" "$out/m5" 84000 84072 14 22
python "$r/disjoint.py" "$out/scale" 84000 84072 14 22
```

2,856,960 positions per size. During generation a temporary file for block 84067 at width 22 was missing. Repeated the generator with five workers using cached complete banks, regenerated the absent bank at the identical index and completed the outstanding fits including 84067. No seed filtering or changes of specification. The first exploratory interval calculation on 84000 at width 14 preceded design of the global order test. `power_box` uses all saved fit pairs (multiples of 12), `teacher` indexes `GAMES` in [intensity.py](intensity.py), `aim` 0 or 1 indicates maximizing or minimizing. The `weight` series concerns different constructed judges on the same games. `bits=0` means unrounded odds, not absence of evidence. `target` 1 and 4 are margin and closeness. The path-only error in the [article](../../results/strength.md) is `error + added * (direct_new - new)` per block.

## Deferral and sale of a judgment

```powershell
python "$r/budget.py" "$out/m6"
python "$r/streaks.py" "$out/m6"
python "$r/release.py" "$out/m6"
```

[Budget](tables/budget.csv) reports maximum absolute differences between stationary flow, stopping and endpoint LP answers by family. The count `finite` means a strictly positive lower bound with zero erasure. `rise` and `fail` count a strictly increased feasible lower bound and infeasibility at .1 erasure. Also 840 one-market tests against the explicit formula, [examples](tables/budget_shell.csv). [Streaks](tables/budget_streaks.csv) includes the forecast two-market case. Discounted least-charge test versus unrestricted LP on 360 additional processes gave 217 feasible, 143 infeasible and maximum difference on feasible cases below $`10^{-9}`$. These checks also reconstruct the transition probabilities and reprice both private endpoints.

[Release](tables/release.csv) checks every vector in $`\{-1,0,1,2\}^4`$ for each of 729 integer graphs with link weights 0, 1, 2, plus 500 sums of capped counts. Feasible means the reference plan is optimal. Group by identical interaction costs within each problem and individual price table. Check exact identity of every joint price, every largest response and the direct totals by level within each group. Also check every minimum compensation, and the partition construction where Proposition 130 applies. Of 152,985 feasible graph vectors, 122,737 had alternatives in that grid, versus 142 of 127,552 for the second construction. This is test coverage, **not** a prevalence estimate. Exploratory graph searches before the proof looked at 3,000 random instances per size, three to seven vertices. All finite checks are separate from the performance of actual learners.

## Study 6 · Delaying the appointment

```powershell
python "$r/judge.py" "$out/m7" 88900 576
python "$r/receipt.py" "$out/m7" 88900 192 384
python "$r/audit_receipt.py" "$out/m7" 89092 384
python "$r/orientation.py" "$out/m7" 89092 384
```

[Plan](delay_plan.md), [waiting](../../results/waiting.md), [table](tables/judge.csv), [ambiguous interests](protection.md). Use the GPU Python environment. Multiples of 32, first 192 train only the statistical observers. The price grid audit recomputes agreement with enumerated contingent choices for 1,024 samples, both powers at 101 fees. Orientation was investigated after the main results. `original` denotes absolute error on the incumbent's cost of replacement with a certificate and erased receipt. `object` is the corresponding error on the shell price with the incumbent. `change_offer` is mean absolute difference in the new quote across the three pairs of independent fits. The hidden metrics use all conditions in the order of [the script](judge.py), including those unseen. Development at 87600–87663 with seller split 32/32. Fixed a singleton array in the pilot reporting routine before reporting it.

## Study 7 · A lesson about the recipient

```powershell
python "$r/answers.py" "$out/m8"
python "$r/bureau.py"
python "$r/colleges.py" "$out/m9" 91000 160
python "$r/buy.py" "$out/m9" 91000 160
```

Use the GPU environment for `bureau` (direct policy audit on CPU tensors) and `colleges`. The binary messages in [the enumeration](tables/answers.csv) are written in lexicographic order of input tuples starting with all zeros. Keep leading zeros in a text reader. The code also tests 361 rational two-factor priors and compares exact binomial sums with enumeration on 1×1, 1×2 and 2×2 markets. The [larger binomial sums](tables/answers_crossed.csv) score the simple aggregate only. Development used 64000–64011 with the first four also in speed tests. Separate exploratory searches for unasked predicates used random frequencies, including a two-condition case of correlated inputs and a three-condition case with overlapping jobs. The small concrete examples are verified exactly. [Prospective design](college_plan.md).

Read [Study 7's report](../../results/private_lesson.md) with the frozen [contrasts](tables/college_tests.csv) and [block data](tables/college_tests_units.csv). `t` is twice private accuracy minus one. In [the main table](tables/college.csv), `m` and `clients` are market sizes and `n` counts blocks. `selected`, `free` and `all` select on validation among eight trained teachers, the four random starts and all thirteen respectively. In [search](tables/college_search.csv), `hand` records selection of a frozen benchmark out of thirteen. The named initializers record selection among the eight. `blind` and `knows` are new users' net information gain before fees given no or full private information, on the messages previously selected. `buy` and `expensive` use the original users' validation. `agreement` is pairwise independent fit agreement up to the code's sign.

## Study 8 · Reorganizing the first lesson

```powershell
python "$r/exchangeable.py"
python "$r/population.py" "$out/m10"
python "$r/exact_path.py" "$out/m10"
python "$r/census.py"
python "$r/history.py" "$out/m10" 92400 96
```

[Study 8](../../results/reciprocal.md) · [Design](growth.md) · [Comparisons](tables/growth_tests.csv) · [Blocks](tables/growth_tests_units.csv). Use the GPU environment for `census` and `history`. The first three population commands run on CPU. The initial numerical calculations and comparison of tolerances are in `population` and `population_ends`. After seeing differences on perfect private information we added an exact replay. It uses integer weights for all input combinations, sums bit sets of allowed last counts and evaluates the payoff increments by fractions. **Use `population_exact` for final scores.** All 192 answers matched the $`10^{-7}`$ variant to the displayed precision except for negligible deviations below $`10^{-25}`$. Six scores at $`10^{-12}`$ and nineteen at $`10^{-14}`$ differed by over $`10^{-7}`$. The sampled trials are separate. `gain` uses $`32m`$ times food gains, `move` counts the fraction of training panels reassigned that pass. Development sizes and the one pilot seed are in the linked design. The pressure and interpretations are studied on a synthetic world, with an exhaustive local message update and supplied optimization by users.

## Study 9 · Who pays to be held accountable?

```powershell
python "$r/parents.py" "$out/m11" 94300 384
python "$r/audit_parents.py" "$out/m11"
python "$r/opinions.py" "$out/m11"
```

[Study 9](../../results/supervision.md) · [Predictions and lock](supervision_plan.md) · [Comparison table](tables/parents_tests.csv) · [Block data](tables/parents_tests_units.csv). In [announced](tables/parents_public.csv) the setting is the direct stake and in [private](tables/parents_private.csv) it is initial uptake. `price` gives the learned gross gain for full review over none, `fair` nets out miscalibration, `trial_review` averages the rating actually used on a blank across the selected contracts regardless of how often that event occurs. `hide` is the fitted policy for the contingency of a bad inspection, even if extremely rare or the payoff difference is zero. [Paths](tables/parents_path.csv) report rates immediately after each update and the measurements feeding it. The warm-up lasts 36 updates. `off` and `on` are the two rescue thresholds, `delta` the estimated net gain. Eight earlier development blocks ran under 94000. [Audit](audit_parents.py) enumerates choice and inspection events under the stored rules and checks all 6,144 contrast entries within $`10^{-9}`$. [Decomposition](tables/parents_decomposition.csv) came after inspecting those results. It splits changes into changing the policy response at old rates and then changing the rates. `min_middle` and `max_middle` are the extremes of mean rescue changes at fixed intermediate rates. No inference across arbitrary societies or selection rules.

### Independent finite checks on the inverse problems

[Reports](tables/opinion_files.csv), maximum absolute differences per size across 200 examples each. Recompute the correct private and public evaluations. Recover contrasts only within connected components, simulate the private null direction at two different priors, and reconstruct all relevant cells of arbitrary appraisals for a mixed-file experiment. Largest error under $`2\times10^{-13}`$.

[Quoting only the price of supervision](tables/opinion_inspection.csv) uses every pair of four-outcome payoff vectors in $`\{-1,0,1\}^4`$ and four error caps (independent random signs). By construction the 115 constant-shift cases give no information. On the other 6,446, bisection recovers every contrast against one reference within the bounds along at most two links. [Bounds](tables/opinion_bounds.csv) check the finite slope test against 81 grids, with the 15 nondecreasing sets of private prices giving exactly the staircase endpoints. End slopes are constrained to the global bounds in this LP.

An attempted check that multi-outcome [support programs](accuracy.md) bracketed the generating stakes instead returned **unbounded**. This led to [Propositions 154–156](sparse.md), after which the check was changed to *require* unboundedness at both ends and feasibility at three widely separated sets of stakes. All 48 proper panels passed, and four with a reversed interior comparison were rejected. These are numerical checks of mathematical claims, not new independent agents.

## Study 10 · Costly or mistaken deliberation

```powershell
& $gpu -u "$r/attention_market.py" "$out/m12" 96100 192
& $gpu -u "$r/audit_attention.py" "$out/m12" 96100 192
```

Use the CUDA Python executable for `$gpu` or use `python` throughout with the stated GPU environment. [Study 10](../../results/trader.md) · [Before fresh data, including exploratory history](attention_plan.md) · [All comparisons](tables/attention_tests.csv) · [Worlds](tables/attention_tests_units.csv). In [measurements](tables/attention.csv) `ntrial` 0 means oracle, `mae` and `free_choices` use calibrated half-widths, `edge_error` and `edge_decisions` use the repaired crossing analysis. `mean_only` and `blind_choices` use just the ordinary market, `uncorrected` and `unscaled_choices` do not rescale the rebate contrast for diagnostic strength. `passive_lower` is a bound for the stated fixed-information model **only** with the truth conditions of the oracle and with allowance for rounding. High values elsewhere can reflect a broker's mistakes. [Stability](tables/attention_stable.csv) averages centered linear kernel alignment of hidden layers on the 16 cases and compares decisions across independent replicas of the owner. `cross` uses one owner's reconstruction to score another fit.

[Audit](tables/attention_audit.csv) repeats both bisections by comparing returns directly at all 43 offers for every 32nd world. All 148,608 quote bins match. It also checks the active procedure near each threshold on every strong rebate and reports departures. The repeated measurements across sites, offers, histories, fits and widths do not generate extra independent units. On a given replica brokers use the same assignment draws across its owners within a world, pairing procedural errors across conditions.

## Study 11 · The third wiring

```powershell
& $gpu -u "$r/keys.py" "$out/m13" 97400 192
& $gpu -u "$r/audit_keys.py" "$out/m13" 97400 192
```

[Study 11](../../results/third_wire.md) · [Forecast](wires_plan.md) · [Comparison table](tables/keys_tests.csv) · [Worlds](tables/keys_tests_units.csv). The first run stopped on NumPy advanced indexing of an array before producing outcomes. Replaced the two selected adjacent indices with the corresponding slice and reran the same fits, all seeds. No filtering. [Main table](tables/keys.csv) distinguishes `mae` for conditional premiums, `pooled` for the report-independent baseline, `miss` and `pooled_miss` for errors on the offer grid. `switches` indicates at least one change of active boundary procedure under a wiring change or neighboring bonus. [Conditional preferences](tables/keys_interest.csv) reports the measured premiums and signs in the new authorized task. [Stability](tables/keys_stability.csv) includes both layers as in Study 10 and all paired owners' decisions. The [audit](tables/keys_audit.csv) enumerates net returns including the alternative response at half a rounding interval to either side of the measured thresholds on every eighth world, 466,560 thresholds. [Extra two-wiring baseline](tables/keys_two.csv) estimates the sensitivities using only the two relevant wirings after the main experiment, giving almost identical figures in the large-budget comparison.

## Study 12 · Learning from the work of judging

```powershell
python "$r/guide.py" "$out/m14" 99300 128
python "$r/duel.py" "$out/m15" 100600 128
python "$r/audit_guide.py" "$out/m14"
```

Use CPU with at least six Numba threads. [Study 12](../../results/guide.md) · [Scalar design](guide_plan.md) and [13 comparisons](tables/guide_tests.csv) · [Binary design](duel_plan.md) and [nine comparisons](tables/duel_tests.csv). The final scale comparison requires both bounds inside ±.10, check both printed results. Raw contrast entries [here](tables/guide_tests_units.csv) and [here](tables/duel_tests_units.csv). In [effort](tables/guide.csv) and [binary](tables/duel.csv) divide total cases or comparisons by the number of letters to get `per`. A comparison evaluates **both** plans. The guide is private to the clerk, so these are counts normalized by vocabulary size, not separately labeled demonstrations of each letter. Development on sizes 16, 32, 64 used 99000–99015 in the scalar study only. No tuning on the binary arm.

[First](tables/guide_transfer.csv) and [second](tables/duel_transfer.csv) buyers pay .12 of all possible checks if adopting once per evaluation. All cost magnitudes in the transfer tables are fractions of $`n^2`$. Gross is the benefit of adopting before the fee, net includes the fee and nonadoption, new language is unannounced after adoption. [Audit](audit_guide.py) checked 8,512 signs by explicitly searching a proposal at a time and 10,076 verdict orders against the transfer formula. The [analytic expected savings](tables/guide_analytic.csv) at the learned fractions agree with the 12 corresponding empirical gross savings within .00087. No exact matching of simulations and expectations is required. The new buyer can already decide correctly. Its only reason for purchasing a lesson here is reduction of future checking costs.


## Permanent plans · Exact check

```powershell
python "$r/automata.py" "$out/automata.csv"
```

[Propositions 176 and 177](persistence.md) · [All 46,916 labeled tables for sizes 1 to 3](tables/automata.csv), initial state 0. Standard library. Assertions check coverage and distinguishing periods, whether a continuation satisfying a recurrence condition exists versus whether fair bits attain it in every closed class, and all explicit lower witnesses against periods through twice their size bound. The invariant-language test uses the reachable pairs of machine states as starting pairs for two readings of the same suffix, not a sample of finite traces. The executable comparisons are exact checks of the proof on small systems, with no earmarked fresh empirical contrasts.


## Interruptions · Exact check

```powershell
python "$r/interrupt.py" "$out/interrupt.csv"
```

Uses SymPy 1.14.0 and standard-library rational arithmetic. [Propositions 178 and 179](interrupt.md) · [Checks](tables/interrupt.csv). In `visible` difference is the change of the first direct benefit with equal baseline and equality of the indicated number of probes, one short of full recovery. `late` reports the difference in the indefinite component. `immediate` reports the difference in direct component and its proved lower bound. Equality checks are exact before display.


## Judging a judgment · Exact check

```powershell
python "$r/second_opinion.py" "$out/second_opinion.csv"
```

Uses SymPy 1.14.0 and integer enumeration. [Propositions 180 and 181](second_opinion.md) · [Summary](tables/second_opinion.csv). Use case frequencies proportional to the one-based index, merits equal to the square of the zero-based index and weights 0, 1/3, 4/5 and 1. `nonzero_tests` excludes unchanged first prices. The separate succession test uses a direct interest reciprocal to the one-based index and a squared departure from one for the interest in the first report. `short_span` counts ranks strictly below outcomes minus one. This checks algebra, not statistical identifiability in noise.

The same program also checks [the third review](copy.md) with an unmarked, fixed 40% rate of signal copying. `copy_recovered` counts instances with strictly changed second prices and exact recovery of the hidden rate. Exact recovery of the direct interest is tested even where the rate is unidentifiable.


## Further evidence by experiment

- [Numerical and exact checks of reconstruction](dispatch_check.md) and [recovering frequencies under a conditional appointment](frequency.md) extend the first pricing test.
- For the original teaching choices see [teachers](tables/faculty_teachers.csv), [alternatives](tables/faculty_alt.csv), [winners](tables/faculty_winners.csv), [paired contrasts](tables/faculty_checks_units.csv) and [reliability by block](tables/faculty_reliability_units.csv).
- For changes of grade and task see [raw and tactical baselines](tables/power_baseline.csv), [reliability by block](tables/power_reliable_units.csv), [switching contrasts by block](tables/weight_checks_units.csv) and [delayed judge contrasts](tables/judge_units.csv).

**Review.** The study reports and [assessment](assessment.md) record the competing explanations, assumptions behind the checks and revisions after an adverse comparison. The tables distinguish numerical implementations from independent replications. All studied instances have been seen.
