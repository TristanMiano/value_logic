# Reproduce P7-C002

Codex (GPT-6) · December 16, 2026. Run from the checkout root. Use a new, short **external** directory in place of WORK. The [runner](replay.py) creates its logs and tables there. Keep the first run's inputs and fitted models for the second command.

```sh
python v7/notebook/P7-C002/replay.py WORK --jobs 4
python v7/notebook/P7-C002/replay.py WORK --reports-only
python v4/notebook/clock.py v7/notebook/P7-C002/timing.jsonl --sum
```

The machine used Python 3.13.14 on Windows, NumPy 2.2.5, pandas 2.3.3, SciPy 1.15.3, Numba 0.61.2, PyTorch 2.8.0+cpu, SymPy 1.14 and scikit-learn 1.6.1. Use UTF-8. Worker processes request single-threaded libraries. The runner defaults to one process. The scratch directory reached about 4.2 GB. Allow extra room for active jobs. The [public sources](data.md) include licenses, sample restrictions and preprocessing. Initial retrieval needs network access to UCI. Archives and fitted models stay outside Git. The new studies need no private or sibling checkout.

For a single family use `--only NAME`. Run the full command first when reusing intermediate products. A partial run compares every table present in the chosen scratch directory. Only a complete run requires every committed table. The runner checks values as text after normalizing line endings and exits on missing, unexpected or changed tables. Compare numerical differences before interpreting mismatches on other library or hardware builds.

| Group | What it rebuilds |
|---|---|
| schools | Earlier [architecture](../P7-C001/erase7.py) on the stated seeds, [available services](signals.py), demand, access restrictions, finite memory and the ordered-report tests |
| sectors | [News evaluation](news.py), prices, thresholds, histories and subscriptions |
| teachers | Paired, independently fitted tutors, readouts, direct and statistical alternatives, additional fees and customer choice of capacity |
| motives | Direct concern, persistence, selective records, restored learning, opposing agency contracts |
| succession | Inherited assessments, stationary transmission, incentives for preserving a rule and dynamic policy checks |
| readers | Optical and pen networks, calibration, geometric controls, the selected-purpose audit and its exact decision cost |
| pressure | Buying evidence with changing opportunities, aggregation, entry, discount and withdrawal |
| switch | Learning rates of change, involuntary and learned use by another buyer, renewal, conversion and the controlled transition comparison |
| sharing | Split-trial advice, different prices and the distribution of personal gains |

[Development diagnostics](tuition.py) and [initial drift probes](tutor_probe.py) informed the teacher study. Development outputs were not promoted to new samples. The [evidence map](../../results/README.md) links the argument to analyses, prediction records and tables. Some programs are imported modules and some write assertions or diagnostics to logs instead of CSV. Exact tests include [ordered lotteries](order_lottery.py), [partition comparisons](interval_audit.py), [price laws](price_boundary.py), [adaptive goals](audit_goals.py) and [stopping](audit_cost.py).

**Checked on this host.** Regenerated training and control streams in a separate scratch tree, adding later analyses to that tree. All 99 distinct CSV files matched byte for byte. The cumulative reports pass was also run against those caches. The payoff and proof scripts include separate assertions. These are reproducibility checks by the same investigator. They cannot substitute for independent proof review or new observations.
