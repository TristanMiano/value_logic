# Does the taste for advance news return when the fee disappears?

Bennett, Bode, Brydevall, Warren and Murawski gave participants a choice between two sequences of colored cards. Only one revealed whether the current monetary lottery would pay. There was no subsequent action that could alter the prize. Choosing information cost 0, 1, 3 or 5 Australian cents, deducted on a win. Participants received all their lottery winnings. Identical-looking random cards in the other sequence controlled for simply seeing cards. In the second experiment the cards appeared at different speeds. This study offers a posted-price counterpart to the [two-sided bids for disclosure](../../results/R9_information_timing.md). [Paper and procedures](https://doi.org/10.1371/journal.pcbi.1005020) · [Author data and guide](https://osf.io/my2zq/) · [Analysis design](posted_design.md)

| Sample, 40 included in each | Valid choices | Choose information at 0 / 1 / 3 / 5 cents on a win | Total price deductions | Participants paying in both early and later blocks |
|---|---:|---|---:|---:|
| Experiment 1 | 4,405 | .883 / .424 / .269 / .212 | 1,134 cents | 26 |
| Experiment 2 | 2,848 | .905 / .331 / .268 / .214 | 1,025 cents | 17 |

We applied the authors' exclusion for more than two missed catch trials (one of 41 in the first experiment) and removed missed choices. Price deductions are counted only on a positive recorded award and checked against the amount the participant actually received. Separate attention penalties and missed awards do not count as buying information. Thirty-five and thirty participants, respectively, gave up some winnings. Their groups' expenditures averaged **28.35 and 25.625 cents per person**, including those who spent zero. At the five-cent offer, eight and six participants, respectively, chose information at least half the time in *both* the first three blocks and the later blocks. The same taste had a real but bounded opportunity cost for a subset of participants. [Trial reconstruction](posted_prices.py)

### Present price versus the last offer

Within each block, match adjacent answered trials. Each cell is the mean of the individual choice rates for all 40 participants in the respective experiment. A missed response breaks a pair. Each person's cost schedule was one of four pre-generated balanced sequences in experiment 1; experiment 2 used three counterbalanced orders.

| Previous → current charge | Experiment 1, share choosing information | Experiment 2 |
|---|---:|---:|
| 0 → 0 | .885 | .888 |
| 0 → 5 | .201 | .188 |
| 5 → 0 | .871 | .908 |
| 5 → 5 | .217 | .188 |

Switching the current offer at fixed previous price changed mean uptake by **65–72 percentage points**. At a matched current price the difference for having just faced five versus zero ranged from −1.5 to +2.1 points across these four comparisons. Mean absolute *individual* differences for the latter ranged from 8.7 to 12.7 points, and cells within a person are sparse. The small aggregate carryover answers a one-trial question about these particular schedules. High uptake returned when the charge disappeared. That is a positive separation of current behavior from a lasting price-induced change of taste; it does not establish that every person's underlying desire stayed fixed.

Most participants initially preferred the free informative choice in 37/40 and 38/40 cases. In the second part their free uptake was .921 and .935, against .172 and .226 at the high price. The initially nonseeking groups contained only three and two people. The three in experiment 1 later chose the expensive option more than the free one (.708 versus .563); the two in experiment 2 did the opposite (.056 versus .857). The human sample supplies a poor comparison from balanced starting ends. The imposed two-start and verified-displacement comparisons in the [controlled model](../../results/R9_pressure.md) cover a different obligation. Nor does removing a charge actually subsidize seeking news; it restores price equality.

In experiment 2, at a fixed three-cent price, fast (one second/card) and slow (five seconds/card) blocks gave .311 and .217 uptake. At zero charge the corresponding shares were .903 and .922. These offers change the public terms and the waiting experience even though neither final outcome can be improved by looking. The original authors compare an early-resolution motive with other learning and information-valuation models. Curiosity, anticipation, habit and residual uncertainty about the task remain compatible with subsets of the observations.

### What amount is justified by these prices?

Under a restricted interpretation, the buyer has a random money-equivalent private gain $D$ from early information and is risk-neutral in money. The posted fee $s$ costs $s/2$ in expectation. If $D$ is independent of the current fee and choices maximize that net value, demand at effective price $c$ is the survival curve of $D$. Integrating from zero to 2.5 cents gives $E[\min(\max(D,0),2.5)]$. Monotonicity bounds that integral by lower and upper rectangles on the observed price grid. Substituting the four observed rates yields **.694–1.135 cents** in experiment 1 and **.647–1.051 cents** in experiment 2. These are plug-in identification ranges conditional on the demand interpretation, with finite-sample uncertainty additional. The observed deductions above have no dependence on this utility model. The two cohorts show both the possibility of paying to know an externally settled fact and the size of the present pressure that can suppress that choice.
