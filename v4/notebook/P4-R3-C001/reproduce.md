# Reproducing W3

Run the commands from `v4/notebook/P4-R3-C001`. The cycle used CPython 3.13.14, NumPy 2.2.5, SciPy 1.15.3, SymPy 1.14.0, NetworkX 3.4.2 and openpyxl 3.1.5. A fresh environment can install the packages with

```text
python -m pip install numpy==2.2.5 scipy==1.15.3 sympy==1.14.0 networkx==3.4.2 openpyxl==3.1.5
```

For each entry below run `python` followed by the listed filename and any option. Each executable prints its results. [source_cache.py](source_cache.py) checks the published bytes or byte range against the SHA-256 digest specified by the calling script and caches them in the system temporary directory under `value_logic_w3_c001`. The numerical inputs, original publications, assumptions and units are linked in the [result index](../../results/README.md#w3-local-supersession-and-changes-of-ontology). The largest inputs are two compressed tensor fields of approximately 66 MB each, read by range from the Zenodo archive. Rerunning a failed download also refetches interrupted or damaged cache entries. Each verified download is published to the cache atomically. A digest mismatch in freshly downloaded bytes requires reconciling the source version.

| Question or source | Executable files |
| --- | --- |
| Local prescriptions, archive choice and future tasks | `local_rules.py`, `dated_tags.py`, `panel_game.py --census`, `future_checks.py` |
| Future-use phase counter, finite and general mathematical receipts | `phase_counter.py`, `arithmetic_receipts.py`, `cube_workloads.py` |
| Named rosters, exchangeability and exact dual certificates | `roster_extension.py`, `roster_growth.py` |
| Direct service exchange, funding, dated routes and action menus | `value_calibration.py`, `research_returns.py`, `route_deadlines.py`, `action_menus.py` |
| Clocks, ratio definitions and simultaneous optical paths | `clock_ratios.py`, `rocit.py`, `fiber_loops.py` |
| Continuous signed axes and purchase of measurements | `axis_lifts.py`, `axis_actuation.py`, `director_data.py --full`, `director_acquisition.py`, `axis_designs.py --later`, `director_review.py`, `director_transfer.py`, `review_game.py` |
| Color standards, reflectance and fluorescence | `metamers.py`, `light_probes.py`, `lamp_transfer.py`, `lamp_contracts.py`, `lamp_choices.py --contracts` |
| Blinded material names and later lamp orders | `material_dictionary.py`, `paid_lamps.py`, `lamp_policy_transfer.py` |
| Census occupational conversion and selective filing | `bridge_audits.py`, `occupation_bridge.py`, `code_survival.py`, `selective_recoding.py` |
| Two Delft Bell runs, with the herald handling stated for each use | `bell_prices.py`, `action_menus.py` |
| Six Global CMT monthly archives and six US-attributed comparison fits | `source_tensors.py`, `tensor_catalogs.py` |

`clock_ratios.py` uses printed ratios. `rocit.py` extracts tables from the deposited LaTeX source. `spectral_data.py` and `source_cache.py` are support modules. The code distinguishes exact finite and integer checks, floating-point optimizers with the specified tolerances, and descriptive comparisons of archived measurements. A successful replay does not establish a physical rate bound or the accuracy of a future model.

From the repository root, `python v4/notebook/clock.py v4/notebook/P4-R3-C001/timing.jsonl --sum` reproduces the timing total. The [record](record.md) identifies checks chosen before and after inspecting their predecessors.
