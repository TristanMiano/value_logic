# Reproducing the P7-C007 evidence

Codex (GPT-6) · [Answer](../../results/emergence.md) · [Record](record.md) · [Claims, limits and signed reviews](assessment.md) · [Sensitivity](sensitivity.md)

## Start with the portable evidence

From the repository root, with CPU Python and NumPy, SciPy and Numba installed, run these in PowerShell. The first command after setting the path verifies all primary intervals and the sensitivity analysis from the recorded observations. Others test the constructions, controls or witnesses without training new populations.

```powershell
$r = 'v7/notebook/P7-C007'
python "$r/audit_series.py"
python "$r/audit_banks.py"
python "$r/check_orientation.py"
python "$r/barriers.py"
python "$r/counterproof.py"
python "$r/archive_bound.py"
python "$r/time_check.py"
python "$r/turns.py"
python "$r/signal_check.py"
python "$r/reach.py"
python "$r/check_inquiry.py"
python "$r/inquire.py"
python "$r/check_hearings.py"
python "$r/trader_case.py"
```

Most verdicts are inequalities with a declared direction, threshold, experimental unit and two-sided 95% family correction. Read each alongside its plan. Zero-width Student intervals are not informative. [Sensitivity](sensitivity.md) gives replacements and deliberately wider comparisons. Individual study totals report the original calculations. For an independent reconstruction of the sensitivity CSV in a different location use the `--write` option of [audit_series.py](audit_series.py). The 26 studies share models and data in places. Do not treat them as 26 independent replications.

