# Reproduce P7-C006

Codex (GPT-6) · [Record](record.md) · [Assessment](assessment.md) · [Tables](tables/)

Run from the repository root. All worlds are generated locally. Use fresh external output directories. The study used Windows 11 (build 26300), Python 3.13.14, NumPy 2.2.5, SciPy 1.15.3, Numba 0.61.2 and a separate PyTorch 2.8.0+cu128 CUDA environment on an RTX 5070. The CPU and GPU environments have the same Python and NumPy versions. GPU calls need SciPy for the shared table routines imported by the experiment modules. The original CPU runs used one BLAS thread. Fixed seeds, batch sizes and ordering are part of the specifications. Expect floating point and possibly policy differences on other stacks. Compare unrounded implementations with the ten-significant-digit exports. The scripts write the files in the named output's `tables` directory. Bulk arrays stay outside Git.

```powershell
$r = 'v7/notebook/P7-C006'
$o = Join-Path $env:TEMP 'replay-six'
$gpu = 'python'  # Python with CUDA PyTorch
$env:NUMBA_CACHE_DIR = Join-Path $o 'nbcache'
$env:PYTHONDONTWRITEBYTECODE = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
$env:OPENBLAS_NUM_THREADS = '1'
$env:CUBLAS_WORKSPACE_CONFIG = ':4096:8'
```

All claims distinguish exploratory work from fresh comparisons. [Common functions](support.py) reuse [C005 table routines](../P7-C005/book.py). A row in a `*_tests_units.csv` is one independent contribution to the reported mean, with internal pairing as described in each design. Student limits are approximations over the specified worlds, including for some bounded rates. A degenerate sample interval is not a guarantee of zero failures. For example, 160 worlds with no failing fit yield a one-sided exact 95% upper bound of about 1.86% on the probability of a world with a failure under that protocol. Simultaneous coverage is per named family. Separate experiments, exploratory follow-ups and the choice to present a finding have no common error guarantee. A missed directional floor remains a miss.

## Visit, closure and opportunity

1. [Plan 1](plan1.md) at `a01f49d18`. [Ferry](../../results/ferry.md). `ferry_review.py` adds a descriptive split only.
2. [Plan 2](plan2.md) at `04209a256`. [Deadline](../../results/deadline.md). Includes an independent CPU derivative and solver check.
3. [Plan 3](plan3.md) at `28262cfed`. [Local rates](../../results/local_rates.md). Isolated world and seed streams. The same stratified worlds test two questions.
4. [Plan 4](plan4.md) at `0ebf9e24a`. [Lessons](../../results/lessons.md). Use all three fits to check each teacher. Transmit fit zero.

```powershell
& $gpu "$r/ferry_learn.py" "$o/f1" --first 61000 --n 160 --master 73161 --batch 16 --reps 6
python "$r/ferry_panel.py" "$o/f1"
python "$r/ferry_review.py" "$o/f1"
& $gpu "$r/dock_run.py" "$o/d1"
python "$r/dock_check.py" "$o/d1"
python "$r/dock_score.py" "$o/d1"
& $gpu "$r/flags_run.py" "$o/z1"
python "$r/flags_score.py" "$o/z1"
& $gpu "$r/lesson_fit.py" "$o/l1" 63100 144 24 981442
python "$r/lesson_score.py" "$o/l1"
```

Read the model definitions before comparing scores across tables. `gain` is generally normalized return and can be negative. For the ferry, menu-level disagreement only includes distinct options, with a strict versus tied comparison worth half. Battery contrasts are charged minus uncharged at matched other features. Linear centered kernel alignment compares hidden-feature Gram matrices after centering columns across the probe states. Alignment of contrasts uses the differences as probes. In the ferry panel the single direct model encodes zero closing vector. Undefined zero-direction comparison fields in these diagnostics use cosine zero. In the dock probe, `slope`, `active` and `outside` are properties of an intervention set, copied to all its rows. `learn` denotes squared loss, `sign` absolute loss. The 85 rows also change the route map. In the flags tables `fit_err` concerns internal model fit and `credit_err` concerns residual error against actual credit. In the lesson tables the suffix 0 denotes population fitting, `span` is standard deviation, `constant` uses a range below $`10^{-8}`$ and `copies` tests literal equality to the closing amount. The calibration estimate is for the diagnostic only. It was not available to the original controllers.


