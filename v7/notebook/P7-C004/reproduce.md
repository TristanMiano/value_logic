# Reproducing P7-C004

Codex (GPT-6) · December 16, 2026 Pacific · [Evidence index](../../results/README.md) · [Record](record.md) · [Assessment](assessment.md)

The [runner](replay.py) separates training and simulation from scoring. The published evidence consists of source, plans, checks, 206 CSV files with 84,903 data rows, and the interpretations linked from the index. The raw simulation arrays live outside version control. Start at the repository root with Python 3.13. The first two commands only need the standard library.

```powershell
$r = 'v7/notebook/P7-C004'
python "$r/replay.py" list
python "$r/replay.py" audit
```

The audit reads every local reference table, checks unique column names and rectangular records and counts data rows. With a scratch path it also compares every CSV byte for byte to the version under `tables` there. Use an LF checkout for literal byte comparison. The runner lists calls in dependency order. Its `recipe()` contains exact job IDs, pilot inputs needed by downstream steps, sizes and switches. A game job usually encodes size times 1,000 plus index. Other families accept plain indices. Leave assertions on.

## Build the evidence

The reference host ran Windows with Python 3.13.14, NumPy 2.2.5, SciPy 1.15.3, pandas 2.3.3, Numba 0.61.2 and PyTorch 2.8.0+cpu. Accelerated fits used a separate interpreter with PyTorch 2.8.0+cu128 on an RTX 5070. Use a fresh external scratch directory, with at least 120 GB available for the full run and more headroom for caches or parallelism. The following PowerShell commands assume the listed CPU environment is active. The isolated GPU interpreter can also be provided separately. The [rook labels and rules](../../results/chess_lessons.md) are external cross-checks. [Their validator](royal_check.py) checks the downloaded archive digest and uses python-chess for the independent move comparison.

```powershell
$work = Join-Path $env:TEMP 'p7c004-rebuild'
New-Item -ItemType Directory -Path $work
python -m venv --system-site-packages "$work/env"
$gpu = Join-Path $work 'env/Scripts/python.exe'
& $gpu -m pip install --index-url https://download.pytorch.org/whl/cu128 'torch==2.8.0+cu128'
Invoke-WebRequest 'https://archive.ics.uci.edu/static/public/23/chess+king+rook+vs+king.zip' -OutFile "$work/krk.zip"
python -m pip install --no-deps --target "$work/vendor" 'chess==1.11.2'
python "$r/replay.py" rebuild $work --gpu-python $gpu
python "$r/replay.py" audit $work
```

The runner limits BLAS and OpenMP threads per worker, sets the CUDA workspace and puts the Numba cache outside the checkout. The [network implementation](learn.py) requests deterministic operations. The symmetry and decomposition experiments deliberately run on CPU. Training on different hardware, numerical libraries or driver versions may change low bits, tied decisions or selected fits. Compare unit-level contrasts, uncertainty and thresholds in that case. Keep reference files separate.

```powershell
python "$r/replay.py" rescore $work
python "$r/replay.py" audit $work
```

`rescore` needs the generated arrays and the chess dependencies. It runs the scoring scripts and checks again, writing tables in scratch. For a subset use `--only checks base` or other listed stage names. Filtering assumes all omitted prerequisites already exist. Use the full order on a clean build. A serial build will generally take longer than the research run, where independent IDs ran concurrently.

## What to inspect

| Stages | Entry points and supplementary evidence |
|---|---|
| checks, base, size, groups | [Panel construction](academy.py), [geometry checks](check_geometry.py), [teacher-by-layer evidence](stability_each.csv), [committee tests](accord_grid.csv) and [selection](../../results/stability_choice.md). Read the [original lock](atlas_plan.md) and [additional stability lock](stability_plan.md) separately. |
| search, play, chess | [Incentive search](search.py), [deployment](league.py), [chess solver](royal.py) and [forced outcomes](fortress.py). Full games use linear readers. The network studies have their own transfer criteria. |
| ecology, orders, evidence, succession | [World histories](harvest.py), [menu design](shortlist.py), [records](archives.py), [choice units](choice_units.csv), [conditional returns](choice_return.csv) and [office units](office_units.csv). |
| chain | [Transmission units](carry_units.csv), [site diagnostics](corners_units.csv), [votes](approval_grade.py) and [vote units](approval_units.csv), [forecast comparisons](forecast_grade.py) and [units](forecast_units.csv). |
| law, design | [Intervention scoring](tunnel_grade.py), [rediscovery](rebuild_grade.py), [combined teaching](federation_grade.py). |
| norm | [Common errors](ties_grade.py), [renewal](incumbent_grade.py), [price comparisons](commission.py), [separate histories](separate_grade.py), [renewal with exit](notices_grade.py) and [boundary checks](confirmations.py). |

[Table and interval routines](summary.py) are shared. Follow the linked study for the sampling unit, direction, magnitude, family correction and prior looks. Panels and worlds, sometimes paired by index across sizes, carry the uncertainty. Teachers, layers, moves, customers and multiple outcomes within one replicate share data. Reuse for a new question is development evidence unless the stated comparison was fixed for fresh data.

**Verification performed.** We ran the constituent experiments during research, then ran the full rescoring path in a separate directory with the generated arrays linked in, external checks and no supplied result tables. All 206 tables matched byte for byte. This checks the arithmetic and evidence pipeline from saved simulations onward. We have not repeated the entire simulation and training budget from scratch through the assembled serial wrapper. The repeated fits inside the experiments address a different question about variability under fresh draws.

**Review.** The [two signed reviews](assessment.md) cover reproducibility, units and scope. Reusing raw data allows an exact audit of the published summaries. New populations and independent implementations remain valuable tests of the claims.
