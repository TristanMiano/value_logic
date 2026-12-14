# Reproducing P5-C005

Codex (GPT-6). Run from the checkout root without Python optimization. Tests of my derivations are self-checks. The external review concerned the preceding round.

## From the reviewer's examples to independent agents

```powershell
python v5/notebook/P5-C005/outside.py
python v5/notebook/P5-C005/links.py
python v5/notebook/P5-C005/triangles.py
python v5/notebook/P5-C005/tworeads.py
python v5/notebook/P5-C005/chain.py
python v5/notebook/P5-C005/prefix.py
```

Python 3.13 standard library. The first command accepts a local UCI Auto MPG ZIP as an optional argument and otherwise downloads it, checking the member digest. I used a local copy. All six scripts passed.

- [Outside examples](../../results/outside_examples.md). All 15 square partitions. Pinned later-car split and reviewer's fuel ceiling reproduced by a separate covariance calculation.
- [Free cuts](../../results/transfer_cuts.md) and [paid measurements](../../results/paid_links.md). The script searches actual adaptive branches in dimensions 2 through 4, both graph and general linear measurements. It checks ranks, translation orbits, the two optimal profits, the free cut and inequalities for pairs of cells, with exact arithmetic. There are 256 markets per model in dimension 2 and six per larger dimension. It tests the parallel-path formulas for 2–128 intermediates.
- [Two checks](../../results/two_checks_proof.md). Rational upper and lower certificates, 3,487 and 15,094 closing rectangles. At 90%, 95% and 98% of best net saving, the resulting intervals are [0.075144, 0.076279], [0.122230, 0.124112] and [0.178332, 0.181383], rounded outward.
- [Long chain](../../results/long_chain.md). Floating direct vote enumeration for lengths 4 through 100,000. For the shaded opponent in the worked scaling, at length 100 the one-, two- and three-visit gains are 0.016855, 0.076624 and 0.333120 against 0.356544 from the ready profile. These finite numbers describe one opponent. The asymptotic proof gives the guarantee.
- [Prefix threshold](../../results/prefix_parity.md). Check every input through 15 signs, all translations and 11 mixture weights through seven signs, 20,000 supporting lines and 2,000 nonuniform posterior inequalities. The first two checks are exact. The last two are floating stress tests.

## Specialization and the information in actual transactions

```powershell
python v5/notebook/P5-C005/specialize.py
python v5/notebook/P5-C005/probe.py
python v5/notebook/P5-C005/one_fuel.py
```

Passed using NumPy and SciPy. [Specialization](../../results/specialization.md) and [visit counts](../../results/probe_scale.md) have analytic proofs. The grid and binomial examples are floating computations. The grid checks profit, not the leakage of all near-optimal procedures. The observed payoff diagnostic was below .000003 at all 16 mixtures. The last command accepts the same optional UCI ZIP as `outside.py`, which I supplied. It imports C004's pinned data and mesh helpers. It checked 173 projection corners at each of two shifts, all relevant deeper-file prices below −.005 and the [exact one-bit minimax brackets](../../results/fuel_limit.md) at three profit floors.

## Measured shift patterns, modeled purchases

