# Reproducing W2 cycle 1

Run from the checkout root with Python 3. This cycle used Python 3.13.14, NumPy 2.2.5, SciPy 1.15.3, SymPy 1.14.0 and openpyxl 3.1.5. Programs print results and use named seeds for sampled comparisons. Source data stay in local caches. Costs, simulations and modeled purchases are distinct from original measurements or participant decisions. The [result index](../../results/README.md#w2-grounded-truth-through-changes-of-judge-and-observable) and [assessment](assessment.md) explain which conditions each check tests.

## Mathematical and market checks

```powershell
$nb = 'v4/notebook/P4-R2-C001'
$checks = @(
  'changing_reports','paid_channels','paid_histories','newton_observables','work_language',
  'deadline_bounds','pell_records','grouped_work','grouped_orders','study_depth','study_disclosure',
  'frontier_selection','open_frontier','report_contracts','contrary_cases','contrary_changes',
  'recognition','optical_standards','inspection_cadence','sensor_cycles','cycle_purchases',
  'return_jobs','partial_return','action_words','transfer_work','private_baskets','stakeholder_cuts',
  'separate_priors','blind_standards','nonlinear_standards','built_standards','successive_rulers'
)
foreach ($check in $checks) {
  python "$nb/$check.py"
  if ($LASTEXITCODE -ne 0) { throw "Failed check $check" }
}
```

The optical script reconstructs printed metrology tables. Its [source note](../../results/R2_light_standard.md) gives the physical units and the correction to the transcribed primary table. Read the [study proof](study_proof.md), [change-of-state calculation](after_a_change.md) and [different-prior construction](different_priors.md) for the arguments behind their programs.

## Measured archives

These are PowerShell examples. A writable cache directory path works the same way on other platforms. The original files are downloaded on first use by the indicated entry point. Fetches validate the specified digests. Reusing a populated cache makes repeat runs independent of source availability.

```powershell
$nb = 'v4/notebook/P4-R2-C001'
$weather = Join-Path $env:TEMP 'vl_w2_crn'
$flat = Join-Path $env:TEMP 'vl_w2_flat'
$star = Join-Path $env:TEMP 'vl_w2_capella'
$ion = Join-Path $env:TEMP 'vl_w2_ion'

python "$nb/station_data.py" $weather
foreach ($check in 'station_analysis','station_audit','station_likelihood','weather_cadence','weather_returns') {
  python "$nb/$check.py" $weather
}
python "$nb/station_likelihood.py" $weather --power-replays 256
foreach ($check in 'human_labels','label_readers','code_handoffs','moving_exemplars') {
  python "$nb/$check.py" $flat
}
python "$nb/capella.py" $star
python "$nb/physical_transfer.py"
python "$nb/recoil_messages.py"
python "$nb/ion_words.py" $ion --fetch
python "$nb/ion_quotient.py" $ion
python "$nb/ion_license.py" $ion
python "$nb/classical_work.py" $ion
python "$nb/ion_benchmark.py" $ion --fetch
```

- [NOAA daily climate records](https://www.ncei.noaa.gov/pub/data/uscrn/products/daily01/) are pinned by [42 station digests](station_panel.txt) across six years. The default verifier uses this fixed panel. The optional selection switch reconstructs the original selection from past-year directory indexes.
- [Carr et al.'s Flatlanders archive](https://github.com/jwcarr/flatlanders/tree/00763703808f39031b66254345a9b46ca8a92a12) is pinned at revision `00763703808f39031b66254345a9b46ca8a92a12`. The loader verifies the content digest of 264 response tables.
- [Capella catalog replay](capella.py) pins the canonical rows, units and headers of four VizieR tables. The [physical transfer script](physical_transfer.py) checks the SHA-256 of the published orbital-recoil workbook before fitting the observations. It uses a separate temporary cache.
- [Ion experimental archive](https://github.com/pyGSTio/supplemental-info-arXiv-1605.07674/tree/fc939f90f7a2b32a20aec34f36465259f38837a3) is pinned at `fc939f90f7a2b32a20aec34f36465259f38837a3`. The two fetch commands verify the six dated GST files and the four benchmark data/compiler files by SHA-256. The compiler dictionary is parsed as data.

The [clock](timing.jsonl) is separate from compute runtimes. To recover the credited nanoseconds, run `python v4/notebook/clock.py v4/notebook/P4-R2-C001/timing.jsonl --sum`.