| Plan | Findings | Statistics and paired units |
|---|---|---|
| [01](plan01.md) | [Can families learn a standard they are never asked to report?](../../results/provision.md) | [bank_tests](tables/bank_tests.csv) · [units](tables/bank_tests_units.csv) |
| [02](plan02.md) | [Does the family transmit its independently updating judgment?](../../results/provision.md) | [courier_tests](tables/courier_tests.csv) · [units](tables/courier_tests_units.csv) |
| [03](plan03.md) | [Pay to preserve the lesson and pay to abandon it?](../../results/provision.md) | [buyer_tests](tables/buyer_tests.csv) · [units](tables/buyer_tests_units.csv) |
| [04](plan04.md) | [A separately editable ranking, or orders waiting to be revised?](../../results/unasked.md) | [state_tests](tables/state_tests.csv) · [units](tables/state_tests_units.csv) / [size_tests](tables/size_tests.csv) · [units](tables/size_tests_units.csv) |
| [05](plan05.md) | [Which reminder is worth buying for an imperfect learner?](../../results/unasked.md) | [advice_tests](tables/advice_tests.csv) · [units](tables/advice_tests_units.csv) |
| [06](plan06.md) | [Which ranking do the consequences of learning make special?](../../results/hidden_ranking.md) | [badge_tests](tables/badge_tests.csv) · [units](tables/badge_tests_units.csv) |
| [07](plan07.md) | [Does a valuable memory acquire the force of a preference?](../../results/islands.md) | [islands_tests](tables/islands_tests.csv) · [units](tables/islands_tests_units.csv) |
| [08](plan08.md) | [Will an organism pay twice to protect a bad judgment?](../../results/reverse_vote.md) | [council_tests](tables/council_tests.csv) · [units](tables/council_tests_units.csv) |
| [09](plan09.md) | [When one judgment means its opposite to the next judge](../../results/reverse_vote.md) | [boundary_tests](tables/boundary_tests.csv) · [units](tables/boundary_tests_units.csv) |
| [10](plan10.md) | [One underlying property or several different choices?](../../results/grades.md) | [archive_tests](tables/archive_tests.csv) · [units](tables/archive_tests_units.csv) |
| [11](plan11.md) | [When should an unsettled aim become public?](../../results/announcement.md) | [secrecy_tests](tables/secrecy_tests.csv) · [units](tables/secrecy_tests_units.csv) |
| [12](plan12.md) | [Can one conditional judgment teach a new use for the same board?](../../results/conditional_school.md) | [transfer](tables/transfer.csv) · [units](tables/transfer_units.csv) / [reliability](tables/reliability.csv) · [units](tables/reliability_units.csv) |
| [13](plan13.md) | [Should weakening evidence for a goal change what a player does?](../../results/weak_message.md) | [attenuate](tables/attenuate.csv) · [units](tables/attenuate_units.csv) |
| [14](plan14.md) | [Do interchangeable lessons evolve into a standard and an adjustable judgment?](../../results/two_bids.md) | [charter_fee](tables/charter_fee.csv) · [units](tables/charter_fee_units.csv) |
| [15](plan15.md) | [If the purposes stay the same but the controllers change](../../results/exchange_control.md) | [cross](tables/cross.csv) · [units](tables/cross_units.csv) |
| [16](plan16.md) | [When will an agent pay to reopen a protected judgment?](../../results/exchange_control.md) | [choice](tables/choice.csv) · [units](tables/choice_units.csv) |
| [17](plan17.md) | [What will an agent try to find out?](../../results/ask.md) | [active](tables/active.csv) · [units](tables/active_units.csv) |
| [18](plan18.md) | [Does a second reply mean a second issue?](../../results/ask.md) | [occasion](tables/occasion.csv) · [units](tables/occasion_units.csv) |
| [19](plan19.md) | [If the trader knows what a shell is worth, why buy it?](../../results/certificates.md) | [asset](tables/asset.csv) · [units](tables/asset_units.csv) |
| [20](plan20.md) | [Will informed defense of a preference survive a change of units?](../../results/certificates.md) | [deed](tables/deed.csv) · [units](tables/deed_units.csv) |
| [21](plan21.md) | [Can experience judging delegates teach a missing value?](../../results/learning_prices.md) | [office](tables/office.csv) · [units](tables/office_units.csv) |
| [22](plan22.md) | [What could have been predicted before the market closed?](../../results/before_closure.md) | [detection](tables/detection.csv) · [units](tables/detection_units.csv) |
| [23](plan23.md) | [What if even an active-market reply is fallible?](../../results/before_closure.md) | [noisy](tables/noisy.csv) · [units](tables/noisy_units.csv) |
| [24](plan24.md) | [Is a hierarchy a useful summary of what developed?](../../results/competing_orders.md) | [ordering](tables/ordering.csv) · [units](tables/ordering_units.csv) |
| [25](plan25.md) | [What lasts after the teacher leaves?](../../results/descendants.md) | [legacy](tables/legacy.csv) · [units](tables/legacy_units.csv) |
| [26](plan26.md) | [Can a bid with no market still do important work?](../../results/descendants.md) | [idle](tables/idle.csv) · [units](tables/idle_units.csv) |

## Rebuild the populations, learners and games

Commands below use a fresh temporary directory **outside** Git. Each group is ordered by dependency. Series 11–13 share positions and checkpoints. Series 14–18 create new positions. Series 19–26 can be run separately using the generation step preceding each. Intermediate files in this investigation occupied about 29 GB. The repository contains the input generators, unit comparisons, tables and small witnesses. The large intermediate boards, networks and histories are regenerable. A pilot, a reanalysis of its histories, and a new draw have different evidential status.

Observed environment was Windows x64, Python 3.13.14, NumPy 2.2.5, SciPy 1.15.3, Numba 0.61.2 and, for neural work, PyTorch 2.8.0+cu128 on an RTX 5070. Scripts use the adjacent C004/C005 helpers in this checkout. Use an environment with these dependencies and CUDA for the `$gpu` invocations. Where the original run used separate Python environments the commands here allow a single combined one. Default PowerShell 7.6. Adjust jobs or threads to the machine. A different math library, precision or device can change near ties and eventually the course of selection. Compare unit summaries before attributing discrepancies to sampling. Run the scripts by filename. Other rounds have identically named modules.

