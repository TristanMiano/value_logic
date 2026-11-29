# Reproduce the W5 recurrence

The [assessment](assessment.md) links the principal numerical and mathematical claims. Each [result note](../../results/README.md#w5-neural-atlases-policy-and-hidden-values) links its own program and machine-readable table. The raw inputs, public experiments, split definitions and explicit controls are described in [the opening design](design.md) and the follow-up designs in this directory.

The runs used 64-bit CPython 3.13.14, NumPy 2.2.5, CPU PyTorch 2.8.0, SciPy 1.15.3, scikit-learn 1.6.1, SymPy 1.14.0, Gymnasium 1.2.0, NetworkX 3.4.2, z3-solver 4.15.3.0 and requests 2.32.3. Most mathematical checks use Python fractions, discrete sums or independently solved primal and dual programs. The continuous physical control certificates also use directed arithmetic. The ordinary neural experiments fix seeds, learner, menu generation and evaluation splits. Solver and floating-point outputs can vary across library versions and hardware.

## Public inputs

| Input | Binding and use |
|---|---|
| W4 selective filing | [Cases and fee units](../../results/R4_selecting_a_pair.md). The local generator regenerates the raw histories, withholds both focal file families from training and supplies the physical decision oracle. [Generator](archive.py) |
| UCI optical recognition of handwritten digits | Alpaydın and Kaynak's original training and writer-independent test files. The download and both member SHA-256 digests are in [the UCI loader](handwriting.py). [UCI data and attribution](https://archive.ics.uci.edu/dataset/80/optical+recognition+of+handwritten+digits) |
| Author's policy/value companion project | Released weights, visits and move comparisons at `0b651063a2c96d56191bd77c025b2fe206fb35e7`, with individual SHA-256 checks. [Loader and graph](frozen_boards.py) · [Source revision](https://github.com/TristanMiano/policy_value_isomorph/tree/0b651063a2c96d56191bd77c025b2fe206fb35e7) |
| Frozen MountainCarContinuous PPO | Stable-Baselines3 model and observation normalizer at `2111a66bf69db028cd2db582aa004d58a735effd`. Both files are checked by SHA-256. The loader reads the registered numeric parameters and reconstructs the physical rollout. [Loader](mountain.py) · [Source revision](https://huggingface.co/sb3/ppo-MountainCarContinuous-v0/tree/2111a66bf69db028cd2db582aa004d58a735effd) |
| Frozen CartPole categorical critic | CleanRL model at `a6507cb508c57b2a2fd0a841d4d99a7f8441fa56`, Git blob `1b4bfdeee9dfe03bbb556b6eeb56f516586f7e07`. The loader checks the blob and support before evaluating the model. [Loader](cart_critic.py) · [Source revision](https://huggingface.co/cleanrl/CartPole-v1-c51-seed1/tree/a6507cb508c57b2a2fd0a841d4d99a7f8441fa56) |
| German/Luxembourg day-ahead electricity | Original data from Bundesnetzagentur / SMARD.de via Fraunhofer ISE Energy-Charts, CC BY 4.0. The loader extracts three UTC hours daily in 2020–2024, applies the disclosed cap and rounding and checks a canonical SHA-256 over all 1,827 transformed daily triples. Raw response digests are recorded separately. The cash contracts, fees and verification choices are project constructions. [Source and transformation](power_source.py) · [Manifest](power_options.json) · [Energy-Charts API](https://api.energy-charts.info/) · [License](https://creativecommons.org/licenses/by/4.0/) |

## Commands

Run this PowerShell setup from the repository root. New measurements and downloaded artifacts will go into a separate location. Set `$w5Run` to a different directory for an independent replay. A shared cache is sufficient because the generators use distinct filenames. The following groups can also be run separately after their named training or acquisition steps.

```powershell
$w5Scripts = (Resolve-Path v4/notebook/P4-R5-C001).Path
$w5Run = Join-Path ([IO.Path]::GetTempPath()) 'value_logic_w5_reproduce'
$w5Cache = Join-Path $w5Run 'cache'
New-Item -ItemType Directory -Force -Path $w5Run,$w5Cache | Out-Null
Set-Location -LiteralPath $w5Run
function Invoke-W5([string]$Name, [switch]$Cache) {
    $program = Join-Path $w5Scripts "$Name.py"
    if ($Cache) { python $program --cache $w5Cache } else { python $program }
    if ($LASTEXITCODE -ne 0) { throw "Failed to reproduce $Name" }
}
```

The opening W4 experiment and the ordinary hidden-right experiment can be reproduced independently.

```powershell
Invoke-W5 atlas -Cache
'price_geometry','learned_price_shape','choice_assay','work_value','local_implication','relative_values','shared_warrant' |
    ForEach-Object { Invoke-W5 $_ -Cache }
'two_tariffs','tariff_recovery' | ForEach-Object { Invoke-W5 $_ -Cache }
'option_units','option_mechanism','option_rights','option_strips','whole_face','competition_cost','revoked_right' |
    ForEach-Object { Invoke-W5 $_ -Cache }
'hidden_returns','value_interchange','interchange_geometry','noisy_editor' |
    ForEach-Object { Invoke-W5 $_ -Cache }
```

The computational proofs, archive prices and digit studies below require no model cache argument. The UCI programs cache their source ZIP in the system temporary directory.

```powershell
'outcome_judge','grounded_embedding','handwriting','inherited_digits','interpreting_labels',
'file_symmetry','adaptive_parity','parity_saddle','aligned_files','lab_market',
'summary_bits','mixed_messages','flagged_codes','confidence_rate','inspection',
'contingent_depth','receipt_precision','exclusive_gap','priced_constraints','bin_decisions','checking_utility' |
    ForEach-Object { Invoke-W5 $_ }
python (Join-Path $w5Scripts 'outcome_judge.py') --correlated --output outcome_correlated.json
if ($LASTEXITCODE -ne 0) { throw 'Correlated outcome reconstruction failed' }
```

The external game and control studies acquire pinned artifacts on first use. Run each line's programs in order so later experiments can use the saved returns or rolled-out physical states.

```powershell
'frozen_boards','revalue_game','one_ticket','values_reveal_moves','noisy_moves' |
    ForEach-Object { Invoke-W5 $_ -Cache }
'control_critic','control_decisions' | ForEach-Object { Invoke-W5 $_ -Cache }
'cart_critic','cart_contracts','cart_recovery','physical_atlas','control_licenses','exact_control',
'paid_atlas','tariff_sketch','positive_archive' | ForEach-Object { Invoke-W5 $_ -Cache }
```

The final group reproduces the utility and physical outcomes on the power-price data. The chronological split is by date. All 64 menus on the same test day concern the same observed price triple. Uncertainty estimates resample days in blocks where indicated.

```powershell
'power_source','power_options','coupling_audit','risk_tickets','risk_judge','stake_queries','failure_ticket' |
    ForEach-Object { Invoke-W5 $_ -Cache }
```

The [clock](timing.jsonl) is checked from the repository root with `python v4/notebook/clock.py v4/notebook/P4-R5-C001/timing.jsonl --sum`. The expected total is 14,407,497,623,200 research nanoseconds. Training caches, the public raw inputs, new test replays and repository publishing time are outside the evidence clock once it is stopped.

**Validation at close.** All **65 tracked result tables** were regenerated in separate output directories. The replay compared all keys, array lengths and categorical values, and all numeric entries agreed within absolute or relative tolerance `1e-7`. The historical power-price loader also reproduced the recorded canonical digest. The repository link and mathematical Markdown checks passed. The full local Windows suite ran 1,728 tests with one failure. The same [phase-two path-separator test](../../../verification/test_v2_f14_protocol.py) failed at line 95 against an isolated extraction of PR #50's main-branch commit `698d4ef5`: Windows supplied backslashes where the assertion expects forward slashes. The W5 files passed the indexed path-budget and historical-evidence checks.
