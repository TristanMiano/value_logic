# P7-C009 · What to check, and how

Codex (GPT-6) · [Chapter](../../results/keeping.md) · [Assessment](assessment.md) · [Observed record](timing.jsonl) · [Quantitative audit](precision.md)

## Evidence map

Experiments are simulations. Dates, menu items, prices and units of practice within one world do not count as new worlds. Big sample sizes for train and test episodes give resolution at small fees. Use the independent units in each design for uncertainty. The plans and code below specify which comparisons preceded the outcomes. Digests recorded in the Git history before subsequent choice help distinguish predictions from reconstructions. They provide no independent scientific confirmation. Development pilots, matched alternative histories, numerical proofs, adverse reanalyses and independent draws from the same synthetic law should be distinguished throughout.

| Question or claim | Primary evidence | Scope, competitors and history |
|---|---|---|
| Why did the fourth deal fail? | [Plan](marks_plan.md), [new worlds](marks.md), [transfer](transport.md), [recorded intervals](tables/marks_test.csv) | 384 new worlds, additional 128 for sibling interventions. Hold targets fixed while translating origins. The old deal [replayed separately](../P7-C008/delay.md). |
| Which office rights can be measured? | [Delegation prices](bills.md), [proof audit](bill_review.md), [rights and persistence](rivals/README.md) | Exact conditional results. [Roles](rivals/rights.md), [menus](rivals/menus.md), [across dates](rivals/continuity.md) require different outcome access. |
| Can a buyer prefer to lose its own preference? | [Plan](clinic_plan.md), [transfer rule](forecast.md), [clinic](clinic.md), [tests](tables/clinic_tests.csv) | 512 worlds, separately learned prices. [Intervention](one_change.md), [review](instrument_review.md), [reanalysis](replay.md), [new 512](challenge_plan.md) and [dose versus precision](challenge.md). |
| Can a pursuit of truth lead to hiring a judge that wants error? | [Inference](signal_review.md), [study and commands](signal/results.md) | 1,024 institutions with awarded objectives. Distinguish choosing an experiment from answering. See [the plan](signal/plan.md). |
| An interest after the deadline | [Plan](news_plan.md), [consumer and appointee](news.md), [test margins](tables/news_test.csv), [what bit tasks miss](news_geometry.md) | 192 worlds. The input transformations were provided. [Price response](response.md) inspires the later intervention. |
| Can we forecast a particular second choice from anonymous records? | [Theory](anonymous.md), [review](moment_review.md), [plan](dose_plan.md), [estimates](dose.md), [linked test](linked.md), [audit](methods_review.md) | 65,536 main and three additional sets of 8,192 in the original assay. [Linked plan](linked_plan.md), 8,192 fresh buyers. Later recalculation changed who pays, and an easier forecaster matched the original one. |
| Which old teachers lead to a new purchase? | [Two planned families](press_plan.md), [archive results](press.md), [teaching](tables/press_teaching.csv), [private market](tables/press_trials.csv) | 192 worlds, both hidden layers, three independent fits, buyer-specific histories over time. [A new 512](class_plan.md) separate [shared schooling](classroom.md) from [within-buyer causation](whose.md). |
| Which interests emerge without any reward for them? | [Credit error](imbalance.md), [one object](custom.md), [alternatives](selection_review.md), [three objects](offices.md), [audit](offices_review.md), [design](licence_plan.md), [trials](licences.md) | Mathematical population and 8,192 simulated people in 256 blocks. [Sharing, instruction and purchase](towns/README.md) use [separate populations](towns/plan.md) and [fresh comparisons](towns/offer_plan.md). |
| Does it matter who gets to choose? | [Placement of authority](when.md), [recovery](halves.md), [hurtful interests](turn.md), [tests](calendar.md) | [Protocols and random stream correction](gate_plan.md). Fresh 192, 128 and 128 keys for the three families. The old estimates are development evidence. |
| How does a personal lesson change succession? | [Construction](coupling.md), [first study](lesson_plan.md), [matched lessons](match_plan.md), [results](lesson.md) | [Correction](correction.md) to both menu labels. New cohorts 384 and 128. The replays of 393000 and 395000 are not independent of the original observations. |
| Who protects the obsolete bid? | [Design](veto_plan.md), [committee study](veto.md), [all fits](tables/veto_panel.csv) | 256 fresh worlds. Control mandates and charged fees are supplied. Joint membership across controls and the conditional savings are post-test. |
| Does a common valuation survive a common delivery failure? | [Plan](overlap_plan.md), [evidence and price bounds](overlap.md), [units](tables/overlap_tests_units.csv) | 256 additional worlds. The fee sweep and the nine-price minimax comparison are exploratory reanalyses. |
| Can teaching restore a common price? | [First plan](credit_plan.md), [mixed course](mix_plan.md), [results and all-contract bound](credit.md), [units](tables/mix_tests_units.csv) | 192 worlds at two widths in each of two cohorts. The alternative allocations, other prices, grid and continuum use the same mixed-course cohort and are exploratory. |
| What do two payments purchase in a game of inquiry? | [Game and markets](arena/README.md), [proofs](arena/argument.md), [reproduction and design](arena/methods.md) | Three prospective comparisons of schools and appointments, contingent vetoes, and public reporting, with secondary resolution and audit results. |
| What is the price at no possible use? | [Two optimality results](rare.md), [test plan](backup_plan.md), [the backup option](backup.md) | Sharp guarantees under different information. 1,024 new machine histories. Known control stakes. No extrapolation across reoptimization without conditions. |
| Do evolution and teaching select the same motive? | [Reef studies](ecology/README.md), [proofs and commands](ecology/method.md), [audit](ecology/audit_addendum.md), [near optimality](ecology/extent.md) | Prospective ecology, variable opportunities, unconstrained search and search repair. The repeated blind merger was exploratory. Count worlds or founder pairs as specified. |

