# Reproduce the C010 checks

P7-C010 · Codex (GPT-6) · [Record](record.md)

Use the repository root, import paths as in this checkout and a **new** short output location outside Git. Some scripts resume existing batches. An older output location can silently reuse an earlier cohort. Retain generated weights there through the last step that reads them. Check failures before continuing. We used Windows, Python 3.13.14, NumPy 2.2.5, SciPy 1.15.3, pandas 2.3.3, SymPy 1.14.0 and PyTorch 2.8.0+cu128 on an RTX 5070. Numerical details of training, selected decisions close to a threshold and timings may vary across platforms. The tables store rounded numbers. Compare unrounded trajectories before diagnosing a discrepancy. Repetitions using the same seeds are checks, not independent observations.

## Private prices, audits and hearings

Illustrative PowerShell. Replace `python` by the interpreter containing the dependencies. These programs reuse the [C005 block conventions](../P7-C005/book.py) through the [helper](base.py). Output CSV filenames are the corresponding ones in [tables](tables). Files ending in `_units.csv` normally contain one observation per inference block, often one paired average or difference across matched streams. The ranges are simultaneous within their stated family. No whole-round error control or random sample of real institutions is implied.

```powershell
$r = 'v7/notebook/P7-C010'
$o = Join-Path $env:TEMP ('vl10-' + [guid]::NewGuid().ToString('N').Substring(0,6))
$env:PYTHONUTF8='1'
$env:PYTHONDONTWRITEBYTECODE='1'
$env:OMP_NUM_THREADS='1'
$env:OPENBLAS_NUM_THREADS='1'
$env:MKL_NUM_THREADS='1'
$env:CUBLAS_WORKSPACE_CONFIG=':4096:8'
python "$r/cross.py" "$o/cross"
python "$r/cross_grade.py" "$o/cross"
python "$r/lamps.py" "$o/lamps"
python "$r/fleet.py" "$o/fleet"
python "$r/fleet_score.py" "$o/fleet"
python "$r/trial.py" "$o/trial"
python "$r/trial_score.py" "$o/trial"
python "$r/fresh_archive.py" "$o/arc"
python "$r/archive_score.py" "$o/trial" "$o/arc"
python "$r/bench_exact.py" "$o/bench"
python "$r/bench_jobs.py" "$o/bench"
python "$r/bench_live.py" "$o/bench"
python "$r/bench_live.py" "$o/bench" --independent
python "$r/bench_bounds.py" "$o/bench"
python "$r/chamber.py" "$o/bench"
python "$r/appeal_buyers.py" "$o/appeal"
python "$r/appeal.py" "$o/appeal"
```

Additional development probes include `pilot.py`, `lessons.py "$o/fleet"`, `buyer.py "$o/fleet"`, `weather.py`, `archive.py "$o/trial"` and `bench_fit.py`. These are seen data. The final weather pilot uses the all-weather covariance. The earlier neutral-only variant uses `full=False` in `features`.

**Local chronology.** Forecast commits precede the fresh comparisons in branch history. Use the recorded hashes on that branch, or follow the preserved plans if merged by squash.

| Plan | Commit | Results |
|---|---|---|
| [Private control](gates_plan.md) and [new lamps](remap_plan.md) | c4224221d and ba6c9bde8 | [Substitution](substitutes.md) |
| [Port](helm_plan.md) | 2fa27bd04 | [Pilot and copy](helm.md) |
| [Evidence](trial_plan.md) | 273fd0aef | [Voluntary correction](audit.md) |
| [Archive](archive_plan.md) | c7865aff4 | [Three corrections](revision.md) |
| [Hearing](bench_plan.md) | da7db15e9 | [Court](bench.md) and [proof](bench_law.md) |
| [Appeal](appeal_plan.md) | 667ec34f9 | [Authority](appeals.md) |

### Other self-contained investigations

- [Four possible ports](review/README.md) with [continuous comparison](review/projection.md). Run `python "$r/review/decision.py"` and `python "$r/review/projection.py"`.
- [Relay teachers](wild/README.md) and [stability certificate](wild/real.md). Follow the local directions plus `python "$r/wild/real.py"`.
- [Formation and renewal](traces/README.md), including the [selective counter](traces/information.md). Follow its local directions for all seven scripts.



## Teaching and judging in Hex