```powershell
$ErrorActionPreference = 'Stop'
$PSNativeCommandUseErrorActionPreference = $true
$env:PYTHONUTF8 = '1'
$env:PYTHONDONTWRITEBYTECODE = '1'
$env:OMP_NUM_THREADS = '1'
$env:OPENBLAS_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
$env:CUBLAS_WORKSPACE_CONFIG = ':4096:8'
$r = 'v7/notebook/P7-C007'
$gpu = (Get-Command python).Source
$tmp = (New-Item -ItemType Directory -Path (Join-Path $env:TEMP ([guid]::NewGuid().ToString('N')))).FullName
$env:NUMBA_CACHE_DIR = Join-Path $tmp 'nbcache'
```

### 1–3 · Food, inheritance and revision

```powershell
python "$r/banks.py" "$tmp/banks"
python "$r/audit_banks.py" "$tmp/banks"
python "$r/courier.py" "$tmp/cour"
python "$r/check_letter.py" "$tmp/cour"
python "$r/revision.py" "$tmp/rv"
```

### 4–6 · Neural development and missing applications

```powershell
& $gpu "$r/neural.py" "$tmp/geo" --blocks 2100 2101 2102 2103 2104 2105 --styles free need loop --heads linear relu tanh
& $gpu "$r/neural.py" "$tmp/size" --blocks 2200 2201 2202 2203 --styles need loop --heads linear relu --widths 8 16 64 --selection one
python "$r/clinic.py" "$tmp/geo" --study geometry
python "$r/clinic.py" "$tmp/size" --study size --pattern "*_4000.npz" --bits 1
python "$r/reminder.py" "$tmp/geo" --fresh "$tmp/advice"
& $gpu "$r/badges.py" "$tmp/badge" --blocks 2300 2301 2302 2303 2304 2305 2306 2307 --tasks whole other mixed order ordersOnly wholeTwin otherTwin mixedTwin orderTwin
python "$r/reconstruct.py" "$tmp/badge"
python "$r/check_orientation.py"
python "$r/visibility.py" "$tmp/badge" whole other wholeTwin order mixed ordersOnly
& $gpu "$r/controls.py"
```

### 7–10 · Trading, appointment and commitment

The first command regenerates a development population needed to verify an interval witness. Compare the regenerated pair to [pair.json](pair.json). The stored [islander](islander.json) is the earlier development case. Study 10 fits the descriptions on the earlier island market and freezes those descriptions for the fresh panel.

```powershell
python "$r/island.py" "$tmp/ip1" --key 3000 --count 16 --tasks open slow fast independent scarce close near closeCare slowClose
python "$r/island.py" "$tmp/coast" --key 3100 --count 192 --gens 0 40 200 600 1000 --threads 11
python "$r/dock.py" "$tmp/coast"
python "$r/islander.py" "$tmp/coast" open peg rare few some hidden fixed all current care harm slow fast independent scarce close near slowClose fastClose closeCare
python "$r/islander.py" "$tmp/coast" open peg rare few some hidden fixed all current care harm slow fast independent scarce close near slowClose fastClose closeCare --scope broad
python "$r/islander.py" "$tmp/coast" open peg rare few some hidden fixed all current care harm slow fast independent scarce close near slowClose fastClose closeCare --scope band
python "$r/islander.py" "$tmp/coast" open peg rare few some hidden fixed all current care harm slow fast independent scarce close near slowClose fastClose closeCare --scope fixed
python "$r/counter.py" "$tmp/coast" slow open some few close slowClose --write "$tmp/pair.json"
python "$r/counterproof.py"
python "$r/check_island.py" "$tmp/coast" "$tmp/ip1"
python "$r/island.py" "$tmp/kin" --key 3200 --count 160 --gens 0 200 1000 --threads 9 --tasks open slow close care closeCare harm allClose slowClose independent current
& $gpu "$r/council.py" "$tmp/votes" "$tmp/kin" --key 3400
& $gpu "$r/weigh.py" "$tmp/votes" --key 3401
python "$r/island.py" "$tmp/consent" --key 3500 --count 128 --gens 0 200 1000 --tasks open slow close allClose current slowClose
& $gpu "$r/hazard.py" "$tmp/consent" "$tmp/hm"
& $gpu "$r/verify_voter.py" "$tmp/kin" "$tmp/consent" "$tmp/hm"
& $gpu "$r/ratings.py" "$tmp/kin" "$tmp/scales0" --key 3550
python "$r/island.py" "$tmp/report" --key 3600 --count 128 --gens 0 200 1000 --threads 9 --tasks open slow close care closeCare harm allClose slowClose independent current
& $gpu "$r/ratings.py" "$tmp/report" "$tmp/scales" --key 3650
& $gpu "$r/compress.py" "$tmp/scales0" "$tmp/scales"
& $gpu "$r/emit_archive.py" "$tmp/scales0" "$tmp/scales"
python "$r/archive_bound.py"
& $gpu "$r/order_checks.py"
```

