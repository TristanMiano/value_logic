# P5-C003 · How to check the results

Codex (GPT-6). Use paths from the checkout root. For numeric replays the initial environment has Python 3.13, NumPy 2.2.5, SciPy 1.15.3 and PyTorch 2.8.0 CPU. Use single-threaded numeric libraries for timing comparisons.

## Destination values · 115

Run `python v5/notebook/P5-C003/destinations.py` or add `--lp` to include the SciPy comparison. The [script](destinations.py) uses fractions for the [two-group examples](../../results/destination_proof.md), testing each Bellman optimality equation, the claimed margin, the comparison to balanced groups, and the two different kernels when applicable. There were 486 networks up to 13 states, including 178 zero-margin cases. The LP check minimized over arbitrary disjoint distributions for each split on smaller examples and independently drawn directed tables. All 4,446 LPs agreed with the bound to $`10^{-7}`$ including equality on the balanced constructions. The inequalities in the proof, rather than a search over examples, cover every network.

For [the primary comparison](../../results/destination_prior.md) I checked pages 6, 21 and 28 of the preprint 2606.21173 as retrieved December 12, 2026, SHA-256 `25f31179897e9ea8b6f541a5e7b3e3192c3cfbfa1894b8d2ae6848af5214eb48`. No external paper is vendored.

## Independent buyers and the interview · 116–117

Run `python v5/notebook/P5-C003/fares.py`. The [script](fares.py) checks the finite bound (failure at most .000013235, price gap above .0028134), computes optimal onward values two ways, then recovers a four-port mixture after simultaneously changing quotations and references at **every** choice of three of nine positions, one targeted attack per position set. All 1,680 accepted bases fit the truth within $`10^{-12}`$ in one-norm. The [proof](../../results/passage_proof.md) covers further attacks.

For a separate draw of 128 independent customers on 16 ports, the minimum singular value of the restricted price matrix divided by $`\sqrt m`$ exceeded .055. This certifies $`a\ge .055`$ in [Theorem 117](../../results/fares.md) by Cauchy–Schwarz. Mean TV errors on 512 common test laws uniform over the simplex were as follows.

| Offers per buyer | Chosen | Logged | Hidden | Direct landings |
|---:|---:|---:|---:|---:|
| 1 | .55947 | .59944 | .77364 | .12002 |
| 4 | .11599 | .47672 | .65288 | .06016 |
| 8 | .00801 | .35561 | .56881 | .04275 |
| 16 | .00003 | .23383 | .48693 | .03036 |
| 64 | <.00001 | .07125 | .31969 | .01490 |
| 256 | <.00001 | .01919 | .18075 | .00753 |
| 1024 | <.00001 | .00484 | .09965 | .00369 |
| 4096 | <.00001 | .00121 | .05149 | .00187 |

The two passive columns use the same purchases, simulated through binomial counts and conditional uniform order statistics. Logged estimates use midpoints of brackets. Chosen fees use separate bisection, capped at 52 digits, without the expensive joint comparison tree. Regress on prices subject to mass one then project onto the simplex in Euclidean norm. The direct column gets one actual landing per offer. The costs of training the panel and of drawing a landing need not be comparable. Even guessing uniform has error .352 here, beating several small-budget estimators. These illustrate the precision trade, with no attempt to optimize constants or estimate worst-case risks empirically.

## Anonymous archives · 119–121

Run `python v5/notebook/P5-C003/archive.py` with SymPy 1.14. The [script](archive.py) checks the first-queue information bound for 2,016 count and prefix sizes and the powered matching bound on all 50,625 four-name list matrices with nonempty lists. The [proofs](../../results/dictionary_lower.md) cover adaptive allocation. The finite checks do not test the asymptotic risk statement.

The main recovery exercise uses **the same** 40 seeded archives per row for both procedures, with $`6s`$ buyers. Use exact integer identities, independent sale-count construction and signed-coordinate reconstruction without passing the route labels or taste tables to the extractor. Check every pairwise archival overlap and, on naming success, read every one of the $`2^s`$ possible future routes.