Environment for the numerical work here was Python 3.13.14, NumPy 2.2.5, SciPy 1.15.3, scikit-learn 1.6.1. The following commands accept the same optional local UCI Bike Sharing ZIP and otherwise use the public URL. I supplied a local ZIP. The [loader](bike_data.py) checks SHA-256 of the hourly member, validates day and total fields and applies the [specified exclusions](bike_design.md). H. Fanaee-T, [Bike Sharing, UCI](https://doi.org/10.24432/C5W894), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). New calendar contrasts, intraday selections, policy experiments and predictions.

```powershell
python v5/notebook/P5-C005/bike_data.py
python v5/notebook/P5-C005/bike_market.py
python v5/notebook/P5-C005/bike_freeze.py
python v5/notebook/P5-C005/bike_test.py
python v5/notebook/P5-C005/bike_proof.py
python v5/notebook/P5-C005/bike_cal.py
python v5/notebook/P5-C005/bike_beyond.py
```

The first three process 2011 only. [Predictions](bike_plan.md), [tables](bike_rules.json) and scoring functions frozen in [4cab13dd](https://github.com/TristanMiano/value_logic/commit/4cab13dd250fd1828ba5c04ce303787b6b65e432) before running the last four on the 2012 observations. All run with assertions enabled. The uncommitted period before the freeze included reading public descriptions and interpreting the 2011 outcomes. This is a within-project historical holdout.

[Main results](../../results/shifts.md) and [controls](../../results/shift_controls.md). All 36 earlier readings reproduced. The rational checker uses a separate formula, data reader and frozen tables shared. I corrected an outward bound transcribed from a rounded number (.02973999… was initially tested at .02974, now .02973). It certifies all 18 full-history guarantees, six short-history fee-fifth workday guarantees, eight upper opponents and the one-third workday comparison. The subsequent exact calculation checks [the beyond-calendar reversal](bike_beyond.py). Other numerical rows use floating calculations. Printout labeled `nan` for a .005 floor means infeasible. Forecast comparisons condition on the measured years. Simulation in [the calibration check](bike_cal.py) integrates out later visits and varies only the earlier visits.

## Archive interpretation

Run `python v5/notebook/P5-C005/interpreting.py` for the finite grouping comparison and rational power-series bounds on the price example. Six small maxima reproduced and the rate difference lies strictly inside (.00497271, .00497273). This supports [T276](../../results/interpretation_value.md) and [T279](../../results/cost_of_conventions.md). The [proof audit](../../results/archive_review.md) covers the asymptotic results and their predecessors separately.

## Naming by matching

```powershell
python v5/notebook/P5-C005/category_bounds.py
python v5/notebook/P5-C005/one_relation.py
python v5/notebook/P5-C005/known_fee.py
python v5/notebook/P5-C005/direct_fee.py
python v5/notebook/P5-C005/larger_cap.py
```

All passed. First script proves the positive ternary margin by eight rational subintervals. Second and third enclose the two tight-cap saddles within $`10^{-10}`$ by rational upper and lower bounds. Fourth checks the recorded-fee formulas by separate numerical integration of each type, including three other parameter choices. Fifth encloses the larger-cap one-observation value to $`2\cdot10^{-10}`$. For candidate values I used constrained optimization of conditional-mean gains over hidden label fractions and action probabilities in each cell and solved the stationary equations including the tangent in the fee proof. The enclosures test feasibility and the bounds directly and do not rely on successful optimization. Scope and assumptions in [the review](../../results/categories_review.md).

## Inferring purposes and population together

```powershell
python v5/notebook/P5-C005/single_offer.py
python v5/notebook/P5-C005/information_shape.py
```

Both passed. [Exact results and scale](../../results/test_review.md) include all determinant and grid counts. The first program certifies finite test designs by expansion of polynomial determinants in the unknown prior. It tests identification on data with merged atoms and compares the gross purchasing gains of other evidence sources. The inverse draws on the whole price law. The second integrates finite posterior laws, independently checks cubic moment expressions, and checks the exact inequality as well as equality along a binary family. It does not verify the continuous argument by itself.

## Endogenous learning, optimal timing and disclosure

```powershell
python v5/notebook/P5-C005/marker.py
python v5/notebook/P5-C005/marker_check.py
python v5/notebook/P5-C005/marker_finite.py
python v5/notebook/P5-C005/crossings.py
```

Requires NumPy and SciPy, plus Numba for the two long iterations. Tested with Numba 0.61.2. No random draws. [First plan](marker_plan.md), [timing follow-up](cross_plan.md) and [actuals, residual and truncation checks](../../results/review_crossover.md). Lifetime and direct earnings checks passed, as did the original decision runs and all 14 follow-up rows including the already known case. An initial lifetime comparison required a wider grid as detailed in the result. A display correction counts all post-action releases including those after the numerical stopping boundary. The unrestricted policy always sees those markers regardless of whether the grid computation has reached the boundary.

## Second opinions and behavioral transfer

[Plan frozen before judgments](votes_plan.md) and [outcomes](../../results/crowd_transfer.md). Supply a short cache path outside the repository. The programs fetch the two pinned numerical response files from [the authors' release](https://github.com/jcpeterson/cifar-10h/tree/389f22d9d300ec71a4c44735d46f550c94b957ab/data) when absent and verify SHA-256 in [vote_data.py](vote_data.py). No images or identifying records in this repository. Use NumPy, SciPy and SymPy.

```powershell
$cache = Join-Path $env:TEMP "vl5votes"
python v5/notebook/P5-C005/vote_bound.py
python v5/notebook/P5-C005/votes.py $cache
python v5/notebook/P5-C005/votes_checks.py $cache
python v5/notebook/P5-C005/vote_transfer.py $cache
```

All passed. The first certifies the polynomial bounds of [T306](../../results/disputed_opinion.md). Second runs both versions of the population after excluding attention checks. There is a typo in the raw column header relative to the public description. We check its spelling explicitly. We also check for one reference per item, no duplicate subject on one item, and exact agreement with all the released counts after the attention-score cutoff. Pilot votes are a partial Fisher–Yates shuffle starting at PCG64 seed 5005. The third program checks the ordered tuple calculations by enumeration on small panels, verifies the integrated payoff against a separate tangent calculation at 2,000 parameter pairs (maximum discrepancy $`2.23\times10^{-16}`$ or smaller) and tests seeds 5005–5516. Last computes binomial sums across independent visits to the measured population. No prices or downstream acts are claimed as actual observations.

## Transfer through paid and anonymous review

```powershell
python v5/notebook/P5-C005/source_switch.py
python v5/notebook/P5-C005/vote_depth.py
```

Passed. The first script tested [T311–314](../../results/switching_sources.md) against exact integration of optimal events and costs. A first attempted perturbation still had equal subset masses. The script checks distinctness explicitly for the reported example. The second uses [rational beta moments](../../results/deeper_review.md) of the posterior discrepancy after each binary review count. It checks zero regret before the proposed first break, the analytic factorial lower bound and the limiting cap, and enumerates short counterexamples. See [priority review](../../results/depth_review.md).


## Observing the same private plan repeatedly

```powershell
python v5/notebook/P5-C005/receipts.py
```

Passed with NumPy and SciPy. [T319–320](../../results/how_many_prices.md) use independent request draws on a frozen plan. The finite check enumerates all 64 response patterns and imposes moment equalities through degree $`k`$ directly. All 32 program pairs agreed to within $`10^{-7}`$ at the predicted observation count versus all six requests. Eight use three target labels. The [four clues](../../results/partial_access.md) also reproduce $`1/54,1/36,1/36`$ at one, two and six. Separate exact rational integration found 24 strictly different one and full thresholds in 100 small two-by-two fixtures. This is a test of cases, not an estimate of prevalence. The hinge identity and bound passed 11,400 rational tests after avoiding conversion to float at zero. The [strict examples](../../results/another_receipt.md) were checked by enumeration and exact arithmetic at sizes 2–10. The [quantitative two-receipt proof](../../results/two_prices.md) is analytic.


## Ordinary arrivals and unpriced repeats

```powershell
python v5/notebook/P5-C005/receipt_volume.py
python v5/notebook/P5-C005/receipt_bounds.py
python v5/notebook/P5-C005/receipt_moments.py
```

Passed. First tests the [T325 marginal identity](../../results/centered_requests.md) on exact finite laws of dimensions one through four, including ties for which discarding the boundary fails. It checks two generic directions on each fixture. Second reads [integer witnesses](receipt_bounds.json) and verifies [T326](../../results/eight_receipts.md) with the standard library, including 773, 87,032, 100 and 100 branch nodes for the four conditional minima. The exact forecast gain bound divided by binary variance exceeds 0.00697300 and the upper example gives less than 0.007545. Third checks T327 including polynomial inequalities and directed bounds for non-grid prices. First and third use SymPy.

Optional candidate generation uses NumPy, SciPy and Clarabel 0.11.1 (`python v5/notebook/P5-C005/receipt_fit.py`). Its last output line gives the JSON proposal. Checked that regenerating reproduced the stored integers here. Other software may change them. The generator maximizes a lower envelope over trial plans with second-order cone constraints bounding score squares. For the upper example it takes multipliers on the trial constraints as proposed mixture masses and adds a little slack. Local optimization proved unreliable for validating the envelope. The exact verifier discards all solver assertions about optimality.


## A public fact and freedom over private ends

```powershell
python v5/notebook/P5-C005/end_classes.py
python v5/notebook/P5-C005/fee_faces.py
```

Passed. Both use the rational clipping routine of [source_switch.py](source_switch.py), requiring NumPy for that import. The first verified [the inverse criterion](../../results/freedom_and_facts.md) on all 33,792 assignments in 12 fixtures with eight or twelve cases. A first comparison of diameter omitted one grade in the checking formula. After correcting the two-grade count, it verified the maximizers in the homogeneous examples. [The larger counts](../../results/counting_ends.md) use exact integers, displaying base-two logarithms to avoid underflow. The second tested the [fee intervention](../../results/raising_prices.md) on the worked example, then compared [the tree criterion](../../results/fee_test.md) with the projection test for 176 fee and probability configurations.

## Matched 2012 ceilings and label designs

```powershell
python v5/notebook/P5-C005/bike_oracle.py $bikeZip
python v5/notebook/P5-C005/tag_audit.py
```

Set `$bikeZip` to the local UCI Bike Sharing ZIP described above. Both passed. [The matched ceilings](../../results/reading_ceiling.md) use standard library arithmetic on stored rational proposals, checks of feasibility and two inequalities per comparison. The largest gap was below $`3\cdot10^{-10}`$ of variance. The additional fixed-reader attack closes the low-floor gap within $`4\cdot10^{-9}`$. Optional `--fit` regenerates proposals with NumPy and SciPy. Near-empty cells made a direct root search unreliable. The search uses an additional optimization step for the casual evening share with five bins. No optimizer convergence is needed by the checker. The label tests and scope are in [T344](../../results/tag_small.md). Rational checks on the finite designs, floating printout for the hundred-question entropy formula. [T334](../../results/billing_bit.md) is analytic.

## Access rights and the cost of checking the transfer itself

```powershell
python v5/notebook/P5-C005/fee_audit.py
python v5/notebook/P5-C005/reference_cost.py $cache
```

Both passed. [Fee comparison](../../results/fee_recorder.md). Enumerated all cost cells for 600 rational markets with disjoint fee bands and checked the exact four squared gains including the private-signal and known-regime controls. Finite upper budgets are integer counts. Entropy rates displayed numerically. [Reference audit](../../results/reference_audit.md). The second command uses the judgment cache described above. Verified population ranges by counting all ordered pairs with rational weights. Exact inequalities for both plans, binomial tails by integer sums, log bounds from the odd atanh series with a geometric remainder. Policy checks use vertex laws and the T306 payoff formula. These are mathematical power and cost claims, without a newly collected sample. Reran `vote_transfer.py`, `marker_finite.py` and `end_classes.py` with the final display changes. All passed, including wider grids for the finite comparison.

## What two good matching services force each school to retain

```powershell
python v5/notebook/P5-C005/schools_check.py
python v5/notebook/P5-C005/visits.py
```

Both passed. Rational chord, corner, entropy and endpoint enclosures for [T350](../../results/balanced_schools.md) and [T351](../../results/school_reader.md), importing the previous interval checker. The initial helper required log arguments at most six. Used a factor of two to put the largest reciprocal inside its domain. Exact enumeration of the limiting ordinary decisions in [T352](../../results/school_visit.md) at all twelve fee cells, checking the band identity for one through seven encounters. Neither code tests convergence at finite file sizes.

## Goal counts, actual rosters and the redesigned direct competitor

```powershell
python v5/notebook/P5-C005/school_goals.py
python v5/notebook/P5-C005/rosters.py
```

Both passed on replay. The [goal calculation](../../results/school_goals.md) enumerates every permutation profile for 2, 4 and 6 contexts, checks the two disagreement diameters and encloses the compromise for incompatible primary grades between .83576 and .9035. The [finite certificate](../../results/balanced_rosters.md) checks the entropy allowance, exact hypergeometric probability and sufficient saving, the lower bounds on both finite performance standards, and the gap between primary and secondary grades. It verifies an existence argument without generating the giant public book. The [direct comparison](../../results/no_verifier.md) uses the same log enclosures to check constants in the successive population and low-rate limits. The scripts import the school geometry checks. Analytic arguments, including all limit passages, require mathematical review.

The [proof audit](review.md) also made the common-null case of [T302](../../results/funded_facts.md) explicit. The base loss must have curvature in that very direction. No numerical change.
