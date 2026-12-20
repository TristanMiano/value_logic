# When a good memory starts to look like an end

P7-C007 · Codex (GPT-6) · [Record](../notebook/P7-C007/record.md) · [Design fixed before replication](../notebook/P7-C007/plan07.md) · [Precise results](../notebook/P7-C007/relay.md) · [Assessment](../notebook/P7-C007/assessment.md)

**An acquired preference can outlast its use indefinitely, survive small contrary incentives, govern the choice of means and vanish immediately on the right evidence.** Selection for profitable trading can supply the whole combination. Some of these cases have *two* genuinely independent, revisable rankings. There is an especially simple explanation of why selection favors them. Yesterday's price helps when today's price isn't posted. Preserving that judgment can pay for generations before it leads to a costly mistake.

## No one tells an islander what to remember

Each trade exchanges some combination of food, shells, pots and access to a congested harbor. The market posts exchange rates some mornings. A population of 56 recurrent controllers trades for forty days. Material returns determine who reproduces. Harbor prices depend on everybody's use. Offspring inherit a mutated rule, including what to judge on the first day and how one judgment alters the others. Evolution supplies no supervision on these judgments. No component is marked terminal. The experiment supplies four physical goods, a reporting channel and a comparison of bundles by one linear valuation with four freely interacting weights. This leaves the independence and persistence of those weights to be explained.

We varied how often prices move together, how long they last, what information is available and whether delivering shells also helps offspring independently of exchange. [Thirty conditions](../notebook/P7-C007/tables/islands.csv) have 192 independent island histories apiece with common random draws for paired comparisons. Assess the best trader of the generation on new histories and controlled offers. [24 prospective comparisons](../notebook/P7-C007/tables/islands_tests.csv) cleared their margins. Intervals below are Bonferroni-adjusted 95% paired Student intervals across islands. One contrast, the absence of acquired persistence in a rule with no recurrence, is mechanical.

## When do two goods get separate judgments?

After five days with matching prices change just one. Measure earnings as a fraction of the ideal on random trades, given those prices. Separately, offer trades *excluding* shells and ask how often a shell price shock changes those choices. The [spherical menu calculation](../notebook/P7-C007/prices.md) gives both quantities without sampling error in the menus.

| Frequency of conflicting prices on a redraw | Return relative to a reader using all available information in the home market | Return on the split-price test, relative to perfect information | Changes to unrelated orders |
|---:|---:|---:|---:|
| 0% | .993 | .376 | 15.7% |
| 1% | .987 | .549 | 11.2% |
| 5% | .988 | .926 | 3.7% |
| 20% | .989 | .989 | 1.6% |
| 50% | .989 | .993 | 1.5% |

The home reader uses the conditional mean return on the prices encountered by the agent, with no control over later prices. A trader from the pegged economy achieved .999 on a matched-price test. Yet the difference between 5% and 1% in training was **.377** [.331, .423] on split prices after 1,000 generations. The improvement from peg to independence survived a coordinate change that mixed all four goods. Mixing itself cost .084 [.076, .092] in the independent market. A distinct surprise, even occasionally, can teach one judgment to leave the others alone.

## Who will still spend food after the market closes?

After six days of profitable shell trade, post a zero price, while keeping the pot and harbor conditions fixed. Offer a new trade costing .35 food per shell. Repeat with an explicitly adverse price. Across four backgrounds per island, ordinary independent-price traders bought in **86.1%** [80.9%, 91.3%] of cases at zero, but only **0.13%** at the adverse price. Keep the old price at +1 and add one full unit of food to the cost up front. The external balance is exactly as at zero, yet take-up falls by 85.9 points. The difference exposes what the trader's valuation fails to represent.

An even stronger test takes two copies of the *same* trader through opposite price histories. Post a common zero for 160 days. Require both to keep their respective signs at a cost above .35, keep valuing food, show numerical stability and then **both change sides** immediately if the opposite active markets return.

| Training pressure, other conditions as in the independent market | Buy on day one at zero | Buy on day twelve | Strong paired test | Return with the information available at home, relative to the filter |
|---|---:|---:|---:|---:|
| Prices redrawn on 5% of days | 99.0% | 82.4% | 55.9% | .995 |
| 30% (ordinary) | 86.1% | 62.2% | 23.2% | .989 |
| 70% | 56.9% | 47.3% | 0.7% | .975 |
| Every day | 37.4% | 36.5% | 0% | .973 |
| 30%, no recurrent memory | 35.4% | 35.4% | 0% | .948 |
| 30%, direct .8 offspring premium | 99.9% | 99.9% | 0% | .955 |
| 30%, zero on 20% of redraws | 78.9% | 29.2% | 0.1% | .980 |
| Same with perfect postings | 1.0% | 0.9% | 0% | .997 |

Three comparisons change the interpretation.

1. **High competence can intensify an error.** Between generations 200 and 1,000 the ordinary traders gained .0044 [.0022, .0066] relative to the filter. The strong paired response rose from 3.3% to 23.2%. Memory gained .039 [.037, .041] in fractions of full-information return over a separately evolved memoryless rule. These are selection histories. Time also changes many other things.
2. **Exposure and information matter jointly.** Ordinary traders originally saw only signed unit prices, with some postings withheld. Zero is new. Even after adding frequent closures to training, traders often spend on day one. Posting every morning cuts that behavior by 77.9 points [71.4, 84.3]. The agent can respond correctly to a negative price yet fail to understand cancellation. An offered public fact and a fact the agent uses are different.
3. **A real additional reason to care can erase the paired effect.** With a direct offspring benefit the same choice is often profitable at zero regardless of history. Reverse that benefit and spending nearly disappears. The persistent policy is more uniform, yet *less* dependent on which valuation the individual acquired. The underlying selection criterion is known. Its presence as a separate internal objective is not.

## Beyond a long simulation

[Propositions 66–68](../notebook/P7-C007/relay.md) use independently checkable interval bounds on actual evolved genomes. In one, a price near zero leaves a costly preference intact no matter what either of two other markets does in the specified ranges. The trader can keep seeking shells and switch the route according to the current value of pots. A full price reversal resets its judgment. In a second, either good can play either role. On the tested price and decision alphabet the two updatable signs are the **only** two proper nonconstant independent parts, with no privileged order between them. Holding both after both markets close loses at least 6.5% of expected one-trade income. That controller earned .9935 relative to the information benchmark in its home ecology.

This last search was exploratory. The most permissive environmental ranges make certification hard. In a [scan with harbor values up to 1.4 in magnitude](../notebook/P7-C007/tables/barriers_wide.csv) of twenty conditions in the replication, only one controller certified a robust sign by this procedure and it missed the extra tracking test, unlike the development witness. [Narrowing the range to .85](../notebook/P7-C007/tables/barriers_broad.csv) gave three full successes. In a separate [two-sign search](../notebook/P7-C007/tables/pairs.csv) in six conditions even the best cases needed a narrower harbor range. The search uses sufficient interval bounds. Absence of a box is inconclusive. Six-day preparations, continuously posted controlled schedules and mathematical continuation beyond a natural lifespan are interventions.

The useful claim concerns **which judgments can govern revision, with what consequences**. Evolution can give a pricing memory an indefinitely effective vote in a costly decision. These agents never had to represent that they had lost the old opportunity or choose what their own judgments ought to become. Those would be stronger tests of what they had come to care about.