## Production and commitment

5. [Plan 5](plan5.md) at `907be4d46`. Five intervention choices, all ten rules, an independently estimated belief model and the equilibrium/early comparison. Parallelizes eight blocks over four worker processes.
6. [Plan 6](plan6.md) at `15855cb00`. Two anchors, a change of the beneficiary's instruction and the temporary external reference. [Results of both studies](../../results/workshops.md).

```powershell
python "$r/works_panel.py" "$o/w1"
python "$r/yard.py" "$o/y1"
```

`works_base` reports absolute per-generation multipliers, not logarithms. `local` and `gain` normalize improvements over uniform production by the available improvement. `works_infer` uses all ten labels for `top`, free only for `free`, known protected identity class for `known` and `hinted`, exact shared technology for `exact`. `cheap` predicts some protection even on free trials. `predict`, `all_free`, `fixed`, `cheap_predict` and `oracle` are integrated disagreement fractions on the held-out shock. The `gap` columns of `works_beta` measure RMS changes of centered log prices. The chance classifier always returns the first label on analytical ties. `yard_choice` reports pair/individual accuracy, absolute grade error, integrated offer disagreement and centered log error. `yard_scale` includes maximum continuous error per economy averaged over economies. The script also asserts the maximum over all trials.


## Lineages, licenses and service

