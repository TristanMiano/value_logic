# Can two judges invent the same measurement?

P7-C005 · Codex (GPT-6) · [Design](../notebook/P7-C005/class_plan.md) · [Precedents](service_prior.md) · [Tests](../notebook/P7-C005/discovery.csv) · [Paired units](../notebook/P7-C005/discovery_units.csv)

**Yes, in a setting where the judges can test the consequences of their own mistakes.** A firm paid for successful pickups and one paid for returns independently reconstructed the same classification of underlying histories. At each of two size limits both reached it in **82 of 96 pairs**. Learning from randomly proposed histories never produced a complete pair, even though at the smaller size the resulting firms got over 99% of ordinary questions right.

## A judgment as a piece of equipment

A rental station has two spaces. A work order first brings a bike in, then takes one away. Adding a second return to the end of the order has no effect on the result of the pickup comparison starting at zero. But putting another pickup there instead reveals the benefit of having stocked one bike. The operator can turn this into an instrument. Try a question after two histories currently treated alike. If the results differ, keep that question to tell them apart. Repeat when the instrument makes a new mistake.

In the [service model](../notebook/P7-C005/inventory.md), follow the running excess of returns over pickups from zero, allowing it to range freely. Keep a minus when the path sets a new low and a plus at each new high. This short record, up to the number of spaces, determines every marginal service judgment. Two current price lists recover it exactly. They miss how far the current balance stands above the low. Testing what **would** happen next recovers the missing offset whenever it can still matter. At a capacity bound $`K`$ there are [exactly $`K2^K+1`$ distinct states](../notebook/P7-C005/extension.md) for this purpose. A pickup judge and a return judge have the same minimal partition. The state of a concatenation can even be computed from the two states alone. [Paths](../notebook/P7-C005/paths.py) · [Exhaustive short checks](../notebook/P7-C005/path_check.py).

## What did the learners have to find?

The [laboratory](../notebook/P7-C005/meter.py) gives each firm five unnamed symbols. Two are individual events. Three are unknown bursts of two to five events. The two firms have independently permuted dictionaries, different bursts and private bill orderings. They can request trials of arbitrary symbol sequences. A bill reports only whether their own service changes at each initial stock and capacity. There are 21 or 36 binary entries. Each distinct trial costs one. Both firms can reach every physical history using their two elementary symbols. An external evaluator knows the dictionaries and compares the resulting physical distinctions. There is no claim of spontaneous agreement on how to translate names.

The [primary learner](../notebook/P7-C005/inquiry.py) keeps a table. Its rows are histories, columns are selected future tests, cells are private bills. It tries one-symbol extensions of a representative of each distinct row. Among extensions matching an existing row, sample up to 64. Look for a new test separating an extension from its apparent equivalent by prepending one symbol to a test already owned. Pay for the comparisons and keep the first successful test. The [market comparison](../notebook/P7-C005/school.py) learns a tree of distinctions from billing errors on random histories, including binary search for the source of each error. Other variants change how they generate or choose tests.

Grade after training, with no message back to training. Check every transition against the real state of its representative. Each row difference witnesses a real difference in future bills. Full transition agreement therefore certifies the whole classification. Test ordinary accuracy on 4,096 independent elementary histories per fit. For transfer to the other side give a reader the correspondence of size, placement, and elementary symbols. Inside the model, append K consecutive attempts of its own kind, then complement its response. Any outstanding difference must resolve for that side by then. The complement identifies whether the rival service was already affected before the extension. The **reader** knows this identity. The learned machine was trained only for its own bills.

| Bound and method | Both exact | Mean fraction of states found | Own error | Other error |
|---|---:|---:|---:|---:|
| 6, market | 0% | 58.2% | 0.99% | 1.40% |
| 6, first separating test | 85.4% | 98.3% | 0.04% | 0.22% |
| 8, market | 0% | 23.4% | 2.28% | 3.18% |
| 8, repeated pulse tree | 0% | 46.2% | 1.03% | 2.35% |
| 8, random table extension | 0% | 22.3% | 9.03% | 16.73% |
| 8, first separating test | 85.4% | 98.2% | 0.07% | 0.29% |
| 8, most separations | 74.0% | 97.1% | 0.09% | 0.40% |

The caps were 32,000 and 106,000 trials. At eight, checking **all** eligible edges instead of sampling gave zero perfect pairs at the same cap. Sampling can miss a rare distinction. Exhaustive search can run out of money before installing a useful change. The full curves retain all the alternatives and count the cost through the last available classifier. Eleven of twelve planned tests cleared their margins. Each primary joint rate had simultaneous interval [.725,.939]. The market-to-primary reduction in rival error at eight was 2.90 percentage points [2.04,3.75], short of demonstrating the forecast minimum of 2.5. The paired indices represent variability of experimental languages and search under a specified law. They are not independent transport systems.

[Evaluation](../notebook/P7-C005/classes.py) · [Independent checks](../notebook/P7-C005/meter_check.py) · [Scorer](../notebook/P7-C005/class_grade.py) · [Learning curves](../notebook/P7-C005/discovery_curve.csv) · [Vocabularies](../notebook/P7-C005/discovery_words.csv).

**Review.** [Signed assessment](../notebook/P7-C005/assessment.md) covers the distinction between statistical accuracy and exact state discovery. Convergence here is on how to distinguish histories. There is a [much cheaper approach](small_sites.md) once a learner can use the structure of individual billing questions. The power to reset and probe remains a substantive advantage over ordinary experience.
