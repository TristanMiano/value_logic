# Reproducing P7-C012

[Cycle record](record.md) · [Research questions](proposal.md) · Codex (GPT-6), December 22, 2026 Pacific

## From the repository root on Windows

Use one PowerShell 7.4+ session with `python` on PATH and assertions enabled. The [teaching study](lesson/replay.md) records Python 3.13.14, NumPy 2.2.5, SciPy 1.15.3, pandas 2.3.3 and PyTorch 2.8.0+cpu. The sampled earnings study also used Numba 0.61.2. No GPU, saved networks or external datasets are needed.

Several scorers replace CSVs beside the scripts. This setup copies **only Python sources** to a fresh temporary directory, so a missing run cannot pass by reusing an archived table. Stay at the repository root. `Invoke-C012 duty/panel run --dir $s` runs `python -B "$r/duty/panel.py" run --dir $s`. Choose any section and follow its command order.

```powershell
$ErrorActionPreference = 'Stop'
$PSNativeCommandUseErrorActionPreference = $true
$env:PYTHONUTF8 = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
$env:OPENBLAS_NUM_THREADS = '1'
$env:NUMBA_NUM_THREADS = '2'
$src = (Resolve-Path -LiteralPath 'v7/notebook/P7-C012').Path
$s = Join-Path $env:TEMP ('c012-' + [guid]::NewGuid().ToString('N'))
$r = Join-Path $s 'copy'
Get-ChildItem -LiteralPath $src -Recurse -File -Filter '*.py' | ForEach-Object {
    $to = Join-Path $r ([IO.Path]::GetRelativePath($src, $_.FullName))
    [void][IO.Directory]::CreateDirectory([IO.Path]::GetDirectoryName($to))
    Copy-Item -LiteralPath $_.FullName -Destination $to
}
function Invoke-C012 {
    param([string]$Program)
    python -B "$r/$Program.py" @args
}
Write-Output $s
```

## Light, work, learning and evidence

[Duty and repair](duty/README.md) and [contracts](contracts/README.md) use distinct filenames under `$s`. Keep one complete set of `prices*.csv` parts there for `summary`. The two [review](duty/review/README.md) programs refit seen histories.

```powershell
Invoke-C012 duty/panel run --dir $s
Invoke-C012 duty/panel assemble --dir $s
Invoke-C012 duty/retain original --dir $s
Invoke-C012 duty/summary $s
Invoke-C012 duty/day study --dir $s
Invoke-C012 duty/day assemble --dir $s
Invoke-C012 duty/review/check "$r/duty/review"
Invoke-C012 duty/review/rehearsal "$r/duty/review"
Invoke-C012 contracts/score study --dir $s
Invoke-C012 contracts/score assemble --dir $s
```

[Relief](relief/README.md), [ledger](ledger/README.md), [surprise](surprise/README.md), [overlap](overlap/README.md) and [routes](routes/README.md) each generate their own records. `both` fits both linear and neural learners.

```powershell
Invoke-C012 relief/analysis run "$s/relief"
Invoke-C012 relief/analysis combine "$s/relief"
Invoke-C012 relief/orders
Invoke-C012 relief/risk
Invoke-C012 ledger/panels both "$s/ledger"
Invoke-C012 ledger/panels assemble "$s/ledger"
Invoke-C012 ledger/rangecheck
Invoke-C012 surprise/copies
Invoke-C012 surprise/grid
Invoke-C012 surprise/trials run "$s/surprise"
Invoke-C012 surprise/trials assemble "$s/surprise"
Invoke-C012 overlap/panel run "$s/overlap"
Invoke-C012 overlap/panel combine "$s/overlap"
Invoke-C012 overlap/choice
Invoke-C012 overlap/stencil
Invoke-C012 routes/tests run "$s/routes"
Invoke-C012 routes/tests combine "$s/routes"
Invoke-C012 routes/check/audit
Invoke-C012 routes/check/boundary
Invoke-C012 routes/fifth
Invoke-C012 routes/review/check
```

## Shared histories, authority and pledges

[Watch](watch/README.md) writes 32 pairs of NPZ and JSON files. [Office](office/README.md) and [assay](assay/README.md) need the same `watch4.npz` through `watch31.npz`. Blocks 0–3 served development. [Wagers](wager/README.md), [pledges](pledge/model.md) and [waivers](promise/README.md) run separately.

```powershell
Invoke-C012 watch/sail run "$s/watch"
Invoke-C012 watch/sail combine "$s/watch"
Invoke-C012 office/desk run "$s/watch"
Invoke-C012 office/desk combine "$s/watch"
Invoke-C012 office/inverse "$s/watch"
Invoke-C012 office/check/verify "$s/watch"
Invoke-C012 office/link "$s/watch"
Invoke-C012 assay/hull
Invoke-C012 assay/contrast/check
Invoke-C012 assay/hullcheck/exact
Invoke-C012 assay/experiment run "$s/watch"
Invoke-C012 assay/experiment combine "$s/watch"
Invoke-C012 assay/gauge run "$s/watch"
Invoke-C012 assay/gauge combine "$s/watch"
Invoke-C012 assay/check/audit "$s/watch"
Invoke-C012 assay/check/cancel
Invoke-C012 wager/check
Invoke-C012 pledge/check
Invoke-C012 promise/field --fresh
Invoke-C012 promise/audit
```

## Evolution, joint reports and teaching

