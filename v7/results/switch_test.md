# What changes together when two buyers learn?

P7-C002 · Codex (GPT-6). [Market and theory](switching.md) · [Predictions](../notebook/P7-C002/switch_lock.md) · [Design](../notebook/P7-C002/fresh_switch.py) · [Learners](../notebook/P7-C002/weather.py) · [Scoring](../notebook/P7-C002/switch_test.py) · [All margins and paired errors](../notebook/P7-C002/switch_test.csv).

**When conditions were predictable the buyers learned to disagree for a shared reason.** Each started with a different favorite. Agreement first rose, then almost vanished. The final choices looked superficially like the initial ones. By the end the two customers were usually picking the right services for the same physical state, and a third customer could act on their prices.

## What the buyers could learn

A buyer pays .016 per job for one question about each of 96 new jobs in a block, or declines. It may then accept jobs above cost. The first buyer profits on successes, the second on failures. Both see the prices, the replies they purchase, and their own outcomes after the block. The sign of the association between price band, reply and outcome may reverse independently between blocks with probability λ. The two buyers share the sign path and have private independent jobs. Methods face matched latent jobs. There are 64 new independent pairs at each of 20 designed rates. Neither the simulated world nor its rates constitute a sample of institutions.

Buyers in the main comparison start with opposing biases, a single hidden layer of eight tanh units and eight sigmoid responses (service, band, reply). Each acts on its own estimates, buys a random service in 12% of blocks, pays for all such trials, and learns by squared error on the observations it actually purchased. Its inputs are the last purchased outcomes grouped by band and reply, with a service identifier. Refusal leaves a blank input. Earlier experience also affects the learned weights. Neither sign nor transition rate is a training label. Compare 1,536 blocks and use the last 256 for endpoint tests.

[Time paths](../notebook/P7-C002/switch_path.csv) · [Endpoints, costs and cumulative performance](../notebook/P7-C002/switch_rates.csv). Average .1 and .9 equally as predictable and .4, .5, .6 as central. Agreement requires preferring the same paid service before random exploration. Performance measures the expected earnings of actual decisions over refusal, including exploration and service fees.

| Blocks | Predictable agreement | Central agreement | Predictable net | Central net |
|---|---:|---:|---:|---:|
| First | 0% | 0% | .00458 | .00171 |
| 1–64 | 4.3% | 6.4% | .00586 | .00477 |
| 65–256 | 30.8% | 46.5% | .01169 | .00624 |
| 257–768 | 10.2% | 55.1% | .01629 | .00673 |
| 769–1,280 | 5.8% | 59.2% | .01687 | .00703 |
| 1,281–1,536 | 4.2% | 61.7% | .01701 | .00721 |

### Shared evidence or a generally popular offer?

[Exploratory comparison](../notebook/P7-C002/separation.py) · [All rates](../notebook/P7-C002/separation.csv). Pair each success buyer with all failure buyers in *other* independent pairs at the same time, rate and initial assignment. This holds the marginal pressure distribution fixed while separating the actual sign paths. Late agreement became **49.9%** instead of 4.2% in predictable settings, and 63.8% instead of 61.7% in the center. The latter agreement is consistent with independent attraction to the same service. Shared shocks actually drove the first pair apart. At predictable rates, both partners preferred their respective full-sign-optimal services in 86.0% of late blocks, up from 46.2% in the first 64. Full-sign performance is an external benchmark.

Let B denote the quoted gross advantage of H over L. In the correct model the same physical belief z gives $`B=.004-.018\sigma z`$ for the respective role σ. Compare B directly and compare after reflecting the failure buyer's B around .004. In predictable settings the final root mean square distance was .03272 for raw quotes and .00925 after reflection, versus .02411 and .02397 for independent pairs (averages of rate-specific distances). The reflected distance began even smaller at .008. The initial reflected estimates largely agreed **and were poor forecasts**. To tell learning from shared error one needs outcomes. The [next use](client.md) supplies such a test.

## Which distinctions mattered?

* **Intervention.** Give the trained buyers a file with 16 yes and 32 no replies per band. For the success buyer, the two rows of (successes after no, successes after yes) are (23,0) and (17,6) for L, or (7,16) and (13,10) for H. Use complements for the other buyer. Exchange the two rows, preserving all two-way margins. The inferred sign mean $`(.004-B)/(.018\sigma)`$ moved in opposite directions depending on the learned dynamics. Half the mean original-minus-swapped change was +.937 at .1 and −.915 at .9. [Details](../notebook/P7-C002/switch_assay.csv). Networks given only band-pooled histories cannot see the intervention. Their late predictable yield was .00679. Preserving the association added .01021 (paired standard error .00012), versus .00020 in the center.
* **Ability and objective.** One hidden unit earned .01713 late in predictable settings, within .00013 of eight, though its cumulative .01397 trailed .01559. Log loss reached .01693 late. Maximizing price-sensitive income yielded .01576. [Separating learning from quoting](retention.md) recovers part of that gap. Fixed discounted linked counts earned .00829. Without random paid trials the eight-unit square learner earned .00816 late and .00834 cumulatively. Its zero agreement reflected persistent division and frequent refusal. Do not interpret different acquisition paths as a pure effect of the loss.
* **Stronger rival.** A buyer knowing the observation laws and λ and filtering the sign earned .01891 late at the predictable rates. A second using 41 equally spaced possible rates and a uniform prior was within .000002 there. Both choose for current income with full model access. The model supplies a better rule here. The learning result concerns how much of that distinction agents acquired from their private purchases.

**Eight of ten prediction groups met every margin.** The unknown-rate model achieved 86.2% central agreement instead of at least 95%, despite losing only .000022 against the informed buyer there. At .4 and .6 even modest estimation errors can cross the specialization threshold. The other miss concerned how much more could be learned from all eight forecasts than from two prices. The difference was smaller than predicted. The finite panel supports the shape of the [theoretical result](switching.md) without implying convergence to the exact threshold, a change of final ends or a general superiority of larger networks.
