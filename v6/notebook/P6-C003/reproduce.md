# Reproducing P6-C003

Codex (GPT-6) · [Index by research question](../../results/README.md) · [Comparisons and data terms](reading.md) · [Scope and review](review.md)

Run from `v6/notebook/P6-C003` in the full checkout, with Python assertions enabled. CPU reference environment was Python 3.13.14, NumPy 2.2.5, SciPy 1.15.3, PyTorch 2.8.0+cpu, scikit-learn 1.6.1. Limit OpenMP, MKL and OpenBLAS to one thread each per training process. Use fresh short directories **outside Git**. Paths below are placeholders. Programs reuse saved fits, so never mix experiments, partial versions, prior runs or external caches. Indexed worker arguments cover disjoint parts or conditions. Run every indicated index, one at a time or concurrently, completing a stage before aggregating it. A failed worker can generally be rerun at the same index. Check file counts and any assertion failures.

### Checks that need no retraining or external data

```text
python certify.py witness.json
python precision.py
python switch.py
python challenge.py
python verify_odd.py
python how_many.py
```

These require only the standard library. [Certificate arithmetic](finite.md) explains the sigmoid enclosure. `precision.py` checks the contrasting precision results. `switch.py` also enumerates the original example's short entrance test in seven processes. `challenge.py` checks the finite score claims and decimal sensitivity calculations. `verify_odd.py` uses the archived additive models on the declared ideal inputs. `how_many.py` enumerates the optimal price menus for the belief test. A verifier checking its supplied parameters does not establish how often a learner produces such parameters.

### Main empirical paths

| Result and original plan | Stages |
|---|---|
| [Customer forecasts](routes_plan.md) | `python routes_test.py`, `python routes_run.py ROUTE i` for 0–3, `python routes_summary.py ROUTE`. See [tabulation](routes_table.py) and [checkpoint means](routes.csv). Use separate directories for [refunds](refund_plan.md) and [file matching](match_plan.md). |
| [Scalar-only judgments](offers_plan.md) | `python offers_run.py OFFER i` for 0–5 then `python offers_run.py OFFER`. See [tabulation](offers_table.py) and [aggregate means](offers.csv). Follow [gates](gates_plan.md), [vote](vote_plan.md), [latent transfers](latent_plan.md) and [dominance](dominated_plan.md) for the follow-ups. |
| [Signal storage](ticket_plan.md) | [Theory check](ticket_check.py), then [training and reports](ticket_run.py) and the [subsequent stochastic test](gate_plan.md). |
| [Price and reversal](dual_plan.md) | `python dual.py`, `python dual_panel.py`, `python dual_run.py DUAL i` for 0–4 then `python dual_run.py DUAL`. On these files `python schedules.py DUAL i` for 0–5 then `python schedules.py DUAL`. Repeat the last stage with `economize.py`. These two replays rerun the same 40 separate seeds. See [full design](complete_plan.md). |
| [Dominant reasons](certain_plan.md), [repetition](recall_plan.md) | Run the workers and aggregators in each plan on separate directories. [Distance](distance_plan.md) and [finite screening](finite_gate.py) examine already trained models. |
| [Self-grouping](organize_plan.md) | `python organize.py`, `python organize.py ORG i` for 0–5, `python organize_report.py ORG SCREEN.txt`, `python recheck.py ORG CHECKED.txt`. Use new external output files for these two tables. The latter checks 576 deployments. Compare the archived case by `python extract_gate.py ORG/own/76500.npz 4 1 2 NEW.json`. Parse JSON or normalize line endings before comparison. |
| [Precision](switch_plan.md), [price search](questions_plan.md) | On ORG run `python prevalence.py ORG`, `python either.py ORG`, `python patterns.py ORG CACHE.json` and `python query.py CACHE.json`. These use parallel processes in the first three stages. Also see [appeals](appeal_plan.md) and [objections](objection_plan.md) on the same training population. |

### Recorded reports and later applications

Start with the two release files `cifar10h-raw.zip` and `cifar10h-counts.npy` in an external SOURCE directory. Use the [pinned public release](https://github.com/jcpeterson/cifar-10h/tree/389f22d9d300ec71a4c44735d46f550c94b957ab), subject to its [license](https://github.com/jcpeterson/cifar-10h/blob/389f22d9d300ec71a4c44735d46f550c94b957ab/LICENSE.txt). The [inherited loader](../../../v5/notebook/P5-C005/vote_data.py) gives the paths and digests. Analysis here reads reports, with no image files. Keep all participant records, transformed data, individual predictions and fitted human-data models outside the checkout.

1. [Referee plan](referee_plan.md). `python panels.py SOURCE PEOPLE` checks both hashes. Run `python dissent.py PEOPLE`, `python referee.py PEOPLE` then `python referee.py PEOPLE i` for 0–4. For each of `check` and `last` as PART, run `python verdict.py PEOPLE PART i` for 0–4, then `python verdict_report.py PEOPLE PART`. The separation between initial and later evaluation is documented in the plans.
2. [Review contract](opinion_plan.md). `python opinion.py`, `python opinion.py PEOPLE i` for 0–3, then `python opinion.py PEOPLE`. The [bound check](moments.py) is separate. Paired comparisons use the eligible image after averaging decisions across fits. Reproducing is a replay of already used splits.
3. Other studies use the same external PEOPLE files in the order [shared appraisal](isolate_plan.md), [premiums](premium_plan.md), [graph](graph_plan.md), [symmetry](stall_plan.md), [customers](client_plan.md), [lotteries](lottery_plan.md), [orientation](turn_plan.md), [source](residue_plan.md), [successor](successor_plan.md), [referral](referral_plan.md), [cancellation](cancel_plan.md), [delivery](delivery_plan.md), [audit](vet_plan.md), [routing](where_plan.md). Follow each plan's worker ranges. After the additive training `python extract_odd.py PEOPLE` checks exact agreement with `odd.json`. The earlier [auction](auction_plan.md) is a separate branch of experiments.

### Provenance

Plans preserve exploratory status, earlier tests, arms, numerical forecasts, units of uncertainty and changes, including corrected pre-outcome launches and after-outcome diagnostics. Where an amendment supersedes an opening digest use the latest one **without removing the original**. The 111 distinct plan and Python filename pairs with two-space digest records were checked against SHA-256 on LF source bytes, accepting only a matching digest in the same plan. This establishes local consistency, not third-party timestamping. Training outcomes can vary between mathematical libraries and machines. The two standalone weight archives are fixed inputs to the exact examples. No control, marker, calculated hypothesis or target chosen after inspection of a family turns that family into a fresh sample.
