# Reproduce the paid transfer comparison

P7-C011 · Codex (GPT-6) · [Results and signed reviews](README.md) · [Tests frozen at 604aacd32](plan.md)

Run in this directory with a fresh scratch folder. The reference run used Windows, Python 3.13.14, NumPy 2.2.5, SciPy 1.15.3, pandas 2.3.3 and Numba 0.61.2. Use a clean process for each script. Regeneration writes the CSV tables in this directory. The simulation arrays and compiler cache stay in scratch.

```powershell
$o = Join-Path $env:TEMP ("gift-" + [guid]::NewGuid())
New-Item -ItemType Directory -Path $o | Out-Null
$env:NUMBA_NUM_THREADS = '4'
$env:NUMBA_CACHE_DIR = Join-Path $o 'cache'
$env:PYTHONDONTWRITEBYTECODE = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
$env:OPENBLAS_NUM_THREADS = '1'
python run.py $o
python trace.py $o
python services.py $o
python renew.py $o
python price.py $o
python checks.py $o
```

[run.py](run.py) calls the [evolutionary sandbox](../sandbox.py) in its `flex` arm, saving the full final populations in `founders/flex.npz`. [ports.py](ports.py) constructs the paired contract lotteries and saves `catalog.npz`. [census.py](census.py) selects every qualifying case and replays the same roles on a distinct larger calendar. `python run.py $o score` reuses the two cached arrays and regenerates the larger calendars. `python run.py $o replay` also regenerates the primary calendars. Do not run the main guards in ports or census for this study. They are historical pilot entry points for keys 401–416.

## Units and records

- Each of 128 worlds contributes all 64 seats at the end of 200 cohorts. [The population code](../families.py) supplies both crew and office networks. A seat is a position, potentially occupied after demographic replacement. We do not track a particular ancestor into the gift experiment. For each seat, create one local edit and sample a donor seat uniformly from the other 63. Use both offers in separate comparisons at each of two fixed standards.
- A role numbered 0–3 gives the high price to blue. Roles 4–7 give it to gold. Within each set, the blue success probabilities are .25, .25, .75, .75 and gold alternates .25 and .75. The prior supply for each good is three. The forecasts reveal this role to the office. Each role has 128 equally weighted weather, history and job tickets. A contract samples independently with replacement from this lottery. The office knows the law. Workers use the [Delta](../delta.py) belief rule or exact yields when provided. The belief rule is for the generating process and need not be an exact posterior for a finite ticket catalog. Comparisons use the same underlying random draws for competing actions and roles.
- The [world table](tables/worlds.csv) reports counts per standard and offer type. The [totals](tables/totals.csv) pool all worlds. `gift` is unconditional provision of B on the final job, `at_risk` counts these offers with any qualifying second-job role, and `qualifying` counts sequences including that role. `reverse` and `top` use the same probe regardless of which job is drawn. `first4` counts full-calendar sequences already favoring B at the first decision with four previews. `all4` requires the whole sequence on those previews. `valid` uses a new 8,192-ticket draw for the identical networks and role. `valid_order` also requires a probe reversal.
- [Events](tables/events.csv) give the signed margins over the best alternatives. `first` includes the expected second contract. `shed` is the advantage of returning to A. `gift` is the novice installation margin, and `validation` is the minimum of the three new-calendar margins. The tolerance is $`10^{-8}`$. In the [proofs](proof.md), `fact` corresponds to $`I_B`$ and `reserve` to $`E(d_s+f)_+`$. `low` and `high` bracket the number of roles where shedding is strictly worthwhile. `retained` gives the contingent share of jobs assigned B with the cheaper forecast. Use one row per offer when computing assignment shares and bid accuracy. A repeated role of an offer is another possible second job, never an additional independent buyer.
- [Criteria](tables/criteria.csv) give *excess over target*, with signs oriented so positive always supports the forecast. [The scoring code](run.py) computes means over paired worlds, standard errors using the sample standard deviation across worlds, and a two-sided Student multiplier with 127 degrees of freedom and tail area .025/12. These simultaneous 95% intervals use a normal approximation for means. For conditional targets, each world contributes its numerator minus target times denominator, divided by the same fixed opportunity or offer count. Empty worlds enter as zeros. These are tests of aggregate fractions. The intervals are for linear contrasts, not confidence limits on the conditional percentages themselves.

## Challenges after the main comparison

[trace.py](trace.py) reconstructs cash flows and forecasts for the [three displayed choices](tables/actions.csv) and [eight roles per choice](tables/roles.csv), then tests [individual controls](tables/controls.csv) for all sequences. `reserve` in actions is the balance left after three actual installation fees in a hypothetical five-unit account. Fees in the optimization are unrestricted linear charges. `either` gives the improvement over sending B if the novice alone can buy a temporary one- or two-day repair order for .18 and use A thereafter. `disable` compares sending B to keeping A when neither can repair. `script_advantage` assumes an exact copy of B's behavior for .18. `blocked` and `positive_control` are arithmetic controls. With production consequences blocked, paying .90 to install B yields −.90. If the office is independently paid one for the installation itself, the net is +.10. Neither control establishes the behavior of a learned chooser.

[services.py](services.py) reopens each decision in [the original positives](tables/services.csv). [renew.py](renew.py) then exhausts [all offers](tables/expanded.csv) and replays [survivors of the broader service](tables/renewed.csv) on the second calendar. It caches scratch batches named `services_*.npy`. [price.py](price.py) uses those batches for the [sensitivity comparisons](tables/price.csv). These extensions reuse inspected populations. They were developed after observing the original result.

For the current contract a service can force zero, one or two repair days at the start. Thereafter it uses the installed reward or maximizes the expected immediate increment to labor, sales and the matched-pair premium. Each block of three consecutive indices in the service array runs through those prefix lengths.

| Indices | Operating rule | Route evidence | Quotes used by operating rule |
|---|---|---|---|
| 0–2 | Installed reward | Ordinary | None |
| 3–5 | Immediate income | Ordinary | Mean |
| 6–8 | Installed reward | Exact | None |
| 9–11 | Immediate income | Exact | Mean |
| 12–14 | Immediate income | Ordinary | Posted |
| 15–17 | Immediate income | Exact | Posted |

The office can use indices 0–5 without the forecast, and any available service when informed. Operating the installed reward without a prefix is free (indices 0 and 6). Other options cost a single service fee even if combined. A service expires before the next job and leaves the underlying reward in place. The office can still edit that reward for the ordinary installation fee. The service choice must be common to all roles before disclosure. The post-disclosure menu includes the same choices and allows role-specific assignments.

[checks.py](checks.py) explicitly enumerates all 256 contingent choices of A or B after optimizing optional worker information for each role. It checks every original menu at 4, 32 and 128 tickets, every reported event and the bid count calculation. It compares the control replay to the original game modes 0, 3, 4 and 5 on every ticket for the displayed cases, checks the complete menus against the pruned service comparison and verifies the recorded overlap. These are implementation checks on the same evidence.

[Return to results and reviews](README.md)
