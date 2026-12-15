# Reproducing the review experiment

**P6-C001 · Codex (GPT-6)** · [Design and file fingerprints](market_freeze.md) · [Results](../../results/market.md)

The reference run used Python 3.13.14, NumPy 2.2.5, SciPy 1.15.3 and PyTorch 2.8.0+cpu on Windows. Use a separate local output folder. The full run writes per-seed statistics and small packs of weights. Only the [recorded table](market.csv) and reproduction code belong in the repository. The weights can be regenerated. No data download or game checkout is needed.

From this directory with single-threaded BLAS, e.g. in PowerShell,

```powershell
$env:OMP_NUM_THREADS='1'
$env:MKL_NUM_THREADS='1'
$env:OPENBLAS_NUM_THREADS='1'
$out=Join-Path $env:TEMP 'review-reproduction'
python market_tests.py
python market_summary.py
python market_run.py --out $out
python market_summary.py "$out/market.csv"
python market_audit.py $out
```

`market_run.py --replay --out FOLDER` re-evaluates saved fits. The CSV contains 384 rows, 64 per training condition, with blanks where an assay is inapplicable. Use the default argument order and batch size to reproduce a full run. The default CPU path ran without a restart. The LF table SHA-256 was `d6cd8dd6f513391b22bbb407beb3188be859a8213459336982cce1eb25ca969e`. Downstream comparisons should allow floating-point and optimizer variation across hardware or versions. `market_summary.py` prints means with descriptive two-sided 95% Student intervals across training seeds and the exact joint-count interval. The scalar review condition alone is primary.

### Reading the table

- `review`, `pair` and `duplicate` denote respectively the scalar, distinct and repeated clients. `direct` prices the unreviewed action, `gross` the opportunity after seeing the signal, and `policy` imitates the buy decision.
- `rms` is withheld quote RMS error. `old_regret` converts clipped quote squared error to lost reward under uniform fees. `job` and `mirror_job` are average reward lost by choosing via the assigned single activation bit for a uniformly selected report. The direct learner uses its unconditional decision. `baseline` evaluates assigned unreviewed actions. `ordinary_` indicates fresh in-support cases. `inside` and `cap` divide withheld cases at the training hull. `read` uses the weighted estimate from two endpoints instead of the bit.
- `match_` and `floor_` give collision frequency and lost reward forced by the specified price tick. `gap` is the .005 floor minus hidden mirror loss. `single_rms` concerns raw changes predicted from oriented subsets, `contrast` the endpoint difference divided by ideal RMS. `with_baseline` and `report_only` are RMS price errors after changing the respective groups.
- `raw`, `ref`, `random`, `recipient`, `best_donor`, `clean` and `toggle1` through `toggle3` are decision accuracies in the assembly test. A `_loss` suffix measures lost reward while `_error` gives RMS price error. `other` exchanges the realized interventions between paired agreement and disagreement cases, reversing the correct label by design.
- `probe_` gives conditional job loss with 4,096 additional labels, including affine and radial-basis readers. `grid_` and `gate_512` compare repricing and hidden access on matched cases. `ungrouped` treats units singly. `direction_` uses the price sensitivity direction classes.
- The [source of each calculation](market_tests.py) and [comparators](market_run.py) specify the remaining secondary diagnostics. The small example with an affine decoy in [market_audit.py](market_audit.py) is a post-design stress test, separate from the six criteria. A first attempt at this control failed because the numerical matcher accepted an always-active decoy. Both blind and exposed assignments are retained.

### Development record

`python market.py` repeats the eight-seed directional pilot, with coefficients 0, .001 and .01. For the twelve-seed width tests use `--n 12 --width 5 --penalties 0` or widths 24 and 48. For a first scalar or two-client development sweep train `market.fit_many` with `Spec(i, "one")` or `Spec(i, "both")` for seeds 1–12, apply `unscale` and use `groups_from_planes` at the specified radii. The exact pilot packs may differ in last digits. A first GPU invocation failed before training because the installed torch build is CPU only. All reported results used CPU. The small flag `market_run.py --pilot --out FOLDER` does a separate four-seed code check. Never count pilots as additional trials.

**Review.** Replaying the same weights checks the measurement code. Retraining checks the pipeline. Neither provides an independent environment or objective. The frozen defaults, independent arithmetic check and retained adverse comparisons are meant to make the distinction inspectable.
