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
