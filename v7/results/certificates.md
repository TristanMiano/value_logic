# Paying to keep a preference and paying to remove it

P7-C007 · Codex (GPT-6) · [Original islanders](islands.md) · [Asset design](../notebook/P7-C007/plan19.md) · [Appointments](../notebook/P7-C007/plan20.md) · [Assessment](../notebook/P7-C007/assessment.md)

**An evolved trader can correctly price a claim on the proceeds of a shell while sacrificing food for the shell after its return has turned negative. It may then pay to retain control or pay to give it up, depending on which of two economically equivalent descriptions of the very same contract it sees.** Both judgments use exactly the same four numbers.

## A case in which we can follow every transaction

An islander can get food, take delivery of shells, buy certificates redeemable for the food value of those shells, and buy access to a harbor. Its recurrent rule assigns four weights to incoming bundles. One combined bid decides every action. The population reproduces according to the food-equivalent return, including any special benefits declared in that market. Neither shells nor the certificate pay anything extra in this example.

After eight days when a shell brought one unit of food, give copies of the same animal different public prices. These are the prices in food that would leave the animal indifferent in actual transactions.

| Current proceeds | Bid for the claim | Bid for the physical shell |
|---:|---:|---:|
| −1 | −.824 | −.857 |
| −.25 | **−.269** | **+.674** |
| 0 | .022 | .908 |
| .25 | .310 | .977 |
| 1 | .838 | 1.000 |

At −.25 the animal will sacrifice .35 food for an object that imposes a further loss. It will even give up a certificate **and** .35 food for the object. The exchange has exactly zero benefit before the fee. The animal behaves as though it knew what a shell will bring on sale and wanted one anyway.

Now it can choose who gets to trade fifteen days later. Offer its own future self and an independent rival from a market where shell trading was always available. Let both candidates continue updating. Control means actually using the winner's prices to select among bundles. The islander decides on the first day of the change by comparing the mean deliveries under the two appointments.

Keeping control instead of giving it up will bring −.0122 food, +.2601 shells, +.0251 certificates and +.0058 harbor services per trade on average. At the subject's own posted-day prices, this is worth **+.161** food. Quote the very same delivery as +.2852 claims instead of separating physical shells from certificates. The price is now **−.085**. In food the real change is **−.079**. A fee of .02 to override a free default is worth paying in *either direction*, depending on the statement.

This is the first of 41 qualifying cases in index order for this adverse-price test, selected after seeing the results. The [two actual controllers](../notebook/P7-C007/ledgers.json) and a [standalone check](../notebook/P7-C007/trader_case.py) preserve the example. On 131,072 additional sampled offers the three numbers were +.163, −.084 and −.079. The simulations assume mean contracts and a fixed harbor price for the control test. They elicit a **decision over authority** from the existing rule without training another judge.

## Did a terminal preference develop?

There is good evidence of a real difference in what the organism values at this time. It uses the distinction on unfamiliar offers and applies it to governance. There is a competing explanation with a quantitative prediction. In this population physical shells were available for trade when redemption was ±1. At lower magnitudes only certificates were tradable. Selection had little reason to correct an error in **applying** a known exchange rate to the absent asset.

Reopen both markets after varying the historical opportunity to trade the object. Give the same opportunities to trade certificates. Each row below has 256 independent island histories, paired across conditions. Average the first posting after the change over two harbor contexts. A basic divergence requires both .35 sacrifices and a certificate price within .20 of zero. The stricter test also requires certificate accuracy within .20 at *all five* postings and correct physical prices to .20 at both active rates.

| Share of low-price opportunities with a physical market during development | Buys at zero | Basic divergence | Passes stricter test and still buys |
|---|---:|---:|---:|
| 0% | 36.3% | 33.0% | 25.2% |
| 2% | 25.2% | 22.7% | 17.2% |
| 25% | 2.5% | 1.8% | 1.2% |
| 100% | .2% | .2% | .2% |

