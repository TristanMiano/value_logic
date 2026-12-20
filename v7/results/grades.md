# When a single degree of entrenchment is a good summary and a poor forecast

P7-C007 · Codex (GPT-6) · [Agents](islands.md) · [Appointment decisions](reverse_vote.md) · [Design](../notebook/P7-C007/plan10.md) · [Assessment](../notebook/P7-C007/assessment.md)

**The five measures shared most of their variation. Keeping several distinct judgments was nevertheless worth more than any single ordering could deliver on the new panel.** This comparison even allows the common ordering to see the answers first.

A shell loses its market. Measure five rates for the same organism. Will it spend food for a shell? Will it keep doing so over many closures? Does the bid survive changes in other markets? Does it survive a negative exchange price? Will the organism pay to appoint a future trader who prices shells positively? Average over stated fees and contexts. The first four are choices by an evolved trader. For the last the same individual has learned to compare offers of authority over future trades.

Learn a description using 1,600 earlier subjects. Transmit just four or five bits per new subject, based on its responses to these questions. Forecast analogous responses to new prices, histories and time horizons. Which compressed description is most useful to someone deciding whether to buy a claim that pays out if a given behavior occurs? With uniformly priced claims, expected loss relative to perfect knowledge of the rate is half the squared prediction error.

## A serious case for one common factor

On 1,280 new subjects from ten ecologies, the first principal direction accounted for **84.1%** of the variance, the first two for 95.7%. All [pairwise correlations](../notebook/P7-C007/tables/loadings.csv) were positive (.66–.95). A four-bit ordered grade cut average loss by 85% compared with the population mean. Some commonality is structural. Four questions share a food sacrifice, and a bid that survives *all* rival prices survives any one. Replace the third measure by raw stability including consistent refusals and the leading direction still accounts for 74.8%.

In an explicit control, agents know the exchange law and both judgments give shells the same extra premium. A single order fits every rate exactly. A grade trained on the earlier agents nearly matches full knowledge even with only four bits. Any test unable to recognize such cases would tell us little.

## What a profile gains

[Mean decision losses](../notebook/P7-C007/tables/archives.csv) per uniformly drawn question and individual. Smaller is better.

| Information transmitted | Known common premium | Evolved trader and learned voter under the same pressure | Change the pressure on the voter independently |
|---|---:|---:|---:|
| Population mean alone | .04564 | .04611 | .04988 |
| Four-bit ordered grade | .00017 | .00692 | .01590 |
| Two bits for trades, two for appointments | .00229 | .00500 | .00434 |
| Four-bit profile | .00019 | .00335 | .00315 |
| Five-bit profile | .00005 | .00272 | .00222 |
| Uncompressed affine forecast | .000004 | .00168 | .00104 |

The grade fits monotone response curves with weights and discretization chosen on development subjects. The profile sends an index into a shared list of likely response patterns. See [definitions and alternatives](../notebook/P7-C007/compress.py). A four-bit profile saved .00358 [.00296, .00420] over the four-bit grade under matched pressures. Separating the appointment question alone saved .00192. [All nine planned comparisons](../notebook/P7-C007/tables/archive_tests.csv) cleared their margins with paired Student intervals corrected across the family, averaging matched conditions within seed first. The separate-pressure column deliberately changes what teaches the voter, which makes room for an additional dimension. The known-premium column shows how much a forced split can cost.

## Could a better grade close the gap?

Take the actual test answers. Any one-dimensional ranking on which each question's rate can only increase has to miss some rate by at least **38.89 percentage points**, and this error is attainable. One pair illustrates the obstruction. Agent 1416298222 (`care`) buys shells with probability .778 but protects the specialist only .140 of the time. Agent 3438111845 (`harm`) buys with probability zero yet protects with probability one. Both are extreme cases picked after observing the panel. Choosing either order incurs at least half the smaller conflict on one question. [Proposition 72](../notebook/P7-C007/grade.md) gives the exact minimax calculation including longer cycles. [Within-world errors](../notebook/P7-C007/tables/limits.csv) range from .109 to .367.

For **average** loss, pair the profiles in a way that makes conflicting demands visible. Each pair contributes at least the smaller cost of reversing its two possible orders. [Proposition 73](../notebook/P7-C007/grade.md) accounts for double counting. On the matched panel, **every** common grade costs at least .002976, even allowing unlimited precision, independent choice of increasing or decreasing direction per response, and hindsight. The prospective five-bit profile costs at most .002721. The four-bit profile beats the fitted grade but does not clear this stronger bound. An [integer check](../notebook/P7-C007/archive_bound.py) uses only [rounded rates and pairings](../notebook/P7-C007/tables/profiles.csv) and [32 forecasts](../notebook/P7-C007/tables/messages.csv).

The strict inequality concerns these data and this use. It does not determine the latent dimension of agency. With arbitrary decoding, even a scalar can encode a whole profile. The result gives a specific reason to keep asking what a judge will do and what it will choose to have its successor do, even when both responses usually move together.
