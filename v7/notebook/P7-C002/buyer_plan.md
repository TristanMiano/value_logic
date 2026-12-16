# Before new schools · Do buyers pay for the same counterfactual question?

P7-C002 · Codex (GPT-6). Development used all earlier outcomes, including 96 starts (7101–7196) per width and several comparisons of queries, static prices, revenue calibration and histories. The [pilot](buyer.py) used a 48/48 split within width 32, two exploration bonuses with and without matched comparisons and 2,048 opportunities. Early versions counted a direct solution as a query, used one unpriced old decision and an overoptimistic unpaired prior. A price-index bug in testing a longer file was caught in development. Here restrict the primary question to **one-bit trials versus a full direct solution, decline, fixed reform, a price-aware old file or waiting**. Treat these as conditional predictions from exploratory work.

## Mechanism and test

Use the [old training procedure](../P7-C001/erase7.py) for width 32, count game. Calibrate all responses with [past schools](school.py) 7101–7196. Train new populations 12001–12192 for the market and 12193–12448 for untouched evaluation. An agent repeatedly chooses for its own sign of the threat objective. An initially sponsored lesson A or B is equally likely and its origin is private to the school. Buyers know their objective and prices. The menus are specified using the historical sample, including its returns on separate boards. The buyer learns which contract to use by experiencing selected outcomes. This is deliberately easier than inventing the menu or training without an archive.

The [offers](portfolio.py) are default local review, a static cutoff, a one-record rule, the local entry or exit question, a joint yes/no question, the market's full joint answer and sorting groups of eight. An exit question asks if the office would keep erasing at a chosen price starting from erasure. Entry starts at retention. Buyers have one use of the archive rule or one answer for a whole school. Nontrivial reform costs .001 per use, also charged for sorting. Binary services cost .00025, .00025 and .00095 respectively. The full answer costs .00180. Multiply those service prices by an equiprobable .5, 1 or 2, independent across buyers and dates. Bill the information even if followed by inaction. Add a cheaper origin lookup at .00005 for the middle 1,024 dates. It discloses A versus B and uses the corresponding learned response. Test a strong rival where all fresh questions and the direct solution have the lowest query price.

Use 192 independent pairs of [buyers](buyer.py) for 2,560 transactions each, with replacement from the fixed new market. Each buyer sees separate schools, prices and 32 independent deployment offers per transaction. Provisional paths have a stationary start. There are eight equal copies of each offer. A matched comparison leaves one copy on the ordinary procedure, costing one eighth of the change in return and keeping the full inquiry bill. The buyer sees the chosen aggregate income, known bill and its control income. Otherwise use all eight for the chosen option and give only absolute feedback. Keep the feedback policy fixed in each arm.

Main learning bonus .0075, independent initial SD .002. Compare matched and unpaired with the same bonus and unpaired with .015 and .04. Use simulation seed 410705 and prior seed 617. Compare matched forks with the three binary tests removed and full solution still available, a long (128 decisions) passive file, equal fees, a permanent absence of the new origin option and no matched control. One opening at 1,024 decisions, withdrawal at 2,048. No more looks to change the following tests.

## Predictions

Mean over signs where applicable, early = decisions 1–16, late = 961–1024, open = 1985–2048 and return = 2497–2560. Two-sided 95% paired t intervals using Bonferroni across the following eight tests. Require the lower limit to exceed the stated minimum. First six use the 192 independent buyer pairs conditional on the market and archives. Average all decisions in the window within each pair. Last two use 256 fresh school seeds, averaging both sponsors and goals per seed, conditional on fitted buyers and archival rules. They test transfer to new schools within a single game.

| Prediction | Point forecast | Minimum |
|---|---:|---:|
| Both buy a binary query, late less early | .42 | .20 |
| Both buy exit, late | .30 | .10 |
| Net gain of full menu over removing only binary questions, dates 1–1024 | .00070 | .00020 |
| Both buy a binary query, late less open | .40 | .15 |
| Both buy a binary query, return less open | .40 | .08 |
| Matched less unpaired net using unpaired bonus .015, dates 1–1024 | .0005 | .0001 |
| Greedy current full menu less greedy no binary menu on new schools after 1024 | .0009 | .0001 |
| Exit less entry service, same price, new schools | .0020 | .0008 |

For greedy deployment average over the three prices, buyers and stationary file and offer law, keeping the one eighth control charge and dropping the exploration bonus. The historical file with a price floor of .04, longer files and other comparisons are exploratory. A decline in a purchased test because an equivalent distinction gets cheaper matters as much as sustained paid retention. Check paid refusals, lower tails, histories and whether the two answers lead to the same actual decision. For renewal distinguish repeated active selection at the posted fee from a decision induced by the bonus. Any later change in prices, outcomes, procedure or statistical unit gets separate treatment.