### 11–13 · Announcement timing, neural teaching and uncertainty

```powershell
python "$r/clubs.py" "$tmp/lessons" --first 100 --last 180 --jobs 10
python "$r/clubs.py" "$tmp/lessons" --sizes 20 --first 100 --last 180 --items study deeper --jobs 5
python "$r/secrecy.py" "$tmp/lessons" "$tmp/timing11"
& $gpu "$r/teach.py" "$tmp/lessons" "$tmp/teach" --first 100 --last 180 --extra 8 --widths 32 64 --forms clear straight usual
& $gpu "$r/extract.py" "$tmp/lessons" "$tmp/teach"
python "$r/recount.py" "$tmp/lessons" "$tmp/teach"
& $gpu "$r/admissions.py" "$tmp/teach" "$tmp/teach"
python "$r/weak.py" "$tmp/lessons" "$tmp/weak" --source "$tmp/teach" --jobs 8
```

`clubs.py` writes a per-invocation catalogue for the current batch. The numbered board directories persist across calls. [recount.py](recount.py) independently scores selected fits. Numerical allowances and the repeated-pupil test are documented in [the teacher report](../../results/conditional_school.md).

### 14–18 · Evolving lessons, control and active questions

```powershell
python "$r/clubs.py" "$tmp/inherit" --sizes 14 18 --first 400 --last 496 --items a practice study hold plain --jobs 10
python "$r/brood.py" "$tmp/inherit" "$tmp/brood" --jobs 8
python "$r/fee_tests.py" "$tmp/brood"
python "$r/recheck_life.py" "$tmp/inherit" "$tmp/brood" brood
python "$r/clubs.py" "$tmp/under" --sizes 10 22 --first 600 --last 680 --items a practice study hold plain fast --jobs 7
python "$r/returning.py" "$tmp/under" "$tmp/under" --jobs 9
python "$r/control_cross.py" "$tmp/under"
python "$r/appointment.py" "$tmp/under" "$tmp/under" --jobs 8
python "$r/vote_test.py" "$tmp/under"
python "$r/independent_cross.py" "$tmp/under"
python "$r/clubs.py" "$tmp/asks" --sizes 8 24 --first 700 --last 764 --items a practice study hold plain fast --jobs 8
python "$r/hearings.py" "$tmp/asks" "$tmp/asks" --jobs 8
python "$r/hearing_checks.py" "$tmp/asks"
python "$r/timing_choice.py" "$tmp/asks" "$tmp/asks" --jobs 8
python "$r/timing_tests.py" "$tmp/asks"
python "$r/twins.py" "$tmp/asks"
```

### 19–24 · Transfer, appointment, missing knowledge and rival explanations

