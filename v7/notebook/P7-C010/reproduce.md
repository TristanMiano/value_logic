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