[Main comparison](hex/teachers.md) · [Actions and successors](hex/ties.md) · [Payment interventions](hex/payment.md) · [Later tests](hex/response.md) · [Same record](hex/payer.md) · [Independent economic check](hex/check/README.md).

Use the same variables as above, with Numba 0.61.2. Allow at least 20 GB scratch, extra space for parallel jobs and a CUDA PyTorch installation for comparable throughput. Run from the checkout root. Use a fresh output path, as generation, measurement and portfolio aggregation may reuse existing data. Stop on any nonzero exit status. The final numbers appear under `$b/tables`, compare to [stored CSVs](hex/tables/). The final integer in each generation command is the worker count. Lower it on smaller machines. Teacher training updates all independent networks in a batch without shared gradients. Keys in the commands are half-open ranges. Zero through five are development only. Later generating the unseen positions does not fit the old teachers again. The programs use shared split logic. The [physical overlap test](hex/splits.py) includes discovery, practice and both pupil archives.

```powershell
$h = "$r/hex"
$b = "$o/boards"
$env:NUMBA_CACHE_DIR = "$o/nbcache"
python "$h/verify.py"
python "$h/reflection.py"
python "$h/generate.py" $b train,pupil,test,bigger,scattered 0 6 1
python "$h/generate.py" $b train,pupil,test,bigger,scattered 100 164 9
python "$h/teach.py" $b 100 164
python "$h/watch.py" $b test,bigger,scattered 100 164
python "$h/balance.py" $b
python "$h/generate.py" $b new 100 164 9
python "$h/checkschools.py" $b new
python "$h/cut.py" $b
python "$h/signals.py" $b
python "$h/fragility.py" $b test,bigger,scattered
python "$h/fragility.py" $b new
python "$h/generate.py" $b train,pupil,test,bigger 200 264 8
python "$h/objective.py" $b 200 264
python "$h/readout.py" $b 200 264
python "$h/readreport.py" $b
python "$h/rescue.py" $b
python "$h/rights.py" $b pupil,test,bigger,new 100 164
python "$h/offices.py" $b test,bigger,new 100 164
python "$h/market.py" $b test,bigger
python "$h/market.py" $b new
python "$h/blind.py" $b
python "$h/blind.py" $b new
python "$h/vote.py" $b
python "$h/check/sensitivity.py" $b
python "$h/generate.py" $b train,pupil,test,bigger 300 364 9
python "$h/close.py" $b 300 364 24,112
python "$h/joinreport.py" $b
python "$h/generate.py" $b train,pupil,test 400 464 9
python "$h/noise.py" $b 400 464
python "$h/nreport.py" $b
python "$h/generate.py" $b train,pupil,test,bigger 500 564 9
python "$h/oneprice.py" $b 500 564
python "$h/onetest.py" $b
python "$h/splits.py" $b
```

**Evidence history.** The position laws, teacher architecture and curricula preceded first-cohort generation (`684601d26`). Quantitative forecasts predate inspection of fresh fits (`f0713cc65`), with training running. Before any first-cohort results, development runs suggested the fair-coin adjustments and exposed two generator precision issues, corrected before generating any of the 320 research pairs. The matched payment experiments were fixed before fitting the second cohort (`604a298da`). The 25 by 25 positions had been generated but not examined when their transfer and admission tests were frozen (`14d030bd9`), along with the third cohort design. The noise interventions (`98174ad53`) and identical-price controls (`c885df920`) preceded generation and training in their respective cohorts. Control scripts that summarize unrounded outputs may come later. Exploratory stratification, calibration, response, threshold and sensitivity analyses use already observed data. A dimension issue in the first additional subset calculation was corrected before reading its conditional results. Some strata have no opportunity for improvement and are reported separately. Firmware, GPU and library changes can affect fitted values close to a threshold. Exact finite identities are different checks.

**Further evidence.** [The independent pressure certificates](forms/README.md) use `python "$r/forms/proof.py"` and `python "$r/forms/archive.py" $b`. The [exact game pairs](curves/README.md) use `python "$r/curves/check.py"`. Follow [the study-specific instructions](curves/study/details.md) with scikit-learn 1.6.1 for the [transfer and challenge](curves/study/README.md). Its prospective design was fixed in `590f835f0`. The later response to the reversal and the small contrasting board are exploratory.



### Who asks for which evidence?

