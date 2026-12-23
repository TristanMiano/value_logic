# P7-C011 · Evidence and replay

Codex (GPT-6) · December 22, 2026 Pacific · [Answer](../../results/choosing_to_change.md) · [Chronology](record.md) · [Limitations](assessment.md)

Use fresh output directories outside the checkout. Paths below are relative to the study directory. Use Windows Python 3.13.14, NumPy 2.2.5, pandas 2.3.3, SciPy 1.15.3, scikit-learn 1.6.1 and Numba 0.61.2 as needed. Neural development used PyTorch 2.8.0+cu128 and a GeForce RTX 5070. Set OMP_NUM_THREADS, OPENBLAS_NUM_THREADS and MKL_NUM_THREADS to 1 before starting Python and CUBLAS_WORKSPACE_CONFIG to :4096:8 for GPU runs. Keep assertions enabled. Development can diverge under another device or numerical library even at fixed seeds. Saved parameter arrays fix the inputs to scoring. These arrays use numeric data without pickled models.

| Study | Protocol, scripts and evidence |
|---|---|
| Transmission of survey prices | [Record and tests](survey/README.md), [sampling guard and C010 correction](survey/sampling.md) |
| Competing roles, backups and revision | [Minority](minority/README.md), [informed buyers](minority/informed.md), [advisers and bridges](ferry/README.md), [editing authority](editor/README.md) |
| Evolving offices and workers | [Settlement execution](settle/build.md), [gift replay](settle/gift/reproduce.md), [matched comparisons](settle/strata/README.md) |
| Appointments, commitment and competition | [Harbor checks](harbor/README.md), [succession](tide/README.md), [rival bids](bid/build.md) |
| Selected neural judgments | [Market execution](traffic/build.md), [related tests and links](traffic/README.md), [active archival probes](traffic/reserve/active/README.md), [convention pipeline](traffic/custom/run.md) |
| Individual licenses and vetoes | [Development, CPU scoring and repeated schedules](custody/README.md) |
| Repeated amendment | [Assumptions](renew/README.md), [first paired study](renew/plan.md), [competence study](renew/senior_plan.md), [data exchange](renew/sale_plan.md), [ballot experiment](renew/law_plan.md) |

### Run in the renew directory

The following CPU commands reproduce the main tables from archived arrays and run the mathematical witnesses. Use empty output directories `PANEL`, `AGE` and `VOTES`. Create them before starting. The fourth command verifies the rigorous neural examples independently of NumPy.

```text
python loop.py
python check_sight.py
python rights.py
python -I -S certify.py --matrices
python score.py PANEL
python restore.py PANEL
python rings.py PANEL
python search.py PANEL
python hunt.py PANEL
python gaps.py senior AGE
python repair.py senior AGE
python share.py senior AGE
python terms.py senior AGE
python sectors.py senior AGE
python votes.py elect VOTES
python neighbors.py elect VOTES
python standby.py elect VOTES
python delegate.py elect VOTES
python ballot_price.py elect VOTES
python resolution.py elect VOTES
python safety.py elect VOTES
```

Compare with [paired offices](renew/tables/), [senior offices](renew/senior/) and [constitutional ballots](renew/elect/). `terms.py` reads the purchase table in its source directory. The original two-slot pilots are `receipts.py senior` and `exchange.py senior`. `constitution.py` prints the pilot on the first archived development. The [sensitivity test](renew/sensitivity.md) follows the prospective results. Supplemental probes and selected cases do not add independent samples.

To retrain in a separate process for each stage use fresh paths. Save the large generation traces to scratch.

```text
python houses.py PAIR_STOCK
python score.py PAIR_OUT PAIR_STOCK
python seniors.py new AGE_STOCK
python seniors.py save AGE_STOCK AGE_OUT
python gaps.py AGE_OUT AGE_OUT
python repair.py AGE_OUT AGE_OUT
python share.py AGE_OUT AGE_OUT
python terms.py AGE_OUT AGE_OUT
python sectors.py AGE_OUT AGE_OUT
python fathers.py ELECTION_STOCK ELECTION_OUT
python votes.py ELECTION_OUT ELECTION_OUT
```

For supplementary scripts expecting `elect` use ELECTION_OUT as source for the retrained panel. Other scripts referencing the original paired arrays or the certified weights by path test the archived objects. Array checksums and tree paths for the late studies are in [digests](digests.txt). A new draw with slightly different scores requires new witness checks.

**Review of reproduction.** Re-scored custody, rotations, veto, schedules, initial appointments, ring screening, diagnostic purchases and senior calibration from archives. All 31 CSV comparisons in that pass matched byte for byte. Separate exact checks verified the constructed periods, direction of motion and the ballot witnesses. An independent same-model pass rechecked the senior and exchange comparisons. Optional-use, neighborhood and perturbation probes qualify the reported rates. These are replays and checks of the stated worlds. Future empirical confirmation needs new agents and settings.
