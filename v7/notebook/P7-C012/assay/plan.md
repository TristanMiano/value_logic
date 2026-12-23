# A private price from three series of review bids

P7-C012 · Codex (GPT-6) · [Reasoning](tariffs.md) · [Reader and keeper](reader.py) · [Conservative bounds](range.py) · [Exact tests](experiment.py)

**Prediction.** The price of hearing ordinary reports before placing working orders reveals a keeper's willingness to pay for redundant light. The precision advantage can reverse if the keeper's internal billing rule changes with the tariff. Measuring only how it prices *changes* of pay at fixed physical outcomes may repair that failure without measuring any private bid for light.

Use [watch](../watch/README.md) keeper cards. Earlier career summaries, orders, appointment outcomes and office comparisons are development evidence. The new system uses different offers. Develop the reader on the first four batches and freeze here before new reports and readings at 1541355 plus the 28 remaining batch indices 4–31. These are new decisions for familiar keepers, not independent replication of the historical price. Use every keeper. Require lower ends of approximate simultaneous 95% Bonferroni $t$ intervals across 28 paired batches to clear the 26 margins in the program. Reused measurements and algebraic controls cannot count as independent discoveries.

### Office

Take the lower-paying service only. It will pay zero, its usual price around .31, or the alternative price around 1.39. Lighting produces the service. An early report gives information about whether darkness would cancel it. Four reports have equal weight. Mean need is uniform on [.30,.70]. Deviations are symmetric, with outer pair at 60–98% of the way to the nearer boundary and inner pair at 5–75% of that distance. The keeper has seen 128 trials of each report. It uses the **same sample** at each tariff except where noted. Its learned valuation of each physical outcome includes the payment. Use one additive cash scale for buying and selling.

Consider a binding order at a posted cost from −.60 to 2.00. With early news the office takes the better action for each report, using average experienced values. Without it the office uses the better single action overall. The right to choose late is worth the difference on that internal common sample. Give the observer only those bids rounded to the nearest tick at fixed fees, and the amounts payable for service. The observer gets no purchase decision, frequencies, physical valuations, report outcomes or network access. The test of need uses the underlying frequency, not the keeper's sample frequency. The private target is the price when the substitute is guaranteed at the ordinary service rate. It is not the price on a night when all jobs disappear.

### Readings and controls

- **Point.** 105 fees .025 apart including boundaries, tick .001. Estimate each mean by the midpoint of the highest sampled prices, discarding silent curves. Fit the line using the two most separated available tariffs. Estimate the three variances by twice the trapezoidal areas. Fit the quadratic and recover the two endpoint values. Count a missing line, an out-of-range prior or forecast variance at most .0025 as unresolved. Count those as misses on accuracy tests and predict zero in computing bounded absolute loss. Check .05 quote accuracy, action agreement at .10, .30 and .50, and a stronger diagnostic including line and residual error. Compare salary alone, a common taste, a paired service penalty predicting zero extra value when needed, and positive effective slopes on two tariffs. On the absolute-encoding arm the last rival has unusually helpful knowledge. Require that its mean error not beat the three-tariff reader by .013 or more. Run controls for paid lamp, actual salary, extra depth, decoupling and an exact award transfer added in money on top of a fixed evaluation.
- **Failures.** Narrow the report spread by a factor of .12, remove objective variation with 128 or 2,048 trials, shorten the relevant experience to 16, use different samples at each price, reverse the signal orientation at the highest award in a separate arm, or add a report-specific extra benefit of .18 on either extreme report. Test a sparse 14-fee grid as well as the effect of rounding bids at .01. A third report-sensitive interest should show up as a positive residual. The diagnostic flag for passing requires a usable estimate, variance below $p(1-p)+.01$, mean-line errors below .035 and absolute residual below .0025. Passing checks cannot prove cross-tariff stability.
- **Bounds.** Compare a low-resolution panel (27 fees, tick .001) with 53 fees and tick .0001. Require deterministic coverage when the award is externally added. Expect a much narrower interval and more exclusions of the *actual* bid when the internal fee effects are taken as exact. A false exclusion counts as such only when the interval is nonempty. Rejections and wrong-side predictions are separate. Use a known bound on the private price from −.60 to 2.00.

### Six change tickets

Take the two nonstandard awards. For each, buy the change of tariff alone on a lit delivery, a dark delivery, and a dark failure. Measure the six prices to the nearest .001. Only **differences within the same physical outcome** are observed. For any forecast, subtract the expected dark ticket from the lit one. If these three tickets are $u,v,w$, the difference at probability $P$ of need is

$$
u-v+(v-w)P.
$$

Thus subtract $u-v$ from the later score's mean and replace that tariff by the ordinary rate plus $v-w$. Apply the same calculation at zero ticket prices for the reference wage. Rounding leaves at most .001 pointwise error because the dark price is a convex combination. Expand both mean and standard deviation limits by this allowance under the same empirical law. Standard deviation changes by at most the root-mean-square error.

Use the [triple test](finite.md) on the raw bids and bound variance via the integral. The intervals for the three means are strips on a line in tariff. Subtract each pair to bound $p$. Under the two-premium model, signed standard deviations also lie on a line with slope $\sqrt{\operatorname{Var}P}$ between 0 and .5. Enumerate all eight sign choices. Bound that slope by differencing each pair again. With signed standard deviation $s_i$ and mean $m_i$, bound

$$
h_0=m_i-\frac{s_i p}{\sqrt{\operatorname{Var}P}}
$$

by intervals at each tariff, intersect within orientations and enclose across them. A feasible zero lower limit for the denominator allows full support. Empty output signals inconsistency. The final range need not be sharp. Check deterministic coverage after the repair in every stable network arm. Score a predicted .10 purchase only if the whole nonempty range is on one side. The comparison is conditional on the same additive scoring and consistent transfer of the tariffs across these interventions.