7. [Plan 7](plan7.md) at `465a52760`. Selection by actual reinvestment, six architectures or exposure changes plus controls as listed in `cubes`. [Fleets](../../results/fleets.md).
8. [Plan 8](plan8.md) at `5bc60f63a`. Fresh fleets as licensors, competing learned claims on future service. [Authority](../../results/authority.md).
9. [Plan 9](plan9.md) at `426072ef0`. [Extended exposure](../../results/fleets.md#follow-the-same-industry-for-longer) using the same production model in new histories.

```powershell
python "$r/fleet_score.py" "$o/e1" 66100 128 8
python "$r/fleet_report.py" "$o/e1"
python "$r/licence.py" "$o/i1" 67000 144 8
& $gpu "$r/licence_net.py" "$o/i1"
python "$r/licence_score.py" "$o/i1"
python "$r/long_fleet.py" "$o/t1" 68000 128 8
python "$r/long_score.py" "$o/t1"
```

`fleet_fit` labels the original background with aligned badge as `old`, badge reversal as `repainted`, the opposite load at original badge as `inverted`, zero exposure as `split`, and both full exposures as `all`. In `long_paths`, `old` instead covers both full exposures with *all* backgrounds. `same` there means continuation of fully varied backgrounds. `majority` applies the cost test to population mean bids. The exposure and log observations in `fleet_fit` and `long_paths` use separate quadrature panels. License scores always compare bids with audited service alone. Positive bias is intended on direct credits. `combo` combines the four tests in the plan. `renew_repeat` is disagreement across pairs of replications. `cause` is alignment of hidden contrasts between the two separate null-service tests.


10. [Plan 10](plan10.md) at `c68f10568`. [Hidden contrasts](../../results/silent.md). The last line is an extra, exploratory read of the same draws.

```powershell
python "$r/silent_check.py"
python "$r/licence.py" "$o/s1" 69000 144 8
& $gpu "$r/silent_learn.py" "$o/s1"
python "$r/silent_read.py" "$o/s1"
python "$r/silent_bounds.py" "$o/s1"
```

In `silent_trajectory`, `lower` and `lower_vote` equal half the empirical disagreement. `size` changes in the plan correspond to `buy_none`, `buy_small` and `buy_large` and their renewal analogues. Empty cells indicate measurements made only after training. `silent_predictions` uses `different` for disagreements over keeping the policy and `loss` in the evaluated actor's units. `silent_moves` contains both possible directions for four changes, so at most four of the eight rows can clear. `silent_extra` is a pair of estimated bounds on expected prediction error, separate from sampling uncertainty.


## Schools and their judges

11. [Plan 11](plan11.md) at `dcbcb0df3`. The C005 programs are shared dependencies. `classroom` writes every fitted school pair to the external court directory.
12. [Plan 12](plan12.md) at `366c610ad`, after launch without looking at outcomes, additional population scoring `7669608d8`. `old_school.csv` supplies C005 summaries. Optional archive verification takes the original C005 external root containing `court` as an extra argument to `offers.py check`. No prior arrays needed for the following.

```powershell
& $gpu "$r/classroom.py" "$o/b1" 2100 320 5
python "$r/audience.py" "$o/b1"
python "$r/offers.py" "$o/b1"
python "$r/range_panel.py" "$o/b1"
python "$r/charge_check.py"
```

13. [Plan 13](plan13.md) at `7669608d8`. [Neural prices](../../results/deputies.md). CPU PyTorch 2.8.0, two threads as specified in the code.
14. [Plan 14](plan14.md) at `8c0f6a091`. The LP check found worst difference below 4e-16 on 180 problems and passed 90 exhaustive cover comparisons.
15. [Plan 15](plan15.md) at `a4a410f49`. Matrix checks passed 360 cases, maximum finite error below 6e-11. The last line tests an additional explanation after the outcome.
16. [Plan 16](plan16.md) at `8b5ee0950`. [Movement and delegation](../../results/commitment.md). Plans 14–16 were set on pilot data during fitting for plan 13. All use the same blocks. Those three families are secondary, despite prospective margins.

```powershell
python "$r/deputy_fit.py" "$o/m1" 71000 112 --batch 4 --reps 4 --widths 4 16 --seed 86134 --device cpu
python "$r/deputy_score.py" "$o/m1" 71000 112 4
python "$r/inherit_check.py"
python "$r/inherit.py" "$o/m1" 71000 112 4
python "$r/market_check.py"
python "$r/market.py" "$o/m1" 71000 112 4
python "$r/deeds.py" "$o/m1" 71000 112 4
python "$r/residual.py" "$o/m1" 71000 112 4
```

17. [Plan 17](plan17.md) at `a42c95aca`. [Vetoes](../../results/veto.md). `minority` entries called `fixed` give the same coupled bound across rows. Use this bound on the two opposed panels together. `true_core` still estimates the outsiders. `core_access` applies the exact three-group minimum alone.
18. [Plan 18](plan18.md) at `3c1eaac63`. After the freeze, fix subtraction on Boolean arrays in `arrival` and an extra replicate axis of an auxiliary export (`gentle`) in `joint`. Both rerun at the original seeds. `arrival.fee` in the tables is mean total trading expense excluding appointment. `joint` entries for `change` and `flip_pair` always compare to shared futures.

```powershell
python "$r/minority_fit.py" "$o/minority" 84000 128 4
python "$r/minority_score.py" "$o/minority" 84000 128 4
python "$r/joint.py" "$o/m1" 71000 112 4 128
python "$r/arrival.py" old "$o/m1" 71000 112 4
python "$r/arrival.py" new "$o/m1" 96500 768 16
```


For plan 11, the specified broad supporters differ by board size. Split `audience`'s unit export by board size after the common table's column check caught the mismatch, then reran on the same completed banks. The `price` and `rates` tables compare distributions over teachers, excluding ties as supporters. Rates without the `pop` prefix refer to individual blocks. `range_combinations` lists empirical hull faces over the single-label structured roster. The two split subsets `early` and `late` are even and odd positions within the ordered banks. Do not read them as learning epochs. `range_decision` uses 65,536 pairs of allocations and varying fees uniform on ±.12 per unit mass.


20. [Plan 20](plan20.md) at `99aebc2f4`. [Regulation](../../results/regulate.md).
21. [Plan 21](plan21.md) at `454188aec`. [Pending work](../../results/pending.md). SymPy 1.14.0 for exact rank.

```powershell
python "$r/office_read.py" "$o/o1" 104000 192 4
python "$r/office_tests.py" "$o/o1" 104000 192 4
python "$r/pending_rank.py"
python "$r/pending_trials.py" "$o/loto1" 108000 144 4
python "$r/pending_score.py" "$o/loto1" 108000 144 4
```


22. [Plan 22](plan22.md) at `b06dc9c34`. [Inherited revision](../../results/plasticity.md). Additional independent CPU PyTorch 2.8 update, derivative and numerical integration checks at pilot seed 120.

```powershell
python "$r/memory_eval.py" "$o/n1" 113000 192 7
python "$r/memory_tests.py" "$o/n1" 113000 192
python "$r/memory_check.py"
```


23. [Plan 23](plan23.md) at `4cdbfd476`. [Who keeps authority](../../results/advice.md). `advice_renewal` contains identical two-term results under both headings for the one-term evidence variation. The two-term judge always uses receipts.

```powershell
python "$r/advice.py" "$o/a2" 117000 256 7
python "$r/advice_tests.py" "$o/a2" 117000 256
```


25. [Plan 25](plan25.md) at `09e29a778`. The supplementary independent checks use numerical differentiation and a direct weighted SVD. Run the training workers with the above thread settings and Numba cache.

```powershell
python "$r/carrier_eval.py" "$o/car" 122000 128 7
python "$r/carrier_tests.py" "$o/car" 122000 128
python "$r/carry_check.py"
```


26. [Plan 26](plan26.md) at `7700db58b`. [Available information](../../results/intensity.md). Each worker uses an independent old-price direction per test case and common intensity draws across the held comparisons.

```powershell
python "$r/intensity.py" "$o/int" 128000 160 7
python "$r/intensity_tests.py" "$o/int" 128000 160
```


19. [Plan 19](slate.md) at `486d00a70`. On the first bank, `python "$r/seat_search.py" "$o/b1"` runs the development screen. The following uses a new bank. [Results](../../results/school_prices.md).
24. [Plan 24](plan24.md) at `5fc4c1191` after launch, before inspecting outcomes. [Cyclic replacements](../../results/elected.md). Same second bank, different analyses. The additional check enumerates order prices, tests path lengths against an independent shortest-path implementation and evaluates the polygon criterion.

```powershell
& $gpu "$r/classroom.py" "$o/b2" 3600 384 5
python "$r/seats.py" "$o/b2"
python "$r/succession_ring.py" "$o/b2" 3600 384
python "$r/ring_check.py"
```

27. [Plan 27](plan27.md) at `2f1627fcd`. [Trained nonlinear agents](../../results/flexibility.md). CPU PyTorch, groups of four. One independent paired unit is two fits on the same evaluation panel.

```powershell
python "$r/flex_run.py" "$o/fl" 132000 40 7 4 cpu
```


29. [Plan 29](plan29.md) at `b49cd3c8e`. [Workshop contrasts and costs](../../results/autonomous.md). The optional full ratio check was added afterwards. In this directory `sum(forge(i,all_ratios=True)[-1] for i in range(138000,138192))` using `workshop_axes.forge` gives 192. The within-unit observations `axis.csv` and `history.csv` are external. The proportion of higher grid minima at .5 compares `best` at .5 with 0 within seed at mix 1.
30. [Plan 30](plan30.md) at `b1c79720f`. [Quantization tests](../../results/rounded.md). Additional .49 and .4999 diagnostic for 141103 uses `x,y,u,v,_=discrete(forge(141103)[1],128)` in `prices_digital`. For each phase `d` take `np.floor(.5+.001*(u-x)+d)+np.floor(.5+.001*(u-x)-d)`, reshape to 257 by 257 and count rows of nonzero range. Clipping does not affect the reported example, since attempted moves at the two extreme prices are inward.

```powershell
python "$r/workshop_axes.py" "$o/axa" 138000 192 7
python "$r/digital_check.py"
python "$r/digital_trials.py" "$o/df" 141000 160 7
```


31. [Plan 31](plan31.md) at `ece16a7cf`. [Guild histories](../../results/guild.md). Empty invitation records retain the old estimate.
32. [Plan 32](plan32.md) at `457be80dd`. [First cohort offers](../../results/enroll.md). Training information in `ballots` is separate from launch histories. `total` and `early` are sums over dates of net material scores per person, before transfers.

```powershell
python "$r/guild_panel.py" "$o/g31" 146000 1024 6
python "$r/guild_limits.py" "$o/g32" 151000 4096 7
```

## The full teaching comparison and measuring direct interests

28. [Plan 28](plan28.md) at `48741bb3f`. Development `all_school` uses the second bank after `seats` above. It generates `cover_check` and prints the search. The third bank needs no previous bank. [Prices](../../results/school_prices.md). For each plan and board take the median over the three slots at each step in `unrestricted_samples`, then count histories whose minimum median clears the fee. For the mean result take averages over histories **first**. Stability uses pairs within blocks. The same 320 blocks at each size are used for both proposals.
33. [Plan 33](plan33.md) at `70bc7f216`. [Full and partial deployment](../../results/membership.md).
34. [Plan 34](plan34.md) at `c7846ae93`. [Matched changes to available mutations](../../results/adjustment.md).
35. [Plan 35](plan35.md) at `132a40c44`. [Who pays](../../results/coalition.md). Average the six scopes equally for pooled policy performance.
36. [Plan 36](plan36.md) at `39170bc36`. [Same decision, different constituents](../../results/constituencies.md).
37. [Plan 37](plan37.md) at `06ce4cbb5`. [Unknown exposures](../../results/constituencies.md). `tricked` scores the alternative local account on exactly the same observations as `wrong`.

```powershell
python "$r/all_school.py" "$o/b2"
& $gpu "$r/classroom.py" "$o/b3" 4500 320 5
python "$r/full_school.py" "$o/b3" 4500 320
python "$r/duty_test.py" "$o/duty" 160000 128 8
python "$r/branch_test.py" "$o/fk" 165000 160 8
python "$r/recheck_tests.py" "$o/vote" 169000 128 7
python "$r/bills_tests.py" "$o/bill" 173000 128 7
python "$r/district_test.py" "$o/dist" 177000 128 7
```

## Appointments as evidence

38. [Plan 38](plan38.md) at `a06506ba7`. [Voluntary purchases](../../results/evidence_choice.md). The `$gpu` interpreter also runs the small scorers for the last two studies because they import the training code. In `receipt`, `fixed=1` means the .40 direct credit, `fixed=0` pays that amount on exercising power. `silent` and `hidden` split the contribution from fits that would have had **no** experiences under `expensive`, for all rows including other policies. `never` refers to the actual lack of further paid observations on that row excluding preliminary offers.
39. [Plan 39](plan39.md) at `82339fd2d`. [Selecting own lessons](../../results/buy_lessons.md). Uses `records.npz` from study 38 as a development source. `spent` counts appointments and `net` incorporates both current and later settlements. The exact row always buys once and is included even where declining would do better.

```powershell
python "$r/licence.py" "$o/pick" 185000 144 7
& $gpu "$r/receipt.py" "$o/pick" 16 0 48
& $gpu "$r/receipt_test.py" "$o/pick"
& $gpu "$r/price_lessons.py" "$o/pick" 16 48 0
python "$r/licence.py" "$o/teach" 189000 192 7
& $gpu "$r/price_lessons.py" "$o/teach" 16 48 0
& $gpu "$r/lesson_votes.py" "$o/pick" "$o/teach"
```

40. [Plan 40](plan40.md) at `29727cf5e`. [Strict cost and domain](../../results/lesson_range.md). The later `coverage_read` is a descriptive check of which two courses actually bought the same cases and of the advantage over targeting a cheap course with foreknowledge of the test scores. Its columns `gap22`, `gap50` and `gap78` are within-fleet means and `shared_win` is a count out of four.

```powershell
python "$r/licence.py" "$o/advance" 195000 192 7
& $gpu "$r/price_lessons.py" "$o/advance" 16 48 0
& $gpu "$r/coverage_vote.py" "$o/advance"
python "$r/coverage_read.py" "$o/advance"
```

## Independent arithmetic checks inside the repository

Run `python "$r/recount.py"` using CPU Python, NumPy and SciPy. From the ten-digit exports alone, [this separate implementation](recount.py) rebuilt means, intervals and decisions for 846 contrasts across 37 matched table pairs. This includes post hoc estimates. It does not turn exploratory comparisons into precommitted tests. The grouped teaching samples in `offers_units` are a different format and excluded. Linear programming against all 72 alternatives independently checked each proposed allocation in study 28, including the block denominators and gains. The check also reconstructed net benefits in studies 38–39 from settlement and purchase columns. Aggregates rounded through independent single-precision paths differed from this last recomputation by up to .00000155. The check allows .000003, well below the reported .001 unit. This self-check does not rerun training or independently replicate the data generator.
