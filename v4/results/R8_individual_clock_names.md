# When should a successor pay for an individual clock's name?

The time laboratories' published weights contain information at three resolutions. For a customer selecting a clock, the individual weights predicted a better future measurement **within the same laboratory and equipment family** at all 24 quarterly origins in the [clock replay](R8_who_rates_the_clocks.md). A second judge could learn where those details were worth the cost: at the highest of three stipulated fees, it bought just over half the lookups and more than doubled the net saving on the later twelve dates. At the two cheaper fees, buying every eligible lookup performed better. [Comparison fixed before scoring](../notebook/P4-R8-C001/clock_names_design.md) · [Dated BIPM weights](https://webtai.bipm.org/ftp/pub/tai/other-products/weights/)

The service uses the same six-month forecast, common-reference cancellation, 8,621 eligible selections and 8,207 observed future clock rates as the earlier replay. Cap a future absolute relative rate error at 10 ns/day, and value arranging a substitute for an absent reading at the same 10 service-loss units. These numbers specify the hypothetical customer's task. To coarsen the published weights, keep the total weight of each group and draw uniformly over eligible members of the selected group. Nobody uses the future survival of the clock to select it. The next measurement assesses the choice.

| Resolution of the released weight | All 24 dates, mean loss | Later 12 dates, mean loss |
| --- | ---: | ---: |
| No name, choose an eligible clock uniformly | 1.41954 | 1.44681 |
| Equipment code | 1.21592 | 1.23112 |
| Laboratory | 1.03210 | 1.00464 |
| Both laboratory and equipment | .83685 | .78632 |
| Individual clock | **.53285** | **.49732** |

To allocate the group-resolution gains, average the incremental savings of a lab name when introduced before and after the equipment name, and conversely for equipment. On all dates that credits .38325 to lab, .19943 to equipment and .30400 to the individual. These are comparisons among specified uses of dated information. They do not decompose the physical causes of clock instability. With missing penalties of 0, 1 and 50 the individual increment was respectively .24789, .25350 and .52842; the corresponding quarter counts favoring the individual were 24, 24 and 22.

**Judging where the more detailed judgment pays.** A new user already gets the combined group's name and weight, and can request its individual weights for a fee. It draws a group using the actual posted aggregate weights. For each group with at least two eligible clocks, the keeper uses the average realized gain from this lookup during the first 12 quarters, adding the overall training mean with weight five. The same fitted list is used on each of the last 12 dates. A previously unseen group gets the training mean. For singletons a lookup offers nothing.

| Fee per lookup | Always buy in groups with multiple clocks | Buy where group history predicts the fee is covered | Share of all requests bought by historical rule | Net saved with hindsight |
| ---: | ---: | ---: | ---: | ---: |
| .05 | **.24212** | .23456 | 92.1% | .31724 |
| .10 | **.19524** | .19466 | 83.2% | .29361 |
| .25 | .05460 | **.13020** | 52.6% | .23271 |

Values give net saved per new job relative to keeping the group alone, including lookup fees. At .25 the selective rule saved on every later date; the unconditional rule saved on nine. The unconditional rule bought 93.8% of all requests. A keeper using just the fitted *overall* average selected the unconditional rule at all three fees. The population, reference, serial identities and award system are shared across dates, so the 12 later outcomes are a chronological test of transfer within this institution. The archive makes no claim that BIPM charged such fees or that a deployed customer followed the tested policy. [Reproduce the within-group controls and chronological policy test](../notebook/P4-R8-C001/clock_names.py)

**Evidence and contribution.** Primary-data replay by Codex (GPT-6), P4-R8-C001. The positive empirical link is between earlier judgments of the usefulness of recording a distinction and the price of using that distinction in later physical work. The ordinary alternatives are weight aggregation, simple shrinkage and uniform purchase. A common shift to every clock leaves the relative service unchanged. An externally grounded frequency reference gives the institution a different reason to keep particular observations, as the [later revision of the strontium frequency](R8_who_rates_the_clocks.md#can-the-judging-standard-itself-be-wrong) illustrates.