The [active experiment](curves/choice/README.md) followed a freeze at `f815e83d4`. Run `market.py`, `review.py` and `replacement.py` as described in that directory. The joint-law substitution example came after the initial results. The [old lessons market](inherit/README.md) has separate CPU instructions and compact checks for the first hiring and revival study (`451db82f9`) and the one-test and bonus challenges (`e0932416d`).

## Private succession and price calibration

Use the environment above. The first run takes several minutes on our GPU and the second training run roughly five. Compare outputs to [the office tables](office/tables). Keep the two scratch locations separate.

```powershell
python "$r/office/rational.py"
python "$r/office/contracts.py" "$o/off"
python "$r/office/rebook.py" "$o/off"
python "$r/office/repair.py" "$o/fix"
python "$r/office/scope.py" "$o/fix"
```

- `648454f9f` froze [26 predictions](office/test.md) before keys 71100–71291, following keys 0–47. `contracts.py` with an additional `read` argument reads saved raw offer arrays only. The invoice and reversal comparisons use seen data and motivate the prospective correction study. Initial attempts to run the price pilot stopped at an argument collision. It was corrected before the freeze.
- `b4307e6cc` froze the [correction design](office/repair.md) and 29 predictions before keys 73500–73691. `repair.py` takes the same optional `read` argument for saved individual measures. `scope.py` additionally splits the observed results by the demanding test. The subgroup criteria are exploratory. In the tables, `single` personal lessons also label direct evaluation, `joint_rate` evaluates grants alone and `full` in the results is the strict conjunction. A zero in an incidence column need not imply a zero premium.
- A separate internal check by Codex (GPT-6) reconstructed the 26 contrasts from raw offers and the 29 from individual measures. It also challenged the pointwise interpretation with arithmetic shortcuts. This is a check on analysis, not an independent repetition of training.



## Separating rights and choosing a sequence of lessons

```powershell
python "$r/rights/study.py" "$o/split"
python "$r/rights/follow.py" "$o/split" "$o/split"
python "$r/rotation/check.py" "$o/rotation"
python "$r/turn/experiment.py" "$o/loop"
```

[Authority](rights/tables) and [neural sequence](turn/tables) CSVs are under `tables` in their respective output directories. The [exact controls](rotation) go directly into `rotation`. Expect several minutes each for the two main neural studies. An extra `read` argument to `study.py` or `experiment.py` rebuilds tables from the saved individual summaries. No notebooks need to be executed and no credentials are required.

- `862c83a22` fixed [31 margins](rights/test.md) before new keys 76400–76591. Corrected a float mask in combining two pilot rates before the freeze. `follow.py` reruns seven selected conditions on the same 192 histories, verifies both main authority events for each buyer, and adds the exploratory null, negative-script and settlement comparisons.
- The [exact rotation](rotation/README.md) study came from a challenge to the one-question calibration story. Separate internal review by Codex (GPT-6) reran all three tables and independently checked the planner and discount bounds. It also proposed the extension to [positive fee floors](rotation/floor.md).
- `21e4b5f3d` fixed [33 bounds](turn/test.md) before keys 78400–78655. Earlier keys 0–47 only. `loop_units.csv` holds 128 independent pairs, single binary indicators in separate even/odd fields and pair means for other tests. `loop.csv` contains exploratory measures too. `agreement` there is an upper bound on **disagreement**. `price_diff` gives the paired absolute difference in final service price on the forward four-step-per-edge course. `same` fixes the original quote exactly, `real` uses the original learned quote. Every real and common-quote replay in the sample met the rank condition. No plan loss here comes from the infeasibility flag. Independent checks of the policy evaluation and timing alternatives include the redundancy of the delayed .08 criterion.


## Public questions, private owners

Use the same environment, with one script per fresh process. Output folders here are independent. The first, sixth and thirteenth commands need only the Python standard library. Runs involving training take longer. With the same machine and installation the decision checks are deterministic.

```powershell
python "$r/academy/verify.py" "$o/algebra"
python "$r/academy/market.py" "$o/school" 256
python "$r/academy/challenge.py" "$o/school"
python "$r/academy/sponsor.py" "$o/sales"
python "$r/academy/alternatives.py" "$o/sales"
python "$r/academy/prove.py"
python "$r/academy/classes.py" "$o/seats"
python "$r/academy/construct.py" "$o/seats"
python "$r/academy/prove.py" "$o/seats/tables"
python "$r/academy/receipt.py" "$o/control"
python "$r/academy/grader.py" "$o/control"
python "$r/academy/placebo.py" "$o/control"
python "$r/academy/signs.py"
```