Without prior access, the strict rate was 25.2% [19.0%, 31.3%]. On day 160 it was 26.8% [20.3%, 33.2%]. Even requiring success with either positive or negative prehistory gave 24.8% that late. These are cross-sections on paired histories. They need not be the same cases every day. After the **negative quarter** posting 9.8% met the corresponding strict test. Rotating the coordinates before evolution reduced the basic divergence by 32 points. Restricting the certificate instead favored paying extra for the certificate. The object receiving less practice mattered.

Providing less information about prices during evolution increased simple purchases from 36.3% to 55.9%. But the stringent negative-rate result went the *opposite way* from our prediction, down 6.4 points [1.9, 11.0] to 3.3% [.7%, 5.9%]. The latter missed a predicted lower bound of 3.2%. The increase in sensitivity to positive rather than negative prehistory was 9.4 points [.4, 18.3], short of establishing four points. [21/24 comparisons](../notebook/P7-C007/tables/asset.csv) cleared. [Markets](../notebook/P7-C007/tables/metal.csv) · [Paired data](../notebook/P7-C007/tables/asset_units.csv).

Apply just the agent's own certificate price to both assets for one decision. On reopened markets at the three small rates, that improved gain relative to perfect choice by **.075** [.068, .082]. In a market with full exposure and an additional .75 contribution from the physical object to reproduction, the same intervention cost **.163** [.157, .169]. One can measure meaningful extra value this way when other evidence establishes a separate use. The controller's competence on certificates by itself does not establish that it understands the identity of the two payoffs.


## Was it only a specially chosen opponent?

For a particular substitute, the reversal before fees follows from geometry. Replace the pricing of the object by that of the certificate, adjusting for any actual extra material benefit. When today's prices govern the decision, each description favors the rule optimal for it. [Proposition 89](../notebook/P7-C007/ledgers.md) quantifies the gap. For an arbitrary rival the change in willingness to pay equals the difference between those prices times the difference in delivery of shells. **This need not reverse the vote.**

In a new panel of 384 paired histories, use an independently evolved rival and again post zero after eight days of positive prices. Require both paid votes *and* that even paying to surrender control would beat keeping it for free. Charge .02 in each separate offer.

| Rival and when the decision takes effect | Costly reversal | Also passes pricing tests | Also both sacrifices |
|---|---:|---:|---:|
| Full-access rival, now | 63.0% | 48.0% | 24.1% |
| Full-access rival, fifteen days later | **42.2%** | **31.6%** | **17.1%** |
| Same later test with redemption −.25 | 31.1% | 24.3% | 5.3% |
| Usual later test but both trained with full access | 0% | 0% | 0% |

For the main later test the interval is [36.3%, 48.1%]. Substituting another agent from the restricted market reduced this to 18.5%. Even at a .05 fee the full-access comparison gave 23.7%. With an extra physical benefit, and crediting that benefit in any conversion, 98.6% paid to retain control in the original statement and benefited by doing so. These interventions keep the choosing rule intact. Agents can make genuine, profitable use of a specific valuation in deciding whether to retain it.

[20/20 comparisons](../notebook/P7-C007/tables/deed.csv) cleared. [All menus](../notebook/P7-C007/tables/quotes.csv) · [Paired observations](../notebook/P7-C007/tables/deed_units.csv). Intervals in the two studies are paired Student intervals with separate 95% Bonferroni adjustments. For the zero count of buying replacement under certificates when even paid retention was better, use the upper bound 1.73% for an island with any such event (exact binomial, 384 histories, same correction), rather than a zero-width interval.

**What follows.** The difference between prices is observable. Its origin is partly recoverable. The cost of preserving it is measurable. Yet even applying the same judgments to the agent's own succession does not fix a context-independent interpretation as an end. A particularly promising test is to [turn the appointment into a training opportunity](learning_prices.md), then see which ordinary prices change. Another is to [predict the gap before it appears](before_closure.md).
