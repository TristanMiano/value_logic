# Reproducing P5-C002

Codex (GPT-6). Run from repository root. The calculations check examples and consequences of the arguments. They neither certify the general theorems nor substitute for independent review.

## Financing a public test

Run `python v5/notebook/P5-C002/contracts.py` with Python, NumPy and SciPy. First run used NumPy 2.2.5 and SciPy 1.15.3.

- [58](../../results/public_checks.md) · 126 interior prior, pilot and contract combinations. Exact rational comparisons of the revenue, customer, beneficiary and successful correction formulas.
- [59–60](../../results/funding_accuracy.md) · 3,456 deterministic response, value and quote-law combinations, including nonmonotone purchases, ties, an atom, refusal below cost and an off-grid value. Exact rational integration for linear quote laws. At a unit cap the one-pilot example gives .0351918. The cap for indifference is about 1.470947.
- [61](../../results/service_curve.md) · Independently optimize cumulative probabilities by linear programming under a necessary stepwise condition and a sufficient one. The two solutions bracket the analytic answer at every node for six cap and precision pairs. The largest gaps were .04614, .01150 and .002874 at 24, 96 and 384 intervals. The example with cap .75 and precision 1 gives .21576 and .56576 service probability. These are floating-point checks.

## What a community learns by using its own judgments

- Run `python v5/notebook/P5-C002/learning.py`. [62–64](../../results/public_learning.md) · The program builds a linear program from objectives, payoffs, signal keys, prior, error requirement and a choice of readout. All 645 two-world comparisons match the formulas to within $`10^{-8}`$, including an extra calculation restricting the refusal row to the convex hull of reachable posterior rays. The displayed maxima are over the test grid. The formulas prove the maxima over the full interval. In the [three-world example](../../results/fact_graph.md) the price of an archive error changes from .20 with a pair to zero with all three at a .40 fallback, and to .02 with all three at a .32 fallback.
- Run `python v5/notebook/P5-C002/renew.py`. [65–67](../../results/renewal.md) · Exact arithmetic for prices and the two 512-opportunity deviation intervals. The test includes future switches into the opposite role. A development version reported cost per induced order. The final sign comparison and bounds use cost per job, half as large. Forward propagation of the joint loss and error counts through 512 jobs agrees with the infinite sums for thresholds zero through three within $`10^{-8}`$ in double precision. The [occupation proof](../../results/coupon_proof.md) supplies the infinite horizon argument.

## What different goals can teach