Compare the resulting `tables` to [the compact copies](academy/tables). The ninth command is also a standard-library check. `market.py`, `sponsor.py` and `classes.py` accept `score` after the listed arguments for rescoring the existing bank instead of retraining. The checks with no input arguments use committed tables. `alternatives.py` reads the displayed rounded sales coefficients. The owner experiments take the committed pair plans as *fixed instruments*. If regenerating a bank in a different environment, the exact claims concern the original bits only. For new optimization runs check the support, residuals, welfare and observed prices. Multiple maximizing schedules can exist and tiny menu changes can matter. `prove.py` reconstructs rational prices from the saved binary64 numbers without retraining, an optimizer or third-party packages.

- `11701dc15` froze [23 comparisons](academy/test.md) before 83200–83455. Only the math display command for the sign function was subsequently changed for Markdown portability. `public.py` has since gained an optional old service duty defaulting to zero. `challenge.py` checks distances after refusal and how much can be attributed to task identity. Tie-sensitive signs, additional thresholds and same-side exchanges are development evidence.
- `261139cd6` froze [12 comparisons](academy/grant.md) before 86200–86711. The first scoring attempt stopped before any results from a dimensional mismatch, 512 offsets with 256 first markets. Rescored the unchanged bank using exactly the 256 intended even keys. `alternatives.py` follows up on the same cases with analytic price quantization and other private values. `coarse` in `offers.csv` means 64 questions with 14 price steps, `learn64_grant` uses 7. `many` and `fine` use 512 questions at 7 and 14 steps. `discount` is on the same clients.
- `81cd81220` froze [12 comparisons](academy/pledge.md) before 88500–89267. On one sign-constrained classroom the simplex solver was inconclusive, even though the blank made the program feasible. Added an interior-method fallback with the same constraints and rescored the same bank before reading results. `construct.py` then searched these *seen* examples for rational certificates. The exceptional nine-question plan and a separate algebraic verification came from an internal check by Codex (GPT-6). `precise.csv` holds exact binary64 coefficients for the proofs. `rooms.csv` contains the same numbers rounded like other tables.
- `9a78193f3` froze [14 tests](academy/matching.md) before owner keys 92000–92191. `a61b8e5f6` froze [11 more](academy/grade.md) before 93800–93927. An original bonus of one is the paid history, zero is former work income in `replacement.csv`. In that file grade one gives the quarter-mark bonus, zero only cash, and n equal to −1 marks the initial network. `placebo.py` reuses the second set to vary financial authority in response to a reviewer counterexample. The same initial authority events reproduced. Scripts labeled `paid` and `both` here refer to model-implied choices at the stated fees. No actual people or payments were involved.

**Review.** Reproduction is conditional on the specified tasks, script and learner distributions. I included adverse decisions and the numerical repairs next to their checks. Rerunning these observations would not make any of them fresh. [Review and open questions](assessment.md)


## Personal price and joint preservation

```powershell
python "$r/academy/range_test.py" "$o/precision"
python "$r/academy/contexts.py" "$o/precision"
python "$r/academy/fees.py" "$o/precision"
python "$r/academy/share.py"
python "$r/academy/dissent.py"
```

`ffdf359da` froze the seven [price tests](academy/range.md) before 95600–95727. The second and third scripts rerun the same neural buyers and fixed classroom draws. The first four columns through history and context distinguish which cases are being fit in [contexts.csv](academy/tables/contexts.csv). In [fees.csv](academy/tables/fees.csv) `error` compares to the assigned grade only after full feedback. The two final programs use only the Python standard library and committed coefficients. They print exact-check summaries including rounded values. [Sharing](academy/share.md) was selected from the seen rooms using numerical optimization. [Dissent](academy/dissent.md) uses the existing certificates. To duplicate the separate numerical audit, take rows 0, 7, 14 and so on of `lotteries.csv`, calculate the same w and bid vectors x,y, and minimize the sum of transport masses on entries with negative bid product. Use nonnegative variables, row and column sums w and total mass-weighted product equal to the product of the two original bids.

**Review.** [Both signed reviews](assessment.md#signed-reviews) apply. Repeating these analyses checks the design-specific calculations. The additional rational-menu witness, context slices, price losses and dissent rates followed the original observations and should remain labeled as such.