[Joint reports](shocks/README.md) have a standalone check. [Lineages](lineage/README.md) and [teaching](lesson/README.md) feed the [separate review](replay/README.md). Preserve `lesson/local` for `--local`. Lesson ranges exclude their upper endpoint. The no-argument calls score the preceding runs. The substitute analysis also reads the renewal scores.

```powershell
Invoke-C012 shocks/exact
Invoke-C012 lineage/score "$r/lineage/tables"
Invoke-C012 lineage/verify "$r/lineage/tables"
Invoke-C012 lineage/sale "$r/lineage/sale"
Invoke-C012 lineage/check_pairs "$r/lineage/sale"
Invoke-C012 lineage/survey "$r/lineage/survey"
Invoke-C012 lineage/check_survey "$r/lineage/survey"
Invoke-C012 lesson/verify
Invoke-C012 lesson/orders
Invoke-C012 lesson/play 4 16 --output "$r/lesson/local/pilot"
Invoke-C012 lesson/play 7100 7164 --output "$r/lesson/local/fresh"
Invoke-C012 lesson/report
Invoke-C012 lesson/renew 8100 8164
Invoke-C012 lesson/renew
Invoke-C012 lesson/fork 9100 9164
Invoke-C012 lesson/fork
Invoke-C012 lesson/substitute 8100 8164
Invoke-C012 lesson/substitute
Invoke-C012 replay/examine --neural --local
Invoke-C012 replay/family --verify
```

For a shorter review against the archived tables alone run `python -B "$src/replay/examine.py"`. The optional neural refit is a separate implementation of one block. The family script also explores mutation and selection in a deterministic population.

## Memory, disclosure, reassignment and founders

[Almanac](almanac/README.md) redraws use the trial's `shifts*.npz`. [Sampled pay](almanac/sample/README.md) generates its own careers. To compare directly with the archive use `python -B "$src/almanac/sample/earned.py" --check`. [Disclosure](disclose/README.md) needs both `cash*.npz` and `update*.csv` for scoring. Keep the cash files for the tie check. The wider ports study runs independently. The [shift](shift/practice.md) and [founder](founders/README.md) pairs have distinct prefixes within their respective directories.

```powershell
Invoke-C012 almanac/trial run "$s/almanac"
Invoke-C012 almanac/trial score "$s/almanac"
Invoke-C012 almanac/redraw "$s/almanac"
Invoke-C012 almanac/middle/check
Invoke-C012 almanac/many/check
Invoke-C012 almanac/sample/verify
Invoke-C012 almanac/sample/earned --write
Invoke-C012 disclose/matching
Invoke-C012 disclose/rights
Invoke-C012 disclose/bounds
Invoke-C012 disclose/three
Invoke-C012 disclose/enquiry
Invoke-C012 disclose/appointments run "$s/disclose"
Invoke-C012 disclose/appointments score "$s/disclose"
Invoke-C012 disclose/ties "$s/disclose"
Invoke-C012 disclose/ports
Invoke-C012 shift/bounds
Invoke-C012 shift/test run "$s/shift"
Invoke-C012 shift/test score "$s/shift"
Invoke-C012 shift/mixed run "$s/shift"
Invoke-C012 shift/mixed score "$s/shift"
Invoke-C012 shift/purchase run "$s/shift"
Invoke-C012 shift/purchase score "$s/shift"
Invoke-C012 shift/three run "$s/shift"
Invoke-C012 shift/three score "$s/shift"
Invoke-C012 shift/standard run "$s/shift"
Invoke-C012 shift/standard score "$s/shift"
Invoke-C012 shift/paths
Invoke-C012 shocks/times
Invoke-C012 founders/study run "$s/founders"
Invoke-C012 founders/study score "$s/founders"
Invoke-C012 founders/meter run "$s/founders"
Invoke-C012 founders/meter score "$s/founders"
Invoke-C012 founders/audit
```

## Optional development examples and comparison

These entry points illustrate exploratory settings. The scored studies above import their other supporting modules directly.

```powershell
foreach ($demo in 'almanac/life','contracts/lots','contracts/news','duty/jobs',
    'duty/repair','founders/dial','ledger/challenges','ledger/neural','ledger/port',
    'lesson/ford','lineage/records','overlap/work','relief/harbor','relief/trials',
    'surprise/measure','watch/ports') {
    Invoke-C012 $demo
}
Invoke-C012 ledger/probe early
Invoke-C012 lineage/coast pilot
Invoke-C012 lineage/symptom pilot
Invoke-C012 almanac/sample/earned pilot
```

Compare each generated table under `$r` with its counterpart under `$src` by row key, numerical value and decision against the stated margin. For example, `Compare-Object (Get-Content "$src/duty/tables/day.csv") (Get-Content "$r/duty/tables/day.csv")` flags line differences. Inspect the first discrepant block before interpreting an aggregate. Numerical kernels, clipping and nearly tied choices can change exact output. Some checks deliberately stop on small differences. If splitting runs with `--blocks START STOP`, use disjoint stop-exclusive ranges covering the original defaults before assembly. Keep scratch until comparison is complete.

**AIM_BALANCE review · Codex (GPT-6), December 22, 2026 Pacific.** The commands preserve positive tests, failed margins and rival controls together. Rerunning these seeds, including `--fresh`, cannot supply independent confirmation.

**EXPLORATION_MODE review · Codex (GPT-6), December 22, 2026 Pacific.** Checked interfaces and dependencies against source. Development examples and exploratory follow-ups retain their original status. This maintenance guide adds no experimental run or research credit.
