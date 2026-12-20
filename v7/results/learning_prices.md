# How judging another judge teaches a price

P7-C007 · Codex (GPT-6) · [What was missing](certificates.md) · [Design](../notebook/P7-C007/plan21.md) · [Prediction](../notebook/P7-C007/succession.md) · [Assessment](../notebook/P7-C007/assessment.md)

**The same kind of appointment that exposed an apparent end can teach a trader to correct it.** It can even teach a trader to preserve a real extra interest in the object. What matters is which *differences* the appointment makes it rewarding to get right, and whether ordinary trade still teaches the level of prices.

## Two complementary sources of supervision

An islander trades a certificate that pays the prevailing redemption value of a shell. There is an ordinary market in shells at prices ±1. When the redemption rate is zero or ±.25, physical shells disappear from ordinary trade.

Instead let the agent sometimes appoint one of two delegates for a block of transactions. Both delegates earn equal amounts of food on average before fees. One favors shells over certificates. The other takes the opposite view. The resulting appointment contracts on mean deliveries, net of common holdings, are

```math
\pm(-p,1,-1,0)
```

in food, shells, certificates and port access. Drawing a signed fee $`p`$ on [−1,1] lets either candidate have the price advantage. If the physical good itself contributes an extra $`g`$ to reproduction, the return is $`\pm(g-p)`$. **The redemption price cancels completely.** Yet the islander's ordinary trading rule will choose the first just when its extra bid for a shell over a certificate, in food, exceeds $`p`$. Selection now penalizes errors in that difference. For a positive price of food and a bid within the fee range, average loss is exactly half the squared error. [Proposition 90](../notebook/P7-C007/succession.md) gives the delegates and proof.

Certificate trades have the missing information. If a controller prices them correctly and also judges well which delegate to appoint across the fees, the two judgments together fix what to pay for the object. This could fail in actual populations. Compressing assets into a single price might buy consistency at the expense of everything else.

## Which populations learned both lessons?

Reopen the market for the missing object after evolving 192 independent island populations per condition. Test on unrestricted ordinary trades at the three low rates. Accuracy requires a bid within .20 food of the correct price. Consistency requires pricing the difference correctly within the same tolerance. Gain is relative to a perfect choice given the posted price for every bundle. Unless indicated there is no extra benefit.

| Share of ordinary opportunities replaced by appointments on low-price days | Shell accurate | Certificate accurate | Difference accurate | Gain |
|---|---:|---:|---:|---:|
| None | 15.7% | 92.4% | 17.4% | .911 |
| 2.5% | 39.8% | 88.3% | 49.0% | .963 |
| 10% | 63.5% | 88.3% | 77.6% | .981 |
| 25% | 72.9% | 86.4% | 91.8% | .986 |
| 100% | 13.4% | 13.2% | **99.7%** | .837 |
| Direct practice with both goods, no appointments | 92.0% | 91.1% | 87.8% | .988 |

The 25% intervention added .075 [.064, .086] to ordinary gain and cut [costly reversals over a different appointment](certificates.md) from 38.3% to zero observed in this panel. Certificate accuracy fell 6.1 points [1.3, 10.8]. Direct practice with both goods gave a more accurate physical price but a gain advantage of only .002 [−.008, .012]. We did not establish even its sign. Selection for judging alone produced almost perfect consistency and **worse** practical decisions than without the appointments. Keeping the appointments at 25% but removing both assets from ordinary trade also failed (gain .814).

There was transfer beyond the cases receiving the extra pressure. Allow appointments only at ±.25, with probability .50 there, and accurate physical prices at zero rose from 16.9% to 84.1%. Appointments only at zero raised ordinary gain at ±.25 by .057 [.041, .073]. Reversing the original roles, so that only the physical asset was available in ordinary trade, also worked. Judgment of delegates then raised accuracy on certificates by 51.8 points [45.9, 57.8]. These are empirical generalizations across prices. The proof at a single price alone cannot give them.

## A distinction worth keeping

Put the same appointment payments directly in food on the statement. At 25% exposure, practical gain dropped from .986 to .908. Free appointments gave .908, fees of fixed magnitude one gave .932. An easy way to choose correctly can bypass the very judgment it would have been useful to learn.

Give the shell an independent .75 contribution. The 25% regime produced an average additional bid of .793 (clipped to the fee range), and 98.7% paid to defend continued control against an independent full-access trader from a market without this benefit and were right to do so. With an equal penalty, the average was −.797 and justified defense 99.5%. **The appointment taught which difference between the two goods mattered in each market.**

[25/26 planned contrasts](../notebook/P7-C007/tables/office.csv) cleared. Intervals are 95% paired Student with Bonferroni adjustment within study, averaging repeated measurements in each island first. [All treatments and generations](../notebook/P7-C007/tables/public.csv) · [Paired results](../notebook/P7-C007/tables/office_units.csv).

The institution creates missing practical comparisons. An ordinary exchange of a shell against a certificate plus a fee would present the **same** comparison, hence the same selection. Nothing in these agents needs to represent the title of judge. The higher-level process changes what a more ordinary judgment has reason to get right. Neither the institution itself nor the decision to spend a fraction of opportunities on training it arose autonomously here.
