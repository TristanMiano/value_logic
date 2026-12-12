# Reproducing P5-C001

[Research record](record.md) · [Results and proof map](../../results/README.md) · [Scope assessment](assessment.md)

The [replay driver](replay.py) invokes each program in a fresh interpreter. Run from the checkout root with Python 3.13.14, NumPy 2.2.5, SciPy 1.15.3 and pandas 2.3.3 for the recorded environment. Keep assertions enabled. Scripts print the checks and table entries. They require no customer accounts or credentials. Example commands for an isolated Python environment follow.

```sh
python -m pip install numpy==2.2.5 scipy==1.15.3 pandas==2.3.3
python v5/notebook/P5-C001/replay.py --only division pricing_routes outcome_contract
python v5/notebook/P5-C001/replay.py
python v5/notebook/P5-C001/replay.py --data PATH_TO_ABILITY_CSV PATH_TO_WEATHER_ZIP
python v4/notebook/clock.py v5/notebook/P5-C001/timing.jsonl --sum
```

Without arguments the driver runs 26 local programs. With both files it runs all 34. The final replay on the recorded inputs completed with 34 zero exits. A zero exit is a calculation check, not independent validation of the written proofs or evidence of field use. Floating-point details may differ by library and machine. For the original tables use the indicated default seeds, sample sizes, split definitions and file versions.

## Archived inputs

Keep the public files outside the repository. Use the unmodified [SAPA ability CSV](https://cran.r-universe.dev/psychTools/data/ability/csv) ([documentation](https://search.r-project.org/CRAN/refmans/psychTools/html/ability.html)) and the [ASA Data Expo 2018 ZIP](https://ww2.amstat.org/sections/graphics/datasets/DataExpo2018.zip) ([description](https://community.amstat.org/stat-computing/data-expo/data-expo-2018)). The scripts verify these SHA-256 digests before scoring. Calling one of the archive programs directly without paths attempts to fetch its inputs. An upstream revision requires identifying the original bytes or labeling a new analysis separately.

| File | SHA-256 |
| --- | --- |
| ability.csv | `da31aed20d358321431402eaa93ff33d11e62f9670de570e526f9f15dfbe534a` |
| DataExpo2018.zip | `a8770afcb9f5f41c6363a5092a3bbe9a1d003a92b61085bc0df5e7325f3797ea` |

The [weather design](weather_plan.md) at `1d731dae` and [item design](items_plan.md) at `62fdc6b2` precede scoring. The [first aging design](aging_plan.md) at `f2846b16`, [second schedule](repeat_plan.md) at `57e4f68b` and [network comparison](network_plan.md) at `7b1c4366` likewise specify particular prospective calculations. Later stress tests, repairs and uses of these files are exploratory. The weather archive and the item data contain observations. Buyer behavior, institutional rights, payoffs and hypothetical sample sizes are modeled. The programs report aggregates.

## Which program produced each comparison?

Names below omit `.py`. Pass one or more names after `--only` for a subset. Include both paths with `--data` for archive programs.

| Question | Programs |
| --- | --- |
| Assignment, pilot, memory | `selection`, `purchases`, `records` |
| Advice and ordinary dispatch | `offer_checks`, `offer_log`, `benchmark`, `selection_pressure` |
| Learning by buying, opposed users, protected trials | `reversal_feedback`, `paired_learning`, `trial_budget` |
| Panel learning, category changes, priorities and aging | `panel_market`, `split_market`, `validate_market`, `delegation`, `aging_test`, `repeat_survey` |
| Market connections and powers of inspection | `network_check`, `network_price`, `network_test`, `network_root`, `private_stakes`, `hidden_skills` |
| Supplier pricing, division of knowledge and incentives | `seller`, `division`, `pricing_routes`, `outcome_contract` |
| Forecast archive | `weather_panel`, `weather_test`, `weather_pool`, `weather_defaults`, `weather_width` |
| Item archive | `item_tasks`, `item_choice` |
| Comparing trained decisions with realized benefits on both archives | `paired_prices` |

For the last program, the first three columns in each policy row are the decision estimate, actual gain and frequency of disagreement per thousand. The next five give standard errors of the three fee designs and the two outcome checks, followed by grid estimates and the fraction requiring settlements. The rows marked `ALL` reproduce the original sequence of masks. `PLAN` converts the integrated variances into required numbers of jobs. The reported precisions condition on the empirical laws.

The supplied [brief](../../BRIEF.md) is preserved as received (SHA-256 `8c4cbf68e517b2268cbc345183eb9e8de243fd8229ab9137cd4c861a43b9a123`). Its checks and estimates have their original provenance. The claim-by-claim evidence in [the map](../../results/README.md) states where the new work uses those proposals.