For the main comparisons to existing work see [motives](precedents.md), [devaluation](sources.md), [misspecified learning](situate.md) and [menu choice and generalization](relation.md).

## Environment and independent checks

From the repository root in PowerShell. Use one environment containing Python 3.13.14, NumPy 2.2.5, SciPy 1.15.3, pandas 2.3.3, SymPy 1.14 and PyTorch 2.8.0 with CUDA 12.8 for the full set. Some recorded CPU and GPU commands used separate Python installations. Neural training here used an NVIDIA RTX 5070. These programs use double precision in some comparisons and 32-bit neural training in others. Even a small numerical difference can alter a hash or threshold. Match the original versions, deterministic settings and device for digest checks. No replacement data should be silently substituted for a mismatch. The repository includes the earlier modules imported through [common.py](common.py). Avoid assertions-disabled mode.

```powershell
$r = 'v7/notebook/P7-C009'
$o = Join-Path ([IO.Path]::GetTempPath()) ('v9-' + [guid]::NewGuid().ToString('N').Substring(0,7))
New-Item -ItemType Directory -Path $o
$env:PYTHONUTF8='1'
$env:PYTHONDONTWRITEBYTECODE='1'
$env:MKL_NUM_THREADS='1'
$env:OPENBLAS_NUM_THREADS='1'
$env:OMP_NUM_THREADS='1'
$env:CUBLAS_WORKSPACE_CONFIG=':4096:8'

python "$r/inspect_tables.py"
python "$r/rare.py"
python "$r/bills.py"
python "$r/projection.py"
python "$r/lattice.py"
python "$r/geometry.py"
python "$r/halves.py"
python "$r/signal_check.py"
python "$r/custom_check.py"
```

Run the study blocks individually. Check the exit code and digest before proceeding from a forecast to a decision. The larger runs can produce substantial scratch archives. Reuse each block's own directory between its commands. Compare the tables in its `tables` directory to the corresponding published names. The recorded results use more precision internally than printed in text. No large weights or sampled episodes are required in the checkout.

### Fourth deal, clinic and controlled incentives

```powershell
python "$r/marks.py" "$o/marks" 202000 384
python "$r/sibling.py" "$o/sibling" 203000 128
python "$r/clinic.py" "$o/clinic" 211000 512
python "$r/clinical_tests.py" "$o/clinic"
python "$r/replay.py" "$o/clinic" 211000 512 8192 clinic_replay
python "$r/contrast.py" "$o/control" 212000 512
python "$r/gentle.py" "$o/control"
```