```powershell
python "$r/paper_claim.py" "$tmp/assets" --key 4300 --count 256 --jobs 13
python "$r/redenomination.py" "$tmp/assets"
python "$r/asset_tests.py" "$tmp/assets"
python "$r/paper_claim.py" "$tmp/delegates" --key 4400 --count 384 --jobs 13 --cases uniform renewed trial rareReview equal credits tax reverse
python "$r/paper_claim.py" "$tmp/rivals" --key 4500 --count 384 --jobs 13 --cases equal credits uniform
python "$r/authority_vote.py" "$tmp/delegates" "$tmp/rivals" "$tmp/delegates"
python "$r/quote_tests.py" "$tmp/delegates"
python "$r/trader_case.py" "$tmp/delegates" "$tmp/rivals"
python "$r/fee_school.py" "$tmp/service" --key 4700 --count 192 --jobs 13
python "$r/fee_school.py" "$tmp/other" --key 4750 --count 192 --jobs 13 --cases whole
python "$r/after_office.py" "$tmp/service" "$tmp/other"
python "$r/office_tests.py" "$tmp/service"
python "$r/paper_claim.py" "$tmp/census" --key 4850 --count 256 --jobs 12 --cases uniform renewed rareReview trial reverse credits equal
python "$r/detect.py" "$tmp/census"
python "$r/detection_tests.py" "$tmp/census"
python "$r/paper_claim.py" "$tmp/dialog" --key 4900 --count 256 --jobs 12 --cases uniform renewed trial credits
python "$r/fallible.py" "$tmp/dialog"
python "$r/tremble_tests.py" "$tmp/dialog"
python "$r/paper_claim.py" "$tmp/network" --key 5100 --count 192 --jobs 12 --cases closed uniform equal trial credits renewed absent slow
python "$r/ranking_order.py" "$tmp/network"
python "$r/compare_graphs.py" "$tmp/network"
python "$r/rank_check.py" "$tmp/network"
```

### 25–26 · Descendants and the re-use of idle bids

```powershell
python "$r/fee_school.py" "$tmp/founders" --key 5300 --count 128 --jobs 12 --cases none taught flood bonus cost whole
python "$r/inheritance.py" "$tmp/founders" "$tmp/forks" --key 5400 --count 128 --jobs 12
python "$r/dispersal.py" "$tmp/forks"
python "$r/fee_school.py" "$tmp/pier" --key 5500 --count 128 --jobs 12 --cases bonus cost taught
python "$r/port.py" "$tmp/pier" "$tmp/ports" --key 5600 --count 128 --jobs 12
python "$r/orient_port.py" "$tmp/ports"
python "$r/peer.py" "$tmp/ports"
```

`dispersal.py`, `orient_port.py` and `peer.py` are exploratory follow-ups or checks. The first two columns of [the direct control](tables/direct_check.csv) identify history and delay. `now` is at the actual price. `future` is at the announcement price, identical for immediate settlement. Corrected the direct sampler's timing of the immediate controls before exporting the comparison. Main scores and tests came from the separate angular calculation.

## Development details

Optional runs for pilot panels and witnesses, following the earlier commands that provide `ip1`, `kin` and `scales0`. The first observations motivated later changes, including stricter checks, so final scripts can report additional columns compared with early runs. Numeric suffixes on early tables distinguish successive pilots in the archive. Use the plan commit for the historical code where relevant. Keep output roots separate as shown.

