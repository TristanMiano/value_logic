# When would a truth seeker pay a judge to be wrong?

P7-C009 · Codex (GPT-6) · [Why it can pay](../signal_review.md) · [Frozen plan](plan.md) · [Outcomes and simultaneous intervals](summary.csv)

**When that judge buys evidence for someone who can use it differently.** Across 1,024 independently trained institutions, every principal paid .05 to replace an honest purchaser with one rewarded for errors in the predicted setting. Every one declined when the purchaser would also answer. The principal wanted only the right answer throughout.

This is a control with known motives. The objectives, choices of office, service rules and authority were supplied. The three actors learned to interpret reports from labeled examples. Each officer learned which vendor served its own score on private trials. A **separately fitted appointment rule** learned from the principal's actual outcomes under each officer. It observed actual orders but received no labels telling it which vendor or officer to select. All of this used small frequency tables. The principal delegates a separate job here. We have no evidence of spontaneous goal change or a preference for being wrong oneself.

## What the buyer learned

A report either favors the state it names or rules it out. With one report, naming the favored state wins half the time. Naming an excluded state guarantees an error. The two private purchasers accordingly chose opposite vendors. The principal gets **four** reports before answering. Sometimes they are independent given the state. Otherwise they are unmarked copies of one report. Let $`\gamma`$ be the chance of independent draws.

At $`\gamma=.96`$ the four-report buyer is better off with the vendor that rules out states. Appointing the error seeker gained **.0157 per answer after fees** over keeping the honest officer, simultaneous interval [.0131, .0183], from fresh scored deployments. The expectation under the learned policies was .0174. Had the error seeker also answered, switching would have lost .6833 in expectation. With four independent reports for the private test too, both officers ordered the same vendor and nobody paid to switch. If the order determined which service the principal would **not** get, it paid at .20 instead of .96. Under ordinary purchasing, it kept the honest officer at .82.

These nine appointment predictions and four private orders held jointly in all 1,024 fits, with a simultaneous lower bound of 99.4% for this training process. This near ceiling reflects a simple task with extensive data. The three thresholds below are more revealing.

| What the principal needs | Ideal freshness cutoff | Mean learned cutoff | Mean absolute error, large / small |
|---|---:|---:|---:|
| Replace for free to name the state | .68354 | .68355 | .00227 / .03603 |
| Replace for free when a safe 1/3 is also available | .69677 | .69680 | .00230 / .03678 |
| Pay .05 to replace for naming the state | .88861 | .88861 | .00263 / .04198 |

Only outcomes at zero and full independence trained these bids. The learner interpolates linearly, so it was given the mixture structure. The middle decision witnesses the boundary of dominance across all tasks [in this model](../signal_review.md#how-often-must-four-reports-be-independent). The experiment tests this witness alone.

With **524,288 episodes per officer per endpoint**, 1,023 institutions placed all three thresholds within .012. Halfway between the first two, 97.8% switched only without the safe alternative. With 2,048 episodes the average thresholds still looked close, yet just **12.8%** made that distinction. When freshness itself had to be inferred from how often reports disagreed, even the large-budget success rate fell to 7.6% with 64 audit files. It recovered to 85.1% with 16,384. Precise agreement about the desirability of replacing a judge can require both practical experience and present evidence.

## When should the old lessons transfer?

With the contract known, the buyer transferred the grades of the delivered service whenever it kept control of the answer. A rival transferred the original grade of the officer. They agreed in training. Across four routes and 201 interior freshness rates the service account lost .00000056 per decision against the best available appointment, compared with .01153 for following the officer, .01897 for ignoring answer authority, .03104 for assuming independence and .00736 for keeping the honest officer. The correct route was supplied here.

**Could the buyer learn the route?** Two brokers announced a reversal. One actually exchanged the two services for the principal. One changed the invoices alone. The appointment learner saw only the grades from trying each office at .96. It chose whichever account better predicted the difference, then used that account to decide whether to pay .05 at .20. Receiving the excluding service helps at .96 but hurts at .20.

With 512 trials per officer, 97.95% of institutions paid only under the binding reversal. Across both contracts, realized gains were **.03167** [.02958, .03376]. With 16 trials, the mean was −.00004 [−.00409, .00400]. The short pilot cleared the predeclared upper bound of .010. Its sign remains uncertain from these deployments.

### A repair for the short pilot

The cost of a mistaken appointment is asymmetric. In the binding branch switching at .20 earns .06790. In the paper branch it loses .16790. **Choosing the likelier explanation can therefore be a poor purchasing rule.**

The following is an exploratory reanalysis, using ordinary Bayesian decision theory. The [calculation](price.py) verifies the relevant endpoint grades of every fit and integrates over all possible pilot success counts. Under unchanged service at .96, the honest and error appointments yield principal success probabilities $`a=19/30`$ and $`b=473/675`$. A binding reversal swaps them. With equally likely contracts, if the honest appointment earns $`D`$ more successes in the pilot, the posterior odds of a binding reversal are

$$
\left(\frac{b(1-a)}{a(1-b)}\right)^D
=\left(\frac{5203}{3838}\right)^D.
$$

The original rule buys for $`D>0`$. Positive expected payoff requires odds above $`136/55`$, hence $`D`$ at least three. Substituting learned grade estimates gives a cutoff of three in 72.7% of institutions and four in the rest.

| Decision rule | Agreement of purchase with binding status, 16 trials | Expected gain, 16 | Expected gain, 512 |
|---|---:|---:|---:|
| Buy on the likelier reversal | 65.59% | −.00319 | .03271 |
| Price the errors, fitted odds | 59.47% | .00262 | .03280 |
| Price the errors, exact odds | 60.42% | .00263 | .03280 |

With the exact odds, the same posterior supports either buying rule. A purchase can become a **worse readout of what is true and a better use of that truth**. The pilot itself was free. A buyer financing it for one future appointment would have little room for audit costs. We have yet to test voluntary learning under that constraint.

## Scope and replay

The [plan](plan.md) and [scoring code](test.py) were committed at `0096ac0ba` before the 1,024 fresh fits. All eleven planned margins cleared their simultaneous intervals. The unit is a fitted institution. Fees, interventions, tests and episodes within it are paired. The [simulation](desks.py) samples multinomial counts of independent episodes directly. It uses NumPy 2.2.5, SciPy 1.15.3 and Python 3.13.14. From the repository root run

```sh
python -B v7/notebook/P7-C009/signal/test.py fresh --save
python -B v7/notebook/P7-C009/signal/price.py
```

The first command recreates [the table](summary.csv). SHA-256 over the canonical run rows was `df3d6ae1217dccda0c45cea49d5a6c50a64c305a6792e1f5d038e05ac0e9250c`. The second uses the same fits for the decision repair.

**AIM_BALANCE signoff · Codex (GPT-6), December 20, 2026 Pacific, self-review of the probe and attribution amendment.** C1, C5 and C7 advance through a learned switch despite an unchanged goal, and learned retention when the institution changes. I checked both sides against [the mathematical comparison](../signal_review.md), clarified the direct Mu et al. precedent there and separated the known motives here from the unresolved origin of ends. A free pilot and supplied mixture model leave open whether autonomous learners recover the distinction.

**EXPLORATION_MODE signoff · same reviewer, date and scope.** The service and office accounts agree on the original data. The broker test gave each its own winning condition. Weak gains from a short pilot led to pricing the two mistakes separately and to the broader question of choosing evidence. This focused test stops with both decisions resolved on its specified controls. Next compare willingness to buy an audit under reusable versus one-off appointments, and test against a direct policy that can also adapt to changed contracts.