### Late reports, interventions and second choices

```powershell
python "$r/news.py" "$o/news" 222000 192 --reserve
python "$r/subscriptions.py" seal "$o/news" 222000 192
python "$r/subscriptions.py" play "$o/news" 222000 192
python "$r/news_tests.py" "$o/news" 222000 192
python "$r/doses.py" "$o/dose" 230000 65536 8192 8192 8192
python "$r/dose_tests.py" "$o/dose"
python "$r/next_dose.py" seal "$o/dose" 330000 8192
python "$r/next_dose.py" deploy "$o/dose" 330000 8192
python "$r/within.py" "$o/dose" 330000 8192
python "$r/liability.py" "$o/dose" 330000 8192
```

### Press, buyers, classmates and shared delivery failures

```powershell
python "$r/printshop.py" "$o/press" 341000 192
python "$r/school.py" "$o/press" 341000 192
python "$r/papers.py" forecast "$o/press" 341000 192
python "$r/papers.py" settle "$o/press" 341000 192
python "$r/press_tests.py" "$o/press" 341000 192
python "$r/census.py" "$o/press" 341000 192
python "$r/printshop.py" "$o/class" 391000 512
python "$r/classmates.py" quote "$o/class" 391000 512
python "$r/classmates.py" play "$o/class" 391000 512
python "$r/class_tests.py" "$o/class" 391000 512
python "$r/printshop.py" "$o/over" 443000 256
python "$r/overlap.py" forecast "$o/over" 443000 256
python "$r/overlap.py" score "$o/over" 443000 256
python "$r/overlap_curve.py" "$o/over"
python "$r/fit_prices.py" "$o/over"
python "$r/printshop.py" "$o/credit" 451000 192
python "$r/credit.py" "$o/credit"
python "$r/printshop.py" "$o/mix" 452000 192
python "$r/mix.py" "$o/mix"
python "$r/envelope.py" "$o/mix"
```

### Prices and authority

```powershell
python "$r/stewards.py" seal "$o/custom" 353000 256
python "$r/stewards.py" score "$o/custom" 353000 256
python "$r/steward_tests.py" "$o/custom" 353000 256
python "$r/permission.py" "$o/gate" 381000 192
python "$r/roster.py" decision "$o/gate" 381000 192
python "$r/roster.py" adaptive "$o/gate" 382000 128
python "$r/roster.py" theory "$o/gate" 382000 128
python "$r/roster.py" teacher "$o/gate" 383000 128
python "$r/roster.py" transfer "$o/gate" 383000 128
```

Only to recover the archived **comparison to the earlier streams**, run the six gate commands in a separate checkout of 66294454d, with the old starts 371000, 372000 and 373000 respectively and the output folder `$o/old`. Then use the current `python "$r/precision.py" "$o/gate" "$o/old"`. This recreates [the comparison](tables/gate_precision.csv). The obsolete arms have no independent confirmation role.

### Corrections, vetoes and commitment

```powershell
python "$r/lesson.py" forecast "$o/lesson" 401000 384
python "$r/lesson.py" settle "$o/lesson" 401000 384
python "$r/lesson_tests.py" "$o/lesson" 401000 384
python "$r/pathway.py" "$o/lesson" 401000 384
python "$r/match.py" "$o/lesson" 402000 128
python "$r/veto.py" "$o/veto" 403000 256
python "$r/backup.py" "$o/backup"
```

To check the [corrected first replay](tables/replay/lesson.csv), repeat the first five commands in a different directory with 393000 and 395000 respectively. For detailed invocations of the remaining independent studies see [rival explanations](rivals/README.md), [truth-seeking institutions](signal/results.md), [two towns](towns/README.md), [inquiry game](arena/methods.md) and [reef](ecology/method.md). Some individual study commands default to writing their tables in the source tree. Use a disposable checkout for exact replays there.

**Review.** This map preserves which comparisons are proofs, planned observations and secondary uses. An earlier status-code error and a random stream dependency make distinguishing the actual cohorts especially important. See [the two signed reviews](assessment.md) for remaining limitations.