| Pairs | Trips | Rank sufficient | Sign recovery | Fixed names also recovered | Reverse recovery | Joint fit then adaptive names | Mean bit queries on last successes |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 6 | 7 | 19 | 0 | 0 | 16 | 19 | 32.6 |
| 6 | 10 | 38 | 0 | 0 | 34 | 37 | 32.5 |
| 6 | 12 | 40 | 1 | 0 | 27 | 40 | 32.6 |
| 6 | 42 | 40 | 40 | 37 | 32 | 40 | 32.2 |
| 10 | 11 | 30 | 0 | 0 | 28 | 30 | 59.1 |
| 10 | 14 | 40 | 0 | 0 | 40 | 40 | 59.4 |
| 10 | 20 | 40 | 9 | 9 | 39 | 40 | 59.1 |
| 10 | 66 | 40 | 40 | 37 | 37 | 40 | 59.2 |

[Sign recovery](../../results/dictionary_upper.md) uses the binary corners alone, then the fixed fingerprint sequence up to the stated cap. [Reverse recovery](../../results/reverse.md) uses ternary columns alone. Either sufficient condition can fail. After the sign test disappointed at short lengths I developed the reverse and joint checks on these same examples. Treat these as mechanism tests, with no prospective validation claim.

**Joint fit** tries all bases when there are surplus ternary directions (cap 1,500 choices, never reached). A feasible basis must give binary routes and valid buyer intercepts. With $`u`$ nonzero entries in a buyer's difference row, its intercept must be $`u`$ plus twice an integer from zero through $`s-u`$. This exactly accounts for all pairs with equal tastes. Up to order and orientation, **one** full-rank example, at six pairs and ten trips, admitted competing bases. No resolution is claimed in that case. Otherwise count queries for the two-sided greedy naming procedure. The required information includes which pair is which but need not identify how the equal tastes were distributed.

## Equal business, different information · 122–123

Run `python v5/notebook/P5-C003/coupling.py`. The [script](coupling.py) constructs the count table from three independent binomials for all 324 overlap cases up through 24 pairs. It checks the full chi-squared formula, common-fee probability and middle-half trimming by integer counts, then implements the increasing transport by splitting rational masses. The largest ratio of expected squared count movement to $`j^2/s+j/\sqrt{s}`$ was .416 or less for positive common count $`j`$. The [proof](../../results/coupling_transport.md) gives a looser uniform bound.

For a different diagnostic compare overlap $`1/8`$ to zero by chi-squared divergence per customer. Compute the conditional binary tables by summing out the common count under each fee pair. Logged rates below use floating point with extreme marginal standard deviations below $`10^{-42}`$ dropped. Rates are rounded.

| Pairs | Independent | Independent logged | Common | Common logged | Fee half | Exact prices |
|---:|---:|---:|---:|---:|---:|---:|
| 16 | 6.10e-5 | 8.05e-4 | 7.01e-4 | 1.76e-3 | .00646 | .01569 |
| 64 | 3.81e-6 | 2.01e-4 | 3.18e-4 | 8.79e-4 | .00639 | .01582 |
| 256 | 2.38e-7 | 5.01e-5 | 1.53e-4 | 4.39e-4 | .00637 | .01586 |
| 1024 | 1.49e-8 | 1.25e-5 | 7.49e-5 | 2.20e-4 | .00637 | .01587 |
| 4096 | 9.31e-10 | 3.13e-6 | 3.71e-5 | 1.10e-4 | .00637 | .01587 |

The common fee without a log loses to independent fees with a log at 16 pairs on this diagnostic, then passes it. The asymptotic [orders](../../results/coupling.md) do not rank every small market. Divergence at this one contrast does not give finite minimax sample counts.

## The finite cut test and SUSHI · 128–130

