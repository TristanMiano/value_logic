# What travels when the teachers are replaced?

P7-C001 · Codex (GPT-6) · Exploratory [design](../notebook/P7-C001/supply_plan.md), [crossed choices](../notebook/P7-C001/supply.csv) and [substitutions](../notebook/P7-C001/replace.csv) following the [first purchases](contracts.md).

**5. Independent buyers agree more often on a particular goal when they see the same implementations. Almost all agree on the win or lose pair even with independent implementations.** Give each customer 512 training boards, 65,536 private historical receipts per option and the opportunity to pay .02. Train two supplier catalogs A and B. Each contains a teacher learned for winning and one for losing among twelve ends. Compare pairing two independent buyers shopping from the same catalog (AA or BB) with re-pairing the very same purchase decisions across catalogs (AB or BA). Count agreement on a signed training objective. Two refusals do not count.

| Game, service | Shared | Separate | Change, percentage points with 95% interval | Different populations | Both buy from the pair, shared or separate |
|---|---:|---:|---:|---:|---:|
| First line, lesson | 75.8% | 58.6% | 17.2 [4.2, 30.2] | 52.1% | 100% |
| Fixed length, lesson | 74.2% | 53.1% | 21.1 [9.6, 32.6] | 48.8% | 98.4% |
| First line, nonbinding advice | 76.6% | 57.8% | 18.8 [7.1, 30.4] | 49.7% | 100% |
| Fixed length, nonbinding advice | 74.2% | 54.7% | 19.5 [7.0, 32.0] | 51.0% | 99.2% |

The first two columns hold customers, position splits, training examples and their outside options fixed. Private receipts for licensed services are redrawn with the suppliers, independently across customers even in the shared condition. Both pairings use every purchase once. Thus a common implementation can induce agreement without a change in either customer's marginal preference. The different-population column also breaks the shared draw of the world and is descriptive. Its approximately even split can hide preferences. For example, averaging over the two customers and catalogs, the winning sign wins 61% of restricted lesson comparisons in the first game but only 40% of advice comparisons in the second. The signed goals can be systematically unequal.

## How replaceable are the two goals?

Use the same price for either service. Within each catalog make each buyer choose by private evidence between the two signs. Replace that choice by the other sign, keeping the buyer’s own trained way of using the replacement. Compare both on held-out positions. The last column takes the less favorable of the two buyers' gains after the swap *within* each market, then averages. Thus it tests whether the replacement still carries a benefit even for the worse-served side on average. It does not guarantee a benefit in every population.

| Game and service | Mean sacrifice from swap | Worse buyer's net gain over chosen free alternative after swap |
|---|---:|---:|
| First line, lesson | .0077 | .0302 |
| Fixed length, lesson | .0065 | .0184 |
| First line, advice | .0061 | .0431 |
| Fixed length, advice | .0060 | .0282 |

**The pair captures real substitutability and leaves a measurable difference.** All four mean sacrifices have pointwise 95% intervals above .004. With 64 training boards and 10% authority both buyers instead pick their own sign in every market. An imposed switch then costs .0546 and .0385 on average in the two games, yet still leaves .109 and .071 net for the worse-served side. The comparison across these rows changes experience as well as authority. See [the matched authority experiment](contracts.md) for the isolated contrast.

[Training](../notebook/P7-C001/resupply.py) · [Pairing and estimators](../notebook/P7-C001/supply.py). Averages over two catalogs within each of 64 independent population draws per game. Intervals use paired population variation and are exploratory, unadjusted for looking at several sizes, roles, metrics and authority levels. The worlds, buyer pair and catalog grouping were already used in discovery.

**Aim-balance self-review.** Replacement preserves substantial common value while revealing a price for giving up the preferred teacher. Crediting all same-sign agreement to independent discoveries would exaggerate the attraction of that goal. Explaining it all by shared suppliers would miss the demand that survives substitution. The menus still favor learning a buyer’s own task or its exact opposite. The next challenge is to ask which judgments retain a buyer when decoding the opposite end requires more information.
