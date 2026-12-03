# Reproducing the W8 comparisons

Run from this notebook directory in a checkout that includes the earlier W1, W2, W5 and W9 notebooks. The scripts import the original modules directly. The run used Python 3.13.14, NumPy 2.2.5, SciPy 1.15.3, pandas 2.3.3 and PyTorch 2.8.0 (CPU). Simulations use the seeds in the respective program. Exact tables, finite-population enumeration, numerical bounds, observational replays and stochastic training have different precision. The [assessment](assessment.md) and the linked result notes identify which applies.

## A short route through the main results

```sh
python pricing_reappearance.py
python recursive_prices.py
python routing_from_reservations.py
python routing_price_certificate.py
python counting_shared_receipts.py
python reading_apprentice_bids.py
python selling_a_second_price.py
python one_more_judge.py
python pell_work_menus.py
python pell_buyer.py
```

The first command prices all seven original judge societies. The next six go from an old physical game to a new wiring service and the cost of an identifying sale. The last three check whether more inherited confidence induces enough future testing and when a mathematical buyer should stop screening. For the geometry robustness experiment also run `python routing_without_a_legend.py`; for the two-price access and stopping checks run `python two_fees_one_archive.py` and `python certifying_the_wires.py`; for every acquisition-budget/fee pair run `python learning_the_wires.py`. Its trial count, and that of the error comparison, can be changed with `--trials`. A single BLAS thread is sufficient.

## Primary data

```sh
python field_trials.py --fetch
python field_keys.py
python crop_contracts.py
python solar_panels.py --fetch
python metrology_archive.py --fetch
python metrology_clocks.py
python clock_names.py
python clock_judges_elsewhere.py
python clock_spread.py
python metrology_seconds.py
python clock_witness.py
python voyage_rates.py
```

The field archive is the original BRIWECS deposit; the code verifies its SHA-256. The solar study compares monthly series using dated intervals and prints the semantic fingerprints. BIPM files are cached under the operating system's temporary directory. The cohort digest for the 24 clock origins is `9511cb233e94cadcea31e14c4c6861f69c1e3ec60f45f9325329fdf9af9b2832`; later reports beyond the studied windows can be added to the live archives. The voyage transcriptions and instrument-interval decisions are linked in the respective [historical](../../results/R8_the_voyage_rate.md) and [metrological](../../results/R8_who_rates_the_clocks.md) studies. These are primary measurements and records, with separate modeled decisions.

## Additional mathematical and physical programs

In each group run `python NAME.py` on each indicated program. The companion papers give the interpretation, tested parameters, bounds and literature.

| Question | Programs |
| --- | --- |
| Does the W9 board warrant custody or change future learning? | `workshop_records`, `a_second_workshop`, `inheriting_a_standard`, `excellence_limits` |
| What can prices of a judgment or its use disclose? | `pricing_a_judge`, `what_the_prices_resolve`, `recursive_prices`, `parity_customers`, `partial_names`, `two_names` |
| Can inherited charts change, and who selects a transmission convention? | `translating_workshop`, `rule_accounts`, `choosing_a_rule`, `account_classes`, `which_population`, `lineage_receipts`, `selection_of_conventions` |
| Can a workshop learn a new physical reference? | `reset_bench`, `reset_customers`, `stack_charts`, `passive_reference`, `one_more_lamp`. Use `reset_customers.py --all-coordinates` for the larger chart comparison. |
| Which customers finance a useful pilot? | `funding_a_test`, `funding_certificate`, `bundling_pilots`, `private_receipts`, `subscribing_to_pilots`, `voluntary_inquiry` |
| How long does its authority last, and can its publication cause success? | `lifetime_certificate`, `expiring_judgments`, `pricing_the_lifetime`, `one_more_judge`, `disclosure_and_noise`, `when_a_grade_changes_its_target` |
| What facts survive edited equations, pooled proof or chosen work? | `pell_handoffs`, `positive_pell`, `pell_demonstrations`, `composite_exams`, `pell_work_menus`, `pell_buyer`, `pell_witness_budget`, `pell_short_dialogue`, `pell_metered_receipts`. The exhaustive nonadaptive comparison uses `pell_work_menus.py --fixed-depth 12`; it takes longer than constructing and replaying the optimal adaptive tree. |

## Learned workers and scarce verification

```sh
python learning_custody.py
python successor_trades.py
python successor_critic.py --cache PATH_TO_TEMP_WEIGHTS
python native_prices.py PATH_TO_TEMP_WEIGHTS
```

Choose the same local temporary directory for the last two commands. The trainers generate their own synthetic receipts. They distinguish expected quotes from settled cash, train three fixed seeds, and evaluate held-out menus and physical interventions. The [custody design](learner_design.md) and [successor design](successor_critic_design.md) specify which information the agents receive. Training artifacts and downloaded archives stay outside Git.