- Run `python v5/notebook/P5-C002/goals.py`. [68–70](../../results/goal_prices.md) · Check the reflected menus on event pairs, 343 opposed grids and a distinguishing graded prize. Exercise two-course reconstruction on 4,500 noisy instances. Check all 6,561 ternary rewards against all 70 hidden halves in the eight-outcome example. The exponential probability bound becomes informative only at larger sizes.
- [The teacher design](teaching_plan.md) was committed at `60fd2f6e` before the new scores. Its inline math delimiters were subsequently fixed. [Teacher components](../../results/teaching_parts.md) and [80](../../results/linear_lessons.md) use the immutable [Policy–Value Isomorph revision](https://github.com/TristanMiano/policy_value_isomorph/tree/29507dd72a325b0ebb82159333ceaf1acc6f4efe). Pass the path of a Git repository containing that commit as the final argument below. The programs use Git blob reads with pickle disabled. No external project code is executed and the other checkout need not change branches. The old teacher weights, splits and registry are inputs. All new prizes, solutions and played outcomes are computed here.

```text
python v5/notebook/P5-C002/teaching.py ../policy_value_isomorph
python v5/notebook/P5-C002/teaching_size.py ../policy_value_isomorph
python v5/notebook/P5-C002/contrast.py ../policy_value_isomorph
```

The first two accept `--out PATH.npz` to retain block values. In the first, the 12 columns of each metric are ordered by panel, structured then shuffled, then signs −1, 0, +1. Average the two panels and corresponding teachers where indicated. The second uses budgets 32, 128, 512 and all training boards and prints signed jobs averaged together, pattern alone and shuffle alone. The third measures linear availability on legal comparisons, independently of pupil training. The game has 5,478 boards, 958 terminal. Checks include archive agreement on codes, terminal scores, optimal winning start, grouped splits and recovery of every old score. The original run's projections had rank nine throughout and maximum reconstruction discrepancy below $`4\cdot10^{-14}`$. Size, fact and control comparisons are post-score explorations.

## What every adequate record must teach

- `python v5/notebook/P5-C002/lessons.py` · [71–72](../../results/lesson_scope.md). Verify both old and new losses by constructing attaining messages and checking feasible prices by 90-digit decimal arithmetic. Across three service tables 1,455 tested prices on the three-edge branch pass. For the decade from $`10^{-20}`$ to $`10^{-21}`$ of threshold loss, the numerical exponents agree with 1, 4/3 and 2 within $`10^{-5}`$. The proof covers all sufficiently small improvements.
- `python v5/notebook/P5-C002/check_reader.py` · [73](../../results/lessons_in_use.md) and [75](../../results/adviser_agreement.md). Also requires `clarabel==0.11.1`. The [solver](record_reader.py) takes $`q,p,s,v,d`$ with $`p,s`$ ordered by request, file. It solves the primal cone program, converts the result to actual messages and scales them back if necessary to satisfy the budget. It adjusts the dual by independently bracketing the one-dimensional minimum on every pair and tests the universal reader against both the constructed record and other prices. Tested 12 school thresholds, 108 adviser cases and 180 varied assignment cases with up to 11 files, including missing request-file combinations and neutral files. Maximum width of the resulting floating-point brackets under $`2.8\cdot10^{-8}`$, maximum discrepancy from analytic or independent transport predictions under $`1.6\cdot10^{-8}`$ on 180 cases with those reference values. This is a numerical cross-check with ordinary rounding, without interval certification.
- `python v5/notebook/P5-C002/questioning.py` · [74](../../results/questioning.md). Integrate all 65,536 buy sets on a 16-cell grid for five strata counts. The additive variance bound is attained on this grid for 1, 2, 4 and 8 strata. For comparison, use equal budgets of 16, 64 and 256 observations across four response laws. Each estimate uses 12,000 seeded replications. The adaptive comparison uses a practical depth of about twice the log of the budget, different from the conservative theorem. At 64 observations on the inverted response, squared errors in frequency were .00384 for the unpriced sales count, .00013 for stratification, .00247 for the logged-fee correction and .00065 for adaptive questioning, maximum individual standard error .000050. Planned strata often win at these budgets. No general finite-sample dominance is asserted.

## Learning from routine purchases

- `python v5/notebook/P5-C002/routes.py` · [81–85](../../results/financed_learning.md). Check 324 log-odds fee gains by independent quadrature against the information identity. On networks with up to twelve route links, compare the analytic times to an integrated enumeration over subgraphs at four mixes including omission. On the family of routes with one extra direct comparison, also check the omission formula by rational arithmetic through length 16 and solve for the optimal stationary mix numerically through length 256. The [comparison](../../results/agreement_checks.md) includes uniform, block and determinant allocations. The exact adaptive benchmarks are proved in [the design argument](../../results/agreement_design.md).

## Actual judgments and outcomes

First run `python v5/notebook/P5-C002/m4_verify.py`. This needs only the Python standard library and the [aggregate witness](m4_witness.json), not access to any remote data. It independently verifies [86](../../results/forecast_bound.md) conditional on the reported counts and prices. It cannot check the provenance of those counts.

For the [M4 test](../../results/forecasts.md) from the original data, use Python 3.13, NumPy 2.2.5, SciPy 1.15.3, Requests 2.32.3 and Clarabel 0.11.1, plus a RAR-capable bsdtar (first run, libarchive 3.8.9). Set `M4_BSDTAR` to the program path if neither `bsdtar` nor the local `tar` command provides this. Use a disposable cache path outside Git for `CACHE`. The first program downloads the pinned forecasts and annual history and test CSVs from [Mcompetitions](https://github.com/Mcompetitions/M4-methods/tree/6c1067e5a57161249b17289a565178dc7a3fb3ca), verifies Git blob hashes and reads only data. The audit also uses the series metadata from that commit. Keep several hundred MB available.

```text
python v5/notebook/P5-C002/forecasts.py CACHE CACHE/table.npz
python v5/notebook/P5-C002/m4_transfer.py CACHE/table.npz
python v5/notebook/P5-C002/m4_audit.py CACHE
python v5/notebook/P5-C002/m4_radius.py CACHE
python v5/notebook/P5-C002/m4_export.py CACHE/table.npz
```

`m4_transfer.py` implements the four contrasts from `eeb08147` and the comparison policies. It computes full-record earnings with no random simulation of purchases. `m4_audit.py` checks the evaluation-law oracle, simple calibration and category slices. `m4_radius.py` explores stronger bounds, including optional price shrinkage. `m4_export.py` reconstructs the aggregate witness and compares it with the archived one. For a fresh file pass a second argument naming a nonexistent JSON path. Numerical prices can differ across solvers or precision settings. The calibration coefficients are rounded to integer scale $`10^{12}`$, with file dual prices rounded up and given 100 more scale units. The audit multipliers can be chosen on the held counts. They are used only for bounding, never to set the bids.

## Facts selected by many purposes · 87–89

Run `python v5/notebook/P5-C002/finite_records.py` and `python v5/notebook/P5-C002/pressure_check.py` with assertions enabled (NumPy, SciPy). The first checks [the fixed-fee reversal](../../results/narrow_fees.md), direct moments on eight small files, scalar calculations and bounds on the [48 numerical systems](../../results/record_tests.md). The search on single cycles includes its zero boundary. An initial local search could miss that boundary at length five. The seeds for the 48 cases occur in [the timing observations](timing.jsonl) before their output. Interpret them as examples. The second program was developed after seeing them. It proves [bounds on every nearly optimal system for the 16 largest fixed lists](../../results/record_bounds.md), including the tiny positive bonus value at zero fields. It shares the integer dual enumeration with the first, uses no numerical optimizer and checks the coefficient digest. Code and proofs are by the same model.

## Which verification pays · 90–92

Run `python v5/notebook/P5-C002/one_check.py` (NumPy, SciPy). Includes [verification pricing](../../results/anchor_market.md) and [finite trials](../../results/who_to_check.md). The original cases and qualitative predictions are logged at 18:58:59 UTC. Two explicit caps, a 200,000-adviser trial and a shortest-path reader make the stress and alternative comparisons more precise. A console-encoding failure was corrected before interpreting results. These checks condition on the stated report model. They do not numerically verify the large-network proof or establish a priority claim.

## Recurring facts and compound checks · 93–95

[The stationary proof](../../results/recurring_proof.md) is analytic. For [the collision example](../../results/joint_orders.md) run `python v5/notebook/P5-C002/joint_orders.py` (NumPy, SciPy). Compare exact discrete non-discovery at 12 cases to its Poisson mixture. At continuous time $`u`$ in units of twice the number of cases, the first cheap offers on a case have independent exponential times of rates $`p_j`$. Integrate the density of the maximum of all but one such time while the last remains missing. That gives the fraction first reaching all but one role with that role missing. The procedure checks the sum against the direct probability of at least $`r-1`$ distinct offers. For erasure after discovery, subtract the probability of exactly $`r-1`$ roles on this case and no completed case elsewhere. The cost integrals use floating-point quadrature. Large case counts in the table are inputs to the probabilities, with no need to simulate that many arrivals.

## Verifying one verdict · 96

Use `python v5/notebook/P5-C002/label_value.py CACHE` followed by `python v5/notebook/P5-C002/label_repair.py CACHE`, with `CACHE` a short directory outside the repository. The first downloads three pinned public data files if absent and verifies SHA-256 before use. NumPy suffices for the first script, SciPy is also needed for the scalar refit. The [design](label_plan.md) preceded the contrasts at `a6b378a7`. Data layout, counts and original paper were known. Both readers' update gains were checked against direct pricing of individual future items on three sampled panels per setting. The .60 fee, calibration and propagation controls are exploratory. The [results](../../results/label_transfer.md) use only aggregate values.


## Decision value after old checks · 97–99

[The arbitrary-file bound](../../results/later_decisions.md), [the visibility test](../../results/judging_judgments.md) and [the threshold for switches](../../results/switches.md) have analytic proofs. For the [finite price test](../../results/switch_prices.md) use `python v5/notebook/P5-C002/switches.py` with only the standard library. The script enumerates all switch subsets through 11 cases and all permutations, oriented paths and ordered samples of up to three signs through six cases. This caught an extra division by the bin width in the first collision sum. The corrected elementary checks pass, with integer arithmetic for the bound including outward rounding in each loss term. The displayed multi-million case results use the analytic moment sum, without allocating the case files. The exact integer is used in comparisons before decimal display.


## Choices and selection on goals · 100–103

Run `python v5/notebook/P5-C002/customers.py` with NumPy and SciPy. The [selection frontier](../../results/pressure_on_goals.md) is checked against linear programs with a variable for each profile, every starting direction and a relaxation testing all sign directions of the eigenvalue. The displayed optimum must hold both for this optimistic program and for the full matrix at a constructed feasible population. For 252 parameter rows at two through seven services, 232 were feasible. Feasibility agreed throughout and the largest eigenvalue discrepancy was below $`10^{-13}`$. Repeated rows are included where the formulas for test inputs coincide. Separate tests integrate the pair payoffs on seeded cases and maximize bundle demand without exchangeability constraints. The [general fee comparison](../../results/fee_pressure.md) is analytic.

For [the change in direction of selection](../../results/changing_stakes.md) run `python v5/notebook/P5-C002/bundles.py`. Only the standard library is needed. Exact rational recursion on individual purchases and signed convolution on the population contrast agree on both the probability of acquisition and joint net returns. The paper candidate uses a spread of .8 to keep all stakes strictly positive. Outputs also include .5 and the limiting case 1.


## Attainability and the value of a trained rule · 104–106

The [loss bound for a working theory](../../results/starting_ignorant.md), [price of teaching](../../results/price_of_model.md) and [decision-only reader](../../results/reading_choices.md) have analytic proofs. The finite comparison in [one bad name](../../results/one_bad_name.md) substitutes $`n=12,102,1002`$ with $`w=.8`$ into the stated closed forms. No random graph typicality is assumed for that stress test. See also [prior work on coded files](../../results/record_prior.md) and [the selection and inference comparisons](../../results/comparison_prior.md).


## Forecast choices and changes in use · 107–108

Use NumPy, Requests and the same RAR reader and cache conventions as in the earlier M4 study. From the repository root run each of the following, replacing `CACHE` with a directory outside Git. The download helper checks the pinned Git blob IDs before parsing each input. Only aggregate results are committed.

```text
python v5/notebook/P5-C002/quarters.py CACHE
python v5/notebook/P5-C002/quarter_transfer.py CACHE
python v5/notebook/P5-C002/move_prices.py CACHE
python v5/notebook/P5-C002/local_quotes.py CACHE
```

[Quarterly design](quarter_plan.md) frozen at `8d0b615d` · [Results](../../results/quarter_rule.md) · [Transfer design](move_plan.md) frozen at `dd4aa554` after seeing the quarterly comparisons · [Results](../../results/moving_prices.md). The first program fits all deterministic one-bit partitions using between-group variances, checks the full integrated pair earnings separately and calculates paired differences. The second enumerates the main training breakpoints using fractions, and varies the original four forecasts across all panels of size four. The third tests the unchanged state maps and separately fitted prices across four other series frequencies. The fourth aggregates the same 240 gains over cells by a different computation and checks the SHA-256 of their signed little-endian 64-bit integers rounded at $`10^8`$. This check caught an extra division by 16 in the first diagnostic implementation. After correction the rounded outputs agree. No design prediction was changed. The final two comparisons in the [transfer discussion](../../results/moving_prices.md) on shifting all prices and on pair-of-series estimates are exploratory.


## Every binary program · 109

[Worst programs for a fixed successor](../../results/any_bit.md) was derived after the forecast scores. Run `python v5/notebook/P5-C002/quarter_bound.py` with only the standard library and `python v5/notebook/P5-C002/quarter_clip.py` with NumPy. The first uses integer comparisons, fractions and outward rounding and prints the corner, coordinate and dyadic position in units of $`2^{-40}`$ of an approaching witness. The second uses a separate formulation at 90%. For the four pairs of printed bounding prices one billionth apart, the maximal old gain fractions fell on either side of .9.

To rebuild the counts, run `quarters.py CACHE PATH.npz` from the notebook directory or use its full relative path, then pass the same `PATH.npz` as a single argument to `quarter_bound.py` to check agreement with the tracked counts. A second argument naming a **new** JSON file exports the counts there. Each horizon has learning, calibration and test rows ordered by direction code from zero through fifteen. Each row contains the number of cases and the numbers of correct directions for the four methods then the six outsiders in design order. The fresh comparison against the original arrays passed.

## Cross-office referrals · 110–111

Run `python v5/notebook/P5-C002/referral.py` for exact finite checks, adding `--lp` for SciPy optimizations. The [program](referral.py) checks the [forecast inversion](../../results/referral_proof.md) at 1,872 rational laws and reliabilities, including null advice branches. It certifies [the comparison lengths](../../results/referral_design.md) with fractions for one hundred biases at six reliabilities. Of 66 finite LP cases, 34 satisfied the sufficient two-length certificate and all matched the computed optimum within $`10^{-7}`$. The other 32 include cases outside the theorem's large-size regime. The 42 LPs for one to seven biases were also solved over all subsets, directly evaluating flip parity, with the same agreement against the symmetric programs. Numerical agreement is a check on implementation. The exact inequalities establish optimality for the reported table.

## Current service or copying · 112–114

The same `referral.py` checks every deterministic partition of the two targets for 19 correlations, three priority weights and both priorities, 1,824 exact comparisons in total. It also verifies the masked solution of [Theorem 112](../../results/broker.md) against the conditional means of each recipient and each key's independence, at reliability .8. The two noise-model comparisons with known orientation check every flip size, giving .0172402117605 and .0174123986445. For [Proposition 114](../../results/copying.md) it checks all 256 deterministic pairs of one-bit state assignments for the pooling inequality and maximizes both the pooling bound and verified profits at five successor weights. The proof supplies the attaining broadcasts and the extension to arbitrary randomization. [Proposition 113](../../results/referral_learning.md) uses the analytical KL comparison.