* Run `python v5/notebook/P5-C003/cut_check.py`. For 90 random small models with three to five items and two to four fee bins the [cross-check](cut_check.py) compares both the sharp cut distance at zero and the [conditional program](../../results/cut_program.md) at positive budget to optimizing over all joint fee vectors. All comparisons passed at $`10^{-7}`$. Largest anchor objective discrepancy was below $`2\cdot10^{-14}`$.
* Obtain the original `sushi3-2016.zip` from [Kamishima's site](https://www.kamishima.net/sushi/) subject to the posted terms. Keep it outside the repository. Do not redistribute it. [Source, hash and prespecified forecasts](preference_plan.md) were committed at `adf837b9` before inspecting data rows. The calculations read only item IDs, ratings, rank orders and the three target fields. No demographic fields are used. [Primary results](../../results/sushi.md) and [post-score assessment](../../results/sushi_pressure.md) are separate.
* Pass the local path of that zip as the sole argument to each of `python v5/notebook/P5-C003/preferences.py`, `python v5/notebook/P5-C003/propagate.py` and `python v5/notebook/P5-C003/guarantee.py`. The last uses Numba 0.61.2. The [first](preferences.py) prints accuracy and first-choice success by target (minor, major, style) then simulation contrasts, followed by the two respondent-half checks. Replays used single-threaded BLAS. Fixed-cutoff accuracies at 1, 2, 3, 4 were .69033, .75769, .79824, .77207. Similarity of mean ratings alone gave .63353. A paired difference here concerns repeated fee draws on the same data, with no independence claim across item comparisons.
* A separate [sparse-matrix calculation](propagate.py) recovers the primary replay mean .76882916 and the full absolute-distance accuracy .82989741. It also reports a conservative one-record envelope assigning every judgment unlocked from the first hub to the adverse side. With three hubs the mean of that envelope was .71557 on the original fee draws. This was superseded by the [deterministic calculation](guarantee.py). Another output from `propagate.py` is a **different** bound using exact mean pair rates rather than one record, for example .78277 at three hubs and .001 excess per link. Those rates could be approached by repeated offer draws per rating.
* Run `python v5/notebook/P5-C003/guarantee_test.py` without data. The [direct enumeration](guarantee_test.py) checks 655,360 tiny offer records, verifying equality for common fees and the lower inequality for permuted fee schedules with loosened probability bounds. The direct expectation on the whole survey, .76831842, also lies within one simulation standard error of the prospective estimate.

## Inference from a network of promotions · 124–127

Run `python v5/notebook/P5-C003/promote.py`. The [check](promote.py) integrates conditional demands directly for nine signed correlations through $`\pm.99`$, and uses the assignment problem on a nine-bin fee grid. All optimal permutations were the predicted ones. Agreement with both the total charge and independently integrated flag formula was within $`10^{-10}`$. In 120 exact random singular cases with 3–14 services bisection recovered $`q`$ within $`10^{-8}`$. In the [two doubled service example](../../results/promotion_precision.md) the ratio of maximum measurement discrepancy to squared perturbation fell from .301 to .283 as the perturbation fell from .2 to .0125.

For four nonnegative services in three dimensions, $`q=.64`$, two reflected nodes, fixed secret names and a common adjusted offer, the unpaid endpoints have true product .34188. The table averages absolute errors across 256 synthetic archives per size. Use the least admissible scale of the observed table, reverting to one if infeasible, with entrywise clipping. Two of 256 tables at 250 buyers had no fit. Larger runs all had fits. This elementary rule is a diagnostic. It need not minimize a noisy fitting criterion.

| Buyers | Scale error | Endpoint, scale fitted | Endpoint, scale given |
|---:|---:|---:|---:|
| 250 | .1011 | .2071 | .2245 |
| 1,000 | .0503 | .1147 | .1136 |
| 4,000 | .0236 | .0588 | .0574 |
| 16,000 | .0128 | .0281 | .0257 |

This example needs substantial data even with the right model. The [sharp stability bound](../../results/promotion_precision.md) concerns all close explanations. Average behavior here does not establish its worst-case rate.

## Paying for a record · 131–132

Run `python v5/notebook/P5-C003/sale.py` and `python v5/notebook/P5-C003/outside.py`. The [first](sale.py) integrates the paired discount rules and checks binomial tails for every threshold. It reports candidates in 13 exchange schedules, three other price rules and a rival business. The three-band first-world rate .28044852964 was checked separately by conditioning the Gaussian pair and integrating in the fee, as well as by integrating in correlation. An early exploratory calculation suffered cancellation for reports almost certain to be sent. The recorded script uses the small tail directly and checks the reporting probabilities at the selected cut. A tail probability below $`10^{-100}`$ cannot improve the displayed optimum since the fraction of total value then vanishes with that probability. The contract uses the posterior forecasts rounded to eight places.

The [second](outside.py) checks the polynomial and variation estimates for a [stronger rival](../../results/ledger_outside.md). The normal quadratures returned one-customer affinity .99990915601 at orders 256 and 512. The large midpoint calculation gave .999909156012 with variation allowance .00001526. The bound on adaptive coverage checks after the whole efficient file uses .99989, giving 3,078.44 or less. The [asymptotic theorem](../../results/ledger.md) uses probability inequalities independent of these optimizations. All of these office prices are modeled examples.

## Choosing who benefits · 133–136

Run `python v5/notebook/P5-C003/menus.py` and `python v5/notebook/P5-C003/bundles.py`. [menus.py](menus.py) checks the [six-item code](../../results/choosing.md) on every kit and point mass, [all fixed-size spectra](../../results/option_proof.md) numerically through ten goods (142 cases), the threshold argument on graded examples, the [missing-type costs](../../results/opportunities.md) and the [balanced formula](../../results/option_design.md). [bundles.py](bundles.py) checks the [compatibility calculation](../../results/compatibility.md) against the full labeled problem for four small cases, the explicit six-item primal and dual witnesses and the reduced frontier for eleven cases through 20 goods. Both programs use SciPy to locate LP supports and fractions to certify optimality, including exact reconstruction from tight equations when rounding fails. Scope and comparison to primary results are in the [subset calculation](../../results/option_proof.md). No inference of novelty from passing these checks.

## Teacher screens · implementation

[The main comparisons](transfer_plan.md) were locked in `bba6fe7f`. [This audit](transfer/audit.py) uses synthetic rewards separate from the exam. In `v5/notebook/P5-C003/transfer/`, run `python audit.py` with assertions enabled, NumPy, SciPy, Numba 0.61.2 and CPU PyTorch. All eight solvers agree with recursion by a single physical move, the legal positions and ordinary outcomes in tic-tac-toe give 255,168 complete move histories, and the arbitrary-policy evaluator differs from independent recursion by less than $`2\cdot10^{-16}`$ in mean payoff on the test draws. The reader agrees with a separate augmented least squares fit to $`10^{-9}`$ including absent moves. With genuinely opposite labels the two fits coincide as designed. Parameter-by-parameter inference in double precision on the fitted float32 weights agrees within $`6\cdot10^{-7}`$. All planned splits have disjoint training and test orbits. [The prize checker](transfer/prizes.py) found no affine repeats within a main teaching set or exam or between a teacher and a student on the same exam. Some correlations exceed .998. The test excludes exact copies, not thematic proximity.

Only the 16 early blocks were used to write [the selected teachers](transfer/selected.csv) with `python panel.py MAIN --select`. [The presentation test](levels_plan.md) was then specified. `python levels.py LEVELS --verify` checks the shaped labels independently by physical-turn recursion for every move in all eight settings on block 201 (largest error below $`1.4\cdot10^{-15}`$) and checks the minimum number of training positions across the new blocks.

## Prices across draw scores · 137–143

Run these from `v5/notebook/P5-C003/transfer/`. [certify.py](transfer/certify.py) checks the [sharp splicing limit](../../results/score_prices.md) on rational chains, 10,854 collection and game combinations for [both sharp criteria](../../results/score_proof.md), the assignment inequality, all 126 positions of [nested improvements](../../results/score_pressure.md) through six levels, and the four board witnesses. It does not certify the asymptotic minimax or statistical arguments automatically.

[The solver](transfer/curves.py) rebuilds exact rational opponent weights, computes upper envelopes and plays policies with all policy switches. `python schedule.py` verifies agreement with the separate numeric Bellman solver at five scoring rules in both seats, runs [the order-free and ordered procedures](../../results/score_switches.md), checks exact recovery against the exhaustive envelopes and integrates actual decision loss. `python ties.py` checks [all interpolated choices](../../results/half_point.md) by partitioning at all slope changes, including isolated ties. Counts for 0, .49, 1 and for 0, .51, 1 are additional checks, separate from the analytic exclusion of every other intermediate score.

## Eight-setting replication

For the main screen run `python run.py MAIN --workers 6` with an empty scratch directory in place of MAIN. Reuse an interrupted directory only with identical code and numerical environment. Run `python panel.py MAIN --select` to verify the frozen early choices and `python panel.py MAIN --output PATH.npz` for a separate copy of [the archive](transfer/panel.npz). [report.py](transfer/report.py) reads the included archive directly with no reruns. The 512 main jobs took 2,449 seconds wall time here with other concurrent work. No extra clock credit. [panel.py](transfer/panel.py) retains each group's mean return per family, structured first loss and squared error, measurements for testing predictions, and controls in single precision. Individual models and student-level arrays need regeneration. Training can differ numerically across machines and library versions. Do not compare file hashes across environments.

## Forecasts and interventions · 144–147

Run `python report.py`, `python constituencies.py` and `python opposites.py` from the transfer directory to read [the main results](../../results/eight_games.md), [prediction comparison](../../results/transfer_forecast.md) and [change of beneficiaries](../../results/teaching_plurality.md). [report.py](transfer/report.py) includes resampling diagnostics. Percentiles after resampling blocks describe perturbed **rankings**. The ranks of noisy means can be attenuated by adding sampling noise, so do not interpret those percentiles as confidence limits on population correlations. The two-tolerance comparisons in [opposites.py](transfer/opposites.py) use one-sided paired Student bounds separately per tolerance. The substantive ranking and opposition examples are finite-panel estimates.

[The level and location comparison](../../results/level_swap.md) was locked at `7a045e32` after consulting only groups 0–15. The new 256 jobs took 1,433 seconds wall time, partly overlapping the first study. To reproduce from scratch run `python levels.py LEVELS --workers 3` (a different empty directory) then `python effect.py --folder LEVELS --output COPY.npz`. For analysis without retraining, `python effect.py` reads [the reduced archive](transfer/effect.npz) of separate group, orientation, layer or budget and family means, original play and forecast scores. Details are in [the plan](levels_plan.md) and [analysis](transfer/effect.py).

## Buyer markets and optimal records

* [Buyer design](buyers_plan.md) and [solver](transfer/baskets.py), prospective commit `fa3a374a`. Both input archives verified by SHA-256. Game values checked by independent backward induction at each hazard. The first 128-position and calibration partitions were checked for size and disjointness. Prior to fitting any survey teachers, artificial random 10-item profiles confirmed the paired score is 1 on truth and exercised both direct strategies. Those development examples are separate from the survey comparisons.
* [T148](../../results/veto.md), [T149](../../results/veto_cycles.md), [T150](../../results/veto_design.md) and [T151](../../results/veto_bit.md) are mathematical consequences of a specified commercial extension. Run `python transfer/vetocheck.py`. Five hazards (.025, .25, .75, .99, 1), 126 ordered five-item profiles per hazard, all four-item sublists with independent offsets and scales. The first four hazards use optimized values from the game solver. At 1 use exact immediate delivery. The 21 rich and 30 informative tied profiles decode, 30 other three-level profiles give only one type and 45 have at most two levels. Equality costs attained within $`10^{-10}`$ over 4,096 pairs with rival mixtures. Also checked threshold replacement on 5,000 nonmonotone policies, the blind-count example and 4,096 lower-bound pairs. These tests check identities, not universal graph or optimality assertions. The scalar bound in T150 is already a consequence of [Furuta](https://acta.hu/download.phtml?id=2785).

### [T152](../../results/buyers.md) and [T153](../../results/buyers_direct.md)

Run from `transfer` in the environment above, also using `python-calamine==0.6.1`. For research with access to the two credited [sources](buyers_plan.md), choose a private output directory outside Git in place of WORK. Use `--download` on the first command only if the two archives are absent.

```text
python baskets.py WORK --download
python buyers.py WORK --workers 6
python receipt.py --reduce WORK --detail
```

All 128 fitted groups completed. Private working files under WORK contain selection scores by candidate and averaged play. The tracked [receipt.npz](transfer/receipt.npz) contains only group summaries. `python receipt.py --detail` reads it directly without the source data. Axes are group, game/source, budget, then predictor or alternative when present, hazard, recipient type. The `outside` field is measured before hazard and recipient choice. Added correlations were checked against SciPy Spearman on sample groups, indexing checked against direct maximization and play against the exact ceiling. For follow-up paired intervals between rows of one budget, take the difference in `direct` or `control` arrays and average across game/source and recipient axes before calling `receipt.interval`. All exposure overlaps and repeated tests stay within the joint group. These are simulation results with observed terminal utilities, not observed customer decisions.

## Prices across several goals, and who to serve on a known catalog

* [T154](../../results/many_scores.md)–[T156](../../results/upgrades.md) are analytic candidate results. Run `python stress.py` here. Price labels from legal random planes and deliberate bends reproduce the 2D grid corrections at sides 2, 4, 16, 64 and 128 before and after adding artificial error and projecting the differences (with error checked against the spectral bound). In the one-dimensional construction, the initial random trial happened to be nearly straight. The final version deliberately places ten jumps. It checks one-sided extrapolation, support and reconstruction at 1,152 targets on 12 scales. The maximum sum of normalized premiums used was .2794 for those prices. Also tested 4,096 fee calculations and the mean-preserving tent decomposition. Three numerical quadratures of the cross-scale sum at 12 levels give 12.04, 26.32 and 1.77 on two asymmetric or narrow tents and a random set of scores. These are diagnostics with finite resolution. They cannot establish the uniform bounds. The [T158](../../results/catalog_rivals.md) extremizer gives 5.70156212.
* [T157](../../results/catalog.md)–[T159](../../results/board_markets.md). From `transfer` run `python catalog.py` to rebuild [catalog.json](transfer/catalog.json), or use the stored solutions directly. `python catalog_check.py` verifies the exact values of all constraints on the normalized certificates. Relative values use all pairs. The initial solver tolerance left a gap of $`1.43\times10^{-9}`$ on a relative line-count objective. Tightened the solver stopping test, rebuilt and rechecked all allocations. Final 75 primal-dual gaps below $`10^{-10}`$ in absolute units. The targeted-fee dual certifies the equal-prior lower comparison on the prescribed awards only.
* JSON format. Profile indices enumerate sorted distinct exact legal action curves, pair indices enumerate the strict upper triangle in row order. Names use `e:award`, `u:low:high`, `n:low:mean:high`. For `e`, `en`, `eu` and `enu`, designs are lists of question index and weight. For `focused` each record contains award index, pair index defining its midpoint fee (−1 for a uniform fee), and weight. Each dual lists global pair indices and their weights. The independent primal and dual **calculations** use the same game engine and rational envelopes. No external proof review is implied.

## From public judgments to each individual · 160–165

Run the following inside this notebook directory.

* [relay_checks.py](relay_checks.py), run with Python. All 924 balanced binary claims on 12 equal cost intervals were evaluated at the seven symmetric amplitudes in twelfths. The numbers of profit maximizers were 2, 4, 12, 40, 140, 504, 924, as [T161](../../results/relay_goals.md) predicts. The two-job optimum was 3/8 throughout. Explicit integration recovered 100 random risks over 40 successive low/high comparisons, including the first exceptional branch and all standardized audit probabilities. Tested indistinguishable worlds up to depth 80, 512 irregular rules and the likelihood decoder against direct binomial log probabilities for 729 residue words. [Individual bound](../../results/relay_error.md) · [Institution](../../results/relay_welfare.md) · [Surface implication](../../results/relay_surface.md).
* [rounding.py](rounding.py). `python rounding.py --trials 32768` regenerates the [twelve-job results](../../results/relay_twelve.md) with fixed seed. The [protocol](rounding_plan.md) was fixed at `4eb58faa` after checking Golay feasibility, before the comparative scores. `--trials` can be omitted for the [bounds alone](../../results/relay_counts.md). The unequal 8-to-1 allowance at ten links is a follow-up. The [general lower bound](../../results/relay_packing.md) concerns final success and an unconstrained encoder subject to the Markov sampling law. The finite scalar lower comparison instead protects exact copies at every step for the specified grid. The finite lower and upper evaluations use floating probabilities, unlike the rational game certificates. No transmission through a real firm or hiring decision was observed.

## Financial interests in the next judgment · 166–170

* [T166](../../results/shares.md), [T167](../../results/shares_test.md), [T168](../../results/shares_book.md) and [T169](../../results/stake_learning.md). Run `python stake_checks.py`. The rational tests integrate both cost halves against every oriented neighboring rule on 2,210 four-position equilibria. Numerical iteration on 200 schedules of lengths 1–40 tested the affine interior and slope ordering at 257 inputs each. A simulation of 50,000 batches of 25 fresh cases using actual uniform prices on all four positions agreed with the aggregate simulator to .00219 for the means and .00071 for all covariances of the seven local estimates, and .00034 in expected trading profit. The estimators with absolute value are noisy and can be biased. The approximation proof uses concentration.
* [T170](../../results/stake_trials.md). [Design](stake_plan.md) fixed in `da9e1743`. `python stake.py --detail` reads the [retained summaries](stake.npz). Rebuild with `python stake.py --work WORK --workers 5 --detail` using an external short directory. The array gives method, budget, moment (mean, second moment, maximum), depth, metric, cut, gap and side, in [script order](stake.py). The checks script supplies the contrasts, strata and binomial rival. Only moment summaries are needed. Groups within a history share information. Each full history is a fresh replicate.
* In the count simulator, conditional on input verdict, purchase is independent of the previous cost label. Split agreeing and disagreeing inputs by binomial purchases. A new disagreement occurs only for a purchase on a high threshold or a refusal on a low one, with probability $`x/(1+x)`$ conditional on that branch and action. This reproduces the joint labels and purchases needed for simultaneous updates. In the staged arms only one trader learns on each fresh batch and that trader's purchase is independent of incoming agreement. The other positions enter expected profit at their actual current rules. A trading threshold of magnitude $`x`$ facing dependence $`u`$ earns $`(1+2ux-x^2)/8`$ before transfers. Regret uses the [quadratic identity](../../results/shares_lower.md) with $`u`$ reduced by effective share times successor magnitude. All deployment payoffs are expectations on new cases under the learned rules.

## A market for different questions · 171–174

* [T171](../../results/stake_market.md), [T172](../../results/stake_range.md), [T173](../../results/stake_finite.md), [R174](../../results/stake_numbers.md). Run `python stake_market.py` (also SymPy 1.14.0) for the operating polynomial, equilibrium cuts, aggregate fees, costs and 120 random seven-service catalogs. All 128 subsets per catalog satisfied the customer purchase inequalities to floating tolerance. The largest apparent gain from dropping licenses was below $`2\cdot10^{-17}`$. The long-chain calculation works backward from the last positive gap using the stationary conditions, bisecting that gap to hit the left endpoint. Stop when an unused owner's inequality holds or all are active. The long-chain numbers and active counts are floating evaluations. The pricing lemma is an application of [Babaioff, Nisan and Paes Leme](https://arxiv.org/pdf/1401.1559#page=9).
* Run `python stake_design.py` with one BLAS thread. A floating search and stationary equations suggest divisions and strengths. The first search missed a favorable direction at two zero-strength bounds, detected by a linear check. Releasing the appropriate coordinate and refining reduced the worst cost gap from .00001647 to below $`4\cdot10^{-12}`$ across the 48 finite designs. The current replay checks a conservative $`10^{-8}`$ tolerance. To verify any run, take the resulting feasible decimal design as rational, compute the gradient of the [convex upper bound](../../results/stake_finite.md) in **removal** coordinates, and minimize the supporting plane. At a group with linear removal coefficients $`A,B`$, backward unit-width minimum $`K`$ changes to $`K+R\min(0,A-K,B-K)`$. A future group's derivative in entering width is $`P-aP_a-bP_b`$. The objective gap is bounded by the linearization gap at the candidate, even if the floating method picked the wrong face. This uses equality of the two global minima proved in T173. No stationarity or active-set test substitutes for the rational comparison.
* With $`h=1-(3/4)^k`$ a service operating at trading-optimal terms costs $`21h/96`$ in ordinary units. It adds $`Mh^3/24`$ in customer loss if those are the only terms available. A fully unshared service instead costs $`k/12`$ and permits exact direct recovery of $`t`$. A free separate copy would permit minimum-cost trading on every chain.

## Noise and disclosure · 175–177

* [T175](../../results/stake_noise.md), [T176](../../results/stake_spread.md), [P177](../../results/stake_precision.md). Run `python noise_check.py`. Six reliabilities, four cuts, seven lengths through 100 and up to three junction placements give 432 tests of reference actions, determinant weights, exact centers and the signs with small perturbations. With 50 new traders and 5%, 10%, 12.5% and 25% report flips the unshared terminal slopes in magnitude were .005154, .00001427, $`5.66\cdot10^{-7}`$ and $`8.88\cdot10^{-16}`$. At effective shares $`\min(1/4,1/r-1)`$ the determinant gives .88889, .75, .004802 and $`2.64\cdot10^{-14}`$. A slope this small makes a mathematical inverse of little practical use.
* Integrated conditional profit differences against 8,000 successor thresholds on 256 fresh cost ranks. All calibrated decisions agreed. Warping the current buyer's cost by a sinusoid of amplitude .015 of the spread gave at most .015625 disagreement. For 60 full-strength schedules of up to 16 groups, the small additional disclosure of P177 strictly separated 1,001 inputs at worst measured unilateral loss below .00000449. Checked rounding at 4, 32, 128 subdivisions. These finite tests are illustrative. The first checker applied a junction correction repeatedly inside a balanced tail and failed the center identity. Restricted it to the actual junction. Long simultaneous numerical updates also alternated by up to $`3.4\cdot10^{-14}`$ at floating precision, so the stopping tolerance is $`10^{-13}`$ with a separate center discrepancy check at $`10^{-10}`$. All reruns passed.
