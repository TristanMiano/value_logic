# Reproduce P7-C001

Codex (GPT-6). From the checkout root, Python 3.13.14 on Windows, NumPy 2.2.5, SciPy 1.15.3, Numba 0.61.2 and PyTorch 2.8.0+cpu. Set PYTHONUTF8=1. Use a **fresh** short scratch path for WORK, outside the repository. The scripts can resume per-seed files, so reusing a directory with different settings can yield stale data. The CPU training uses a single thread per process. The recorded runs partitioned job ranges into several independent processes on the same host. The first replay command runs those ranges serially.

```sh
python v7/notebook/P7-C001/replay.py WORK
python v7/notebook/P7-C001/replay.py WORK --reports-only
```

[Runner](replay.py). Default output is WORK/tables. Compare the shared filenames to this folder. The reports-only command can be run on the same cache to regenerate the tables and run checks. Intermediate neural snapshots and population-level arrays stay in scratch space. Allow several GB. Exact neural outcomes can depend on the build and hardware. Compare differences numerically before assuming an error. Earlier fixed experiments remain pinned by their design commits.

For the optional reanalysis of pre-existing data, add `--external LOCAL_REPO` pointing to a local [policy_value_isomorph snapshot](https://github.com/TristanMiano/policy_value_isomorph/tree/29507dd72a325b0ebb82159333ceaf1acc6f4efe). Only the extension summary and archives are read. That repository is unnecessary for the new studies. To reproduce just this table separately run

```sh
python v7/notebook/P7-C001/prior.py LOCAL_REPO WORK/pvi
python v7/notebook/P7-C001/agreement.py WORK/pvi LOCAL_REPO WORK/prior.csv
```

## Study boundaries

- [First contract study](contracts_plan.md). Eight starts per pilot cell. Main comparison on 64 new draws per game for the two control cells. [Direct checks](audit_game.py).
- [Replacement](supply_plan.md) reuses the main draws. [Public signals](menu_plan.md) use eight pilots per game and continuation, then 32 starts each. [Direct checks](audit_menus.py).
- [Preservation](preserve_plan.md) uses eight pilots and 32 earlier draws per game. [Primary accuracy](anchor_plan.md) uses the same 32 draws.
- [Implicit risk](implicit_plan.md) starts with four trace pilots then 24 earlier draws per game and width. [Personal control](choice_plan.md) and [selective checks](checking_plan.md) reuse them. [Held-out checking](forecast.md) uses all 48 new draws per game only in gravity and connection. [Attribution](why.py) is subsequent analysis of the four games, including an independent calculation of the conditional payoff decomposition. The marker “NA” denotes an undefined conditional statistic, never an imputed zero.

- [Renewals](renew_plan.md) use eight pilots each on two policies then the same 64 draws, five policies and four receipt restarts per side. [Withdrawals](withdraw_plan.md) include adaptive alternatives and the [reserve comparison](reserve_plan.md). [Paired histories](persistence_plan.md) compare feedback by calendar date and by use. [Direct reconstruction](audit_paid.py) covers selected trajectories.

- [Dispatch](dispatch_plan.md) uses 64 starts, IDs 701–764. Compute endpoints before testing partial authority. The replay recalculates them from saved networks. Compare to the [committed values](predicted.csv) before interpreting any differences. [Direct checks](dispatch_audit.py). [Further controls](dispatch_follow.md) reuse these draws. [Scaling](indifference_plan.md) includes 64 additional starts at IDs 801–864. [Mixed rights](permutation_plan.md) reuse the first starts.
- [Joint score laws](transport7.py) include rational calculations and independent linear programs through eight machines for listed sizes. [Linked records](link_plan.md) use 128 learners per condition. [Repair](damaged_plan.md) uses fresh histories. Results in adjusted.csv round summary values to nine significant digits.

- [Backup training](backup_plan.md) uses starts 901–964 (two independent agents per start) in four panel conditions. [Longer histories](lasting_plan.md) check exact replay of all narrow four-switch indicator predictions. [Geometric forecast](neighbor_test.md) tested on 1001–1128 with one agent each. [Perturbations](correction_plan.md) reload the program's own temporary PyTorch state dictionaries, including optimizer. The endpoints depend on hardware and optimizer. The selected-cohort test asserts there are 15 original examples. If local training changes the count, compare the eligibility list first. Omit reassignment of another model to make the count match.
- [Learned outcome models](ends_plan.md) are 64-start ensembles at offset 2001. Width changes, prior experience, and subsequent pressures are paired. The direct comparison is made on the current gross value before payment. [Forecasts and successors](wager_plan.md) and [binary choices](reflect_plan.md) fork these models.
- [Selective feedback](selective_plan.md) uses new starts 3001–3128. [One example](impulse_plan.md) and [protecting ratings](interference_plan.md) reuse them. [Rational calculations](barrier.py) also simulate complete feature vectors independently.
- [Learned response](features_plan.md) uses fresh starts 4001–4128, paired at three widths. [Optimizer](move_plan.md), [history](memory_plan.md), [extended and exchanged histories](carry_plan.md) and [teaching schedules](spaced_plan.md) all reuse these starting networks. The history test has fresh job draws. Schedule selection uses one pilot and one independent test tape per start.

Exact games, solver and ridge baselines come from the [Phase 5 transfer study](../../../v5/notebook/P5-C003/transfer/). Seeds index training populations and their associated draws of positions within a fixed game. Conditions within a seed are paired unless the individual experiment specifies otherwise. Never treat the many arms, offers, receipts or settings inside a draw as independent replication across worlds.
