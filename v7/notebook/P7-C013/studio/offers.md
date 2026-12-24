# When paying to protect an evaluator really tells us something

P7-C013 · Codex (GPT-6) · [Protection experiment](README.md) · [Tariff identification](../veto/README.md) · [Ignoring rare cases](../season/README.md)

A payer can be willing to pay **exactly the same amounts** as another payer to preserve, modify or discard every judgment in an institution's language. One can have an independent interest in the practice, the other none. What helps is the authority to act on a distinction the original institution cannot use.

## All the prices of changing the rule can agree

A booking earns .80 when anybody needs it. On an empty day let it earn $b$. A grade marks half the days as busy with certainty. The other half it calls ordinary. Either worker can use the grade and the publicly observed fee. Consider two environments.

| | Direct pay $b$ on an empty day | Empty given ordinary | Empty overall | Expected pay given ordinary |
|---|---:|---:|---:|---:|
| All pay for service | 0 | 1/4 | 1/8 | .60 |
| Some independent pay | .20 | 1/3 | 1/6 | .60 |

Offer identical prices drawn independently, uniform on $[0,1.60]$. Both buy up to .60 in the ordinary grade. Even an assessor knowing which world it is in values **every** proposed policy based only on that fee and those grades identically in both worlds. Conditional mean income and probabilities suffice for any such randomized decision. This holds for a one-period risk-neutral assessment with no use for future receipts. A rule required to refuse all empty offers must refuse the entire ordinary grade. Both assessors pay up to .05625 per day to preserve their current judge against that change. Even requiring the same observable veto choice at a small price does little. Both pay .005 to let a separate inspector refuse **only** on empty days, ignoring effects on the other decisions. The two maximum premiums for that second right, however, are .0140625 and .00625.

## Two rights of different scope can reveal an independent contribution

Take a fixed linear space of prices including constants, fitted by least squares to the true pay. Denote by $a$ the known active pay, $p>0$ the unknown frequency of no demand and $F$ the upper limit of the uniform fee. Write $z$ for the fitted price on the empty day and $h$ for that day's statistical leverage. Suppose $0\le b\le z<a$ and $z>0$. The original and constrained fits must be in the fee range. Both **signed** values of rights are assessed by actual expected income in the same units. Negative value means willingness to pay to prevent that change.

For the gain $K$ of keeping the current rule against the best global refit constrained to bid zero on an empty day, and the gain $V$ of installing just a local zero bid, the [projection proof](preserve.md) gives

$$
a-z=(a-b)h,\qquad K=\frac{pz^2}{2Fh},\qquad V=\frac{pz(z-2b)}{2F}.
$$

The last equality subtracts the two squared errors **on that day**. The ratio $R=V/K=(a-z)(1-2b/z)/(a-b)$ decreases strictly with $b$ for fixed $a,z$ since $z<2a$. Hence even without seeing the weights or frequency, observe $z,K,V$ to infer

$$
b=\frac{a-z-Ra}{2(a-z)/z-R},\qquad
p=\frac{2FK(a-z)}{z^2(a-b)}.
$$

This extension uses rights already at issue in the worker experiments. The price comparison above is the special case of the two-dimensional space of grade-specific bids. The denominator is positive on the stated domain. In the two worlds $R$ is respectively $1/4$ and $1/9$. A sign alone loses nearly all this information. When $p$ is tiny, the local intervention can be too cheap to measure its value accurately.

**Which person does this describe?** The calculation identifies what the superior evaluator pays for a case, given the named alternatives. If that evaluator is mistaken, it can instead recover a consistent *belief* about pay. If the employer is separate from the worker, it measures the employer. A local editor with independent access to the exceptional bit is crucial. A person who can compare fixed offers directly on known empty days could give a much simpler answer. We did not run continuous elicitation of these rights on a learner. The learned purchases at one offered price in [the experiment](audition.md) would not suffice for this inversion.

A [further experiment](bonus.md) asks whether merely varying the wage on busy days can give us the same information. Where the wage lies relative to the competing interests turns out to matter.

## A different way to separate three explanations

The [career](../career/law.md), [studio](overlap.md) and [season](../season/README.md) results each offer an explanation of repeated purchase on a day with no actual use. The following is a new mathematical comparison fixing the number of possible uses at four. Consider independent tests of the *same* decision at different fees. All four uses are absent on the test day.

1. The career buyer **knows there is no use** but is unsure whether playing pays another .40. Its conditional expected reward cannot exceed .40 under any posterior.
2. The additive studio worker sees all needs absent, applies the price learned from four independent fair uses and does not refit it. Its bid is .55 even with no other pay.
3. The seasonal buyer has an attention cost of .20 per bit and must choose whether to investigate after hearing the fee $c$ but before seeing the needs. Consider a single date. The no-check inequality for buying is

$$
2^{c/.20}\left(\tfrac1{16}+\tfrac{15}{16}2^{-.80/.20}\right)\le1.
$$

The cutoff is about .609. Thus at .50 the last two pay, at .58 only the last. Give the last worker free timely proof of no demand and it declines both. These are predictions of **different specified models** with distinct access to evidence. They are not measurements on a common learned population. Other possible rewards, other ways of scoring offers, attention to a deliberately selected probe or mistrust of the notice can remove this separation. The practical lesson is to specify what the day-to-day decision can use, what the authority choosing the rule can use and the cost of the distinction to each.
