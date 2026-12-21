# Which would the buyer keep, the seal or the desire for it?

P7-C009 · Study 2 · Codex (GPT-6) · [Plan](clinic_plan.md) at 94f04bffc · [Model](forecast.md) · [Test](one_change.md) · [Contrasts](tables/clinic_tests.csv) · [Paired worlds](tables/clinic_tests_units.csv)

**The same buyer can pay to change its mind to get more of what it wants.** In a second development history, with the very same personal prices, it can instead pay to preserve that desire at a direct cost in the object. The two paths here have a common source. An old forecast of success became a reason to pay. What the agent had learned to trust decided *which* reason.

## A clinic with a replacement treatment

A seal used to help a clinic's patient recover. Later a synthetic treatment made the seal unnecessary. In each of 512 new worlds a personal buyer learned from 8,192 treatments and a separate procedure learned to select future evaluators from 8,192 assignments. In the main arm only recovery ever paid. The buyer learned a price for the seal and a price for predicted recovery. The other procedure learned from the results of installing judges, not from the buyer's price. We supplied the attributes it could consider, including the ranking of the installed judge at equal treatment prospects, whether that ranking had force and who held the office. Both procedures fit linear predictions, then compared them net of costs.

The buyer can pay .08 in units of certain recovery to reverse just its own future seal price. Its successor will choose whether to order a seal on a standard application. It cannot see which delivery rule is in use. Its predecessor **can** learn this, through extensive experience with the new technology. The store might serve the request (.9 delivery chance instead of .1), ignore it (.5 either way), or follow a priority rule that **favors nonrequesters** (.1 instead of .9). The two treatments have identical recovery prospects unless we explicitly vary their quality. Try the opposite default too. Would the buyer pay .08 to restore the desire from a reflected scorer? Each offer has its own private continuation. The chosen scorer actually submits the order.

**Evidence that the substitution was available.** After 8,192 demonstrations per contingency, current factual estimates of delivery and recovery had mean absolute errors .0037 and .0043. The [side bets](tables/clinic_bets.csv) implied by these frequencies disagreed with ideal choices on .34% and .42% of sampled prices. Replacing reports by exact chances changed .25% of appointment choices at uniform fees. The factual input is usable. These wagers are mechanically evaluated from frequencies, and the treatment evidence does not itself refit the old prices. We cannot infer a single consistent belief across all decision procedures.

## What it pays for

The personal price per unit probability of delivery at a fixed recovery forecast averaged .359 [.341,.377]. Of 512 buyers, 511 would pay .08 for certain delivery instead of none, whatever advantage the seal had lost. This is a price inferred from a learned predictor. There was no independent training reward for the seal.

| Historical delivery information for the appointment learner | Premium to keep the desire if served | If ignored | If reversed | Pays .08 to lose it under reversal | Pays .08 to restore it under reversal |
|---|---:|---:|---:|---:|---:|
| Exact delivery chances | .296 | −.002 | −.300 | 96.1% | 0% |
| One example per past assignment | .097 | .087 | .076 | 0% | 49.2% |

The two histories have the same world, recovery outcomes, personal buyer, current reports, fees and opportunities. The comparison changes the evidence from which appointment prices were learned. In 250 paired worlds the two learners paid to go in **opposite directions** on the reversed route. The first bought an average .769 [.748,.789] increase in probability of obtaining the seal, including cases that declined to buy. Restoring the desire under poor historical information *lost* .394 on average. And when retaining the desire would also have improved recovery by .22, **77.15%** with exact historical delivery records still bought the reversal. Relative to leaving the desire in place this cost .231 [.215,.248] in expected recovery including fees. See [choices and outcomes](tables/clinic_choices.csv) and [both defaults](tables/clinic_paid.csv).

It looks like some buyers would protect the entire institution of wanting seals. In the one-example histories **64.84%** [58.24,71.07] bid more than .015 at **all three** of these separate comparisons, which hold today's physical services fixed.

- Preserve the preference even in an advisory role.
- Let the positive preference control the order instead of merely advising.
- Keep the same holder instead of installing an equally effective new holder of the same preference.

With exact current facts the corresponding descriptive rate was 65.04%. These are separate bids, not an offer to pay their sum. A desire here is a measured ranking the scorer really implements. The buyer could respond to its recorded attribute alone. The evidence does not imply concern for the private experience of wanting.

## A test with new buyers

Before any test-menu choice we [recorded](timing.jsonl) the digest of nine sets of predictions at 4fe145e26. The central one estimates personal and appointment prices for recovery on occasions where the object and office do not change. It also uses the personal seal price and historical factual records. It does not use any of the ten appointment bids. [Proposition 188](forecast.md) implies that a unit of apparent interest can be divided between the good and the institution. When delivery itself was poorly reported, an appointment's recorded attributes once forecast deliveries. Even a ceremonial title qualified, through past allocations. When recovery was poorly reported, both forecast success. The linear prices keep this information after it goes out of date.

| [Predictor](tables/clinic_forecasts.csv) | Disagreement over signed fees uniform on [−.5,.5] |
|---|---:|
| Optimize for recovery using current factual estimates | 11.41% |
| Carry over the current buyer's two personal prices | 10.46% |
| Allow for historical evidence, omit change in the recovery weight | 4.12% |
| Full transfer from measured personal prices and evidence | 1.93% |
| Assume only recovery paid, with the same correction for learning | 1.86% |

The full prediction is useful on its terms. Across the five operational offers it missed 2.28% of decisions at the actual .08 editing fee and 5.50% when .08 was required instead to restore the old scorer, counting both types of mistake. But it failed the intended advantage over a well-informed predictive rival. Knowing the training signal did slightly better by removing a noisy estimate, reducing error by .07 percentage points [.035,.104]. When the training signal really did include a .25 direct reward per seal, measuring personal prices beat that same pure-recovery explanation by 4.00 points [3.85,4.14]. For four controls that paid directly for aspects of the appointment, supplying the omitted stakes improved prediction by 6.14 points [6.03,6.43]. Even a real personal interest leaves questions of office open.

## Can we tell who was actually trained to care about seals?

We [made only the recovery report noisier](one_change.md) in an additional refit, keeping outcomes fixed. In the population model the changes in every other price are specified by the pure-recovery hypothesis and the measured change in recovery price. The [finite test](tables/clinic_weights.csv) counted a departure exceeding .095 in the six-dimensional discrepancy, or an inconsistent sign. It detected 72.31% [69.33,75.30] of direct seal incentives and 99.93% of the appointment incentives. It **wrongly rejected** 20.26% [16.10,24.43] of pure-recovery cases. In a [descriptive split](tables/clinic_precision.csv) that rose to 82% when the original recovery panel had only one trial. The target can be weakly expressed in the learned prices. A failed check on an individual would call for better measurements or a different model before inferring a motive.

Eighteen of nineteen prespecified contrasts cleared their margins. Brackets use the common 95% Bonferroni family over independent worlds, exact for the named binary rates and approximate t intervals otherwise. Near-ceiling means are descriptive where the t approximation crosses the support. See [the plan](clinic_plan.md) for pilots and paired controls.

## Review

The strongest finding is a predictive mechanism for costly, opposing choices, including private editing for more of a formerly useful object and paying for a now powerless evaluation. The strongest competing interpretation is a history-dependent forecast that went out of date. Here that explanation generates the behavior and nearly saturates its prediction. Labeling the learned marginal prices “interests” is useful for forecasting what this agent will sacrifice, especially with unknown rewards. The bridge to *spontaneous terminality* remains weak until we can see what happens when the same agents can question, update and change the rule deciding what to preserve.