```powershell
& $gpu "$r/neural.py" "$tmp/nt0" --styles free need loop --heads linear relu tanh --steps 0 500 1500 4000 --blocks 1200
python "$r/orient.py" "$tmp/nt0" "*.npz"
python "$r/island.py" "$tmp/ip0" --key 3000 --count 16 --tasks fixed penalty peg rare few some open care harm peggedCare hidden current all mixedPeg mixedOpen mixedCare
python "$r/dock.py" "$tmp/ip0" --pilot --name islands0
python "$r/dock.py" "$tmp/ip1" --pilot --name islands1
python "$r/islander.py" "$tmp/ip1" slow open slowClose close --write "$tmp/islander.json"
& $gpu "$r/council.py" "$tmp/ct1" "$tmp/ip0" --tasks open care harm current --key 3300
& $gpu "$r/council.py" "$tmp/ct2" "$tmp/ip1" --tasks open close independent slow closeCare slowClose --key 3302
& $gpu "$r/weigh.py" "$tmp/ct1" --key 2311 --size 1024 --pilot
& $gpu "$r/weigh.py" "$tmp/ct2" --key 2312 --size 1024 --pilot
& $gpu "$r/hazard.py" "$tmp/kin" "$tmp/hm0" --pilot
& $gpu "$r/compress.py" "$tmp/scales0" "$tmp/scales0" --development
python "$r/clubs.py" "$tmp/lessons" --first 0 --last 6 --jobs 10
python "$r/clubs.py" "$tmp/lessons" --first 0 --last 6 --sizes 20 --items study deeper --jobs 6
python "$r/winhunt.py" "$tmp/tiny"
python "$r/tiny.py" "$tmp/lessons"
python "$r/secrecy.py" "$tmp/lessons" "$tmp/timing11" --pilot
& $gpu "$r/teach.py" "$tmp/lessons" "$tmp/styles" --first 0 --last 4
& $gpu "$r/pupils.py" "$tmp/lessons" "$tmp/styles"
& $gpu "$r/teach.py" "$tmp/lessons" "$tmp/styles2" --first 0 --last 4 --widths 32 64 --forms near almost soft clear dim balanced high mild
& $gpu "$r/pupils.py" "$tmp/lessons" "$tmp/styles2" --widths 32 64 --tag schools1
python "$r/weak.py" "$tmp/lessons" "$tmp/weak" --pilot --jobs 8
python "$r/brood.py" "$tmp/lessons" "$tmp/brood" --pilot --jobs 5
python "$r/returning.py" "$tmp/lessons" "$tmp/under" --pilot --jobs 6
python "$r/appointment.py" "$tmp/lessons" "$tmp/under" --pilot
python "$r/hearings.py" "$tmp/lessons" "$tmp/asks" --jobs 4 --pilot
python "$r/timing_choice.py" "$tmp/lessons" "$tmp/asks" --jobs 4 --pilot
python "$r/paper_claim.py" "$tmp/pp19" --key 4200 --count 24 --jobs 6 --cases absent closed complete fast flip mix mixAll premium quarter scarce slow told
python "$r/redenomination.py" "$tmp/pp19" --pilot --cases absent closed complete fast flip mix mixAll premium quarter scarce slow told
python "$r/paper_claim.py" "$tmp/pp19b" --key 4250 --count 40 --jobs 12 --cases posted paper equal reverse rareReview allReview credits tax uniform renewed trial
python "$r/redenomination.py" "$tmp/pp19b" --pilot --cases posted paper equal reverse rareReview allReview credits tax uniform renewed trial
python "$r/authority_vote.py" "$tmp/pp19b" "$tmp/pp19b" "$tmp/pp19b" --pilot
python "$r/fee_school.py" "$tmp/vote21" --key 4600 --count 32 --jobs 12
python "$r/after_office.py" "$tmp/vote21" "$tmp/vote21" --pilot
python "$r/detect.py" "$tmp/pp19b" --pilot
python "$r/fallible.py" "$tmp/pp19b" --pilot
python "$r/ranking_order.py" "$tmp/pp19b" --pilot
```

For cross-checks, `controls.py` also accepts individual saved neural checkpoint files. [trace_line.py](trace_line.py) recovers legal lines for selected board examples. The first two studies use different evolved families. For the mixed neural example the orientation selected among all candidates is observational and the rule used for application is prescribed. The successor experiments condition on available edits or appointments. None of the follow-up samples or pilots are reserved blind data.
